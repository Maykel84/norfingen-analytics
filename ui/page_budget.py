import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from semantic.metrics import get_budget_vs_actual
from ui.charts import CATEGORICAL, CHROME
from ui.components import format_currency, kpi_tile
from ui.i18n import t, t_account, t_department
from ui.theme import tokens

BAD = "#c0392b"
GROUPS = ("revenue", "delivery", "labor", "other")
GROUP_KEY = {"revenue": "bud_group_revenue", "delivery": "dep_delivery", "labor": "dep_labor", "other": "dep_other"}


def _section(label: str) -> None:
    st.markdown(f'<div class="section-label">{label}</div>', unsafe_allow_html=True)


def _good(theme: str) -> str:
    return tokens(theme)["good"]


def _fmt_signed(v: float) -> str:
    return ("+" if v > 0 else "") + format_currency(v)


def _pct(var: float, base: float) -> str:
    return f"{var / abs(base) * 100:+.1f} %" if abs(base) > 0.005 else "—"


def _layout(fig: go.Figure, theme: str, height: int = 340) -> go.Figure:
    fig.update_layout(
        height=height, margin=dict(t=10), legend=dict(orientation="h", y=-0.25),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color=CHROME[theme]["text_secondary"]),
    )
    fig.update_yaxes(gridcolor=CHROME[theme]["grid"], zeroline=False)
    return fig


def _favourable(group: str, variance: float) -> bool:
    """In the ledger sign (cost +, revenue -) a NEGATIVE variance always helps the result: a cost below
    budget, or revenue above budget. A cost above budget (positive) is bad."""
    return variance <= 0


def _tile(label: str, actual: float, budget: float, favourable_if_higher: bool, lang: str, theme: str) -> None:
    """actual / budget are shown as positive amounts for revenue and result (sign flipped from the ledger,
    stated in the footnote); a cost is shown as it is. favourable_if_higher: revenue, result True; cost False."""
    var = actual - budget
    good = (var >= 0) == favourable_if_higher
    colour = _good(theme) if good else BAD
    text = f'<span style="color:{colour};font-weight:600">{_fmt_signed(var)} ({_pct(var, budget)})</span>'
    kpi_tile(label, format_currency(actual), theme,
             note=t("bud_tile_note", lang).format(budget=format_currency(budget), var=text))


def render(lang: str, theme: str, selected_year: int | None) -> None:
    if selected_year is not None and selected_year < 2020:
        st.info(t("bud_no_2019", lang))
        return
    with st.spinner(t("loading_data", lang)):
        df = get_budget_vs_actual()
    if selected_year is not None:
        df = df[df["period"].dt.year == selected_year]
    if df.empty:
        return

    # ---- filters ---------------------------------------------------------------------------------
    depts = sorted(df["department_name"].unique(), key=lambda d: (d != "Salg", d))
    f1, f2 = st.columns([3, 2])
    with f1:
        chosen = st.multiselect(t("dep_filter", lang), depts, default=depts, key=f"bud_dept_{lang}",
                                format_func=lambda d: t_department(d, lang))
    with f2:
        options = ["all", *GROUPS]
        group = st.selectbox(t("bud_group", lang), options, key=f"bud_group_{lang}",
                             format_func=lambda g: t("bud_group_all", lang) if g == "all" else t(GROUP_KEY[g], lang))
    d = df[df["department_name"].isin(chosen)]
    first, last = df["period"].min().strftime("%Y-%m"), df["period"].max().strftime("%Y-%m")
    st.caption(f"ℹ️ {t('bud_period_note', lang).format(first=first, last=last)}")

    # ---- KPI tiles (revenue and result shown positive; cost as is) ----------------------------------
    rev, cst = d["group"] == "revenue", d["group"] != "revenue"
    rev_b, rev_a = -d.loc[rev, "budget_amount"].sum(), -d.loc[rev, "actual_amount"].sum()
    cost_b, cost_a = d.loc[cst, "budget_amount"].sum(), d.loc[cst, "actual_amount"].sum()
    cols = st.columns(3)
    with cols[0]:
        _tile(f'{t("bud_revenue", lang)} · {t("bud_actual", lang)}', rev_a, rev_b, True, lang, theme)
    with cols[1]:
        _tile(f'{t("bud_cost", lang)} · {t("bud_actual", lang)}', cost_a, cost_b, False, lang, theme)
    with cols[2]:
        _tile(f'{t("bud_result", lang)} · {t("bud_actual", lang)}', rev_a - cost_a, rev_b - cost_b, True, lang, theme)

    # ---- monthly budget vs actual -------------------------------------------------------------------
    st.write("")
    left, right = st.columns(2)
    monthly = d.assign(is_rev=rev).groupby(["period", "is_rev"], as_index=False)[["budget_amount", "actual_amount"]].sum()
    for col, (is_rev, title, ci) in zip((left, right), ((True, "bud_monthly_revenue", 0), (False, "bud_monthly_cost", 1))):
        with col:
            _section(t(title, lang))
            m = monthly[monthly["is_rev"] == is_rev]
            sign = -1 if is_rev else 1
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=m["period"], y=sign * m["budget_amount"], name=t("bud_budget", lang), mode="lines",
                                     line=dict(color=CHROME[theme]["muted"], width=2, dash="dash"),
                                     hovertemplate="%{x|%Y-%m}: %{y:,.0f} kr<extra>" + t("bud_budget", lang) + "</extra>"))
            fig.add_trace(go.Scatter(x=m["period"], y=sign * m["actual_amount"], name=t("bud_actual", lang), mode="lines",
                                     line=dict(color=CATEGORICAL[theme][ci], width=2.5),
                                     hovertemplate="%{x|%Y-%m}: %{y:,.0f} kr<extra>" + t("bud_actual", lang) + "</extra>"))
            st.plotly_chart(_layout(fig, theme), use_container_width=True, config={"displayModeBar": False})

    # ---- variance by account and by department (ledger sign) -----------------------------------------
    g = d if group == "all" else d[d["group"] == group]
    st.write("")
    left, right = st.columns(2)
    good_c = _good(theme)

    def variance_bars(frame: pd.DataFrame, key: str, label_fn, top: int | None) -> go.Figure:
        agg = frame.groupby([key, "group"], as_index=False)["variance_amount"].sum()
        agg = agg.groupby(key, as_index=False).agg(variance_amount=("variance_amount", "sum"), group=("group", "first"))
        if top:
            agg = agg.reindex(agg["variance_amount"].abs().sort_values(ascending=False).index).head(top)
        agg = agg.sort_values("variance_amount")
        colours = [good_c if _favourable(gr, v) else BAD for gr, v in zip(agg["group"], agg["variance_amount"])]
        fig = go.Figure(go.Bar(x=agg["variance_amount"], y=[label_fn(k) for k in agg[key]], orientation="h",
                               marker_color=colours, marker_line_width=0,
                               hovertemplate="%{y}: %{x:,.0f} kr<extra></extra>"))
        fig.update_layout(height=380, margin=dict(t=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                          font=dict(color=CHROME[theme]["text_secondary"]))
        fig.update_xaxes(gridcolor=CHROME[theme]["grid"], zeroline=True, zerolinecolor=CHROME[theme]["muted"])
        return fig

    with left:
        _section(t("bud_by_account", lang))
        names = g.drop_duplicates("account_number").set_index("account_number")["account_name"]
        # a department view per account would double count; accounts are summed over the chosen departments
        acc = g.groupby("account_number", as_index=False).agg(variance_amount=("variance_amount", "sum"), group=("group", "first"))
        acc["label"] = acc["account_number"].map(lambda n: f"{n} {t_account(names[n], lang)}")
        fig = variance_bars(acc.rename(columns={"label": "k"}), "k", lambda x: x, 12)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with right:
        _section(t("bud_by_dept", lang))
        # a department's variance is summed over costs and revenue alike only inside one group at a time
        dep_rows = g.assign(group=g["group"]).groupby(["department_name", "group"], as_index=False)["variance_amount"].sum()
        fig = go.Figure()
        for gr in GROUPS:
            part = dep_rows[dep_rows["group"] == gr]
            if part.empty:
                continue
            fig.add_bar(x=[t_department(x, lang) for x in part["department_name"]], y=part["variance_amount"],
                        name=t(GROUP_KEY[gr], lang), marker_line_width=0,
                        marker_color=[good_c if _favourable(gr, v) else BAD for v in part["variance_amount"]],
                        hovertemplate="%{x}: %{y:,.0f} kr<extra>" + t(GROUP_KEY[gr], lang) + "</extra>")
        fig.update_layout(barmode="relative", height=380, margin=dict(t=10), showlegend=False,
                          paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color=CHROME[theme]["text_secondary"]))
        fig.update_yaxes(gridcolor=CHROME[theme]["grid"], zeroline=True, zerolinecolor=CHROME[theme]["muted"])
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    # ---- waterfall: budgeted -> actual operating result --------------------------------------------------
    st.write("")
    _section(t("bud_waterfall", lang))
    by_acc = d.groupby("account_number", as_index=False).agg(
        v=("variance_amount", "sum"), name=("account_name", "first"))
    by_acc["effect"] = -by_acc["v"]  # effect on the result: overspend lowers it, extra revenue raises it
    top = by_acc.reindex(by_acc["effect"].abs().sort_values(ascending=False).index).head(8)
    rest = by_acc["effect"].sum() - top["effect"].sum()
    steps = [(f"{r.account_number} {t_account(r.name, lang)}", r.effect) for r in top.itertuples()]
    if abs(rest) > 0.5:
        steps.append((t("bud_wf_other", lang), rest))
    result_b, result_a = rev_b - cost_b, rev_a - cost_a
    fig = go.Figure(go.Waterfall(
        orientation="v", measure=["absolute", *["relative"] * len(steps), "total"],
        x=[t("bud_wf_budget", lang), *[s[0] for s in steps], t("bud_wf_actual", lang)],
        y=[result_b, *[s[1] for s in steps], 0],
        text=[format_currency(result_b), *[_fmt_signed(s[1]) for s in steps], format_currency(result_a)],
        textposition="outside", cliponaxis=False,
        increasing=dict(marker=dict(color=_good(theme))), decreasing=dict(marker=dict(color=BAD)),
        totals=dict(marker=dict(color=CATEGORICAL[theme][0])),
        connector=dict(line=dict(color=CHROME[theme]["muted"])),
    ))
    fig.update_layout(height=420, margin=dict(t=30), showlegend=False,
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color=CHROME[theme]["text_secondary"]))
    fig.update_yaxes(gridcolor=CHROME[theme]["grid"], zeroline=False)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    # ---- table by account and department ---------------------------------------------------------------------
    st.write("")
    _section(t("bud_table", lang))
    tb = g.groupby(["account_number", "account_name", "department_name", "group"], as_index=False)[
        ["budget_amount", "actual_amount", "variance_amount"]].sum()
    tb = tb[(tb["budget_amount"].abs() > 0.005) | (tb["actual_amount"].abs() > 0.005)]
    unbudgeted = tb["budget_amount"].abs() <= 0.005
    pct = (tb["variance_amount"] / tb["budget_amount"].abs()).where(~unbudgeted) * 100
    table = pd.DataFrame({
        t("bud_account", lang): tb["account_number"].astype(str) + " " + tb["account_name"].map(lambda n: t_account(n, lang)),
        t("dep_title", lang): tb["department_name"].map(lambda n: t_department(n, lang)),
        t("bud_budget", lang): tb["budget_amount"],
        t("bud_actual", lang): tb["actual_amount"],
        t("bud_variance", lang): tb["variance_amount"],
        t("bud_variance_pct", lang): pct,
    }).reset_index(drop=True)
    fav = pd.Series([_favourable(gr, v) for gr, v in zip(tb["group"], tb["variance_amount"])], index=table.index)
    vcol, pcol = t("bud_variance", lang), t("bud_variance_pct", lang)

    def colour(_col: pd.Series) -> list[str]:
        return [f"color: {_good(theme) if f else BAD}" if abs(v) > 0.005 else "" for f, v in zip(fav, table[vcol])]

    # shown as text so the "not budgeted" label can sit in the percentage column (budget 0: 7830, 6015)
    shown = table.copy()
    for c in (t("bud_budget", lang), t("bud_actual", lang)):
        shown[c] = table[c].map(format_currency)
    shown[vcol] = table[vcol].map(_fmt_signed)
    shown[pcol] = [t("bud_not_budgeted", lang) if u else ("" if pd.isna(p) else f"{p:+.1f} %")
                   for u, p in zip(unbudgeted.reset_index(drop=True), table[pcol])]
    st.dataframe(shown.style.apply(colour, subset=[vcol, pcol]), use_container_width=True, hide_index=True, height=520)
    st.caption(f"ℹ️ {t('bud_footnote', lang)}")
