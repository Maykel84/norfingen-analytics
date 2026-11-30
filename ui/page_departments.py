import datetime as dt

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from semantic.metrics import get_department_headcount_monthly, get_department_ledger, get_yearly_totals
from ui.charts import CATEGORICAL, CHROME
from ui.components import format_currency, kpi_tile
from ui.i18n import t, t_account, t_department

GROUPS = ("labor", "delivery", "other")
GROUP_LABEL = {"labor": "dep_labor", "delivery": "dep_delivery", "other": "dep_other"}


def _section(label: str) -> None:
    st.markdown(f'<div class="section-label">{label}</div>', unsafe_allow_html=True)


def _layout(fig: go.Figure, theme: str, height: int = 360) -> go.Figure:
    fig.update_layout(
        height=height, margin=dict(t=10), legend=dict(orientation="h", y=-0.25),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color=CHROME[theme]["text_secondary"]),
        barmode="stack", xaxis=dict(type="category"),
    )
    fig.update_yaxes(gridcolor=CHROME[theme]["grid"], zeroline=False, title="kr")
    return fig


def render(lang: str, theme: str, selected_year: int | None) -> None:
    rng = (dt.date(selected_year, 1, 1), dt.date(selected_year, 12, 31)) if selected_year else None
    with st.spinner(t("loading_data", lang)):
        ledger = get_department_ledger(rng)
        heads = get_department_headcount_monthly()
        pl = get_yearly_totals(selected_year)
    if ledger.empty:
        return

    depts = sorted(ledger["department"].unique(), key=lambda d: (d != "Salg", d))
    chosen = st.multiselect(t("dep_filter", lang), depts, default=depts, key=f"dep_filter_{lang}",
                            format_func=lambda d: t_department(d, lang))
    sel = ledger[ledger["department"].isin(chosen)]

    def total(df: pd.DataFrame, group: str) -> float:
        return float(df.loc[df["group"] == group, "amount"].sum())

    # ---- KPI: the selection, then the result of every department --------------------------------
    cols = st.columns(5)
    revenue, delivery, labor, other = -total(sel, "revenue"), total(sel, "delivery"), total(sel, "labor"), total(sel, "other")
    for col, (key, value) in zip(cols, [("dep_revenue", revenue), ("dep_delivery", delivery), ("dep_labor", labor),
                                        ("dep_other", other), ("dep_result", revenue - delivery - labor - other)]):
        with col:
            kpi_tile(t(key, lang), format_currency(value), theme)
    st.write("")
    _section(t("dep_result_by", lang))
    cols = st.columns(max(len(depts), 1))
    for col, d in zip(cols, depts):
        with col:
            kpi_tile(t_department(d, lang), format_currency(-ledger.loc[ledger["department"] == d, "amount"].sum()), theme)
    st.caption(f"ℹ️ {t('dep_footnote', lang)}")

    # reconciliation: all departments (not only the selection) against the P&L EBIT of the same full months
    all_sum = -float(ledger["amount"].sum())
    if abs(all_sum - pl["profit"]) <= 0.05:
        st.caption("✓ " + t("dep_reconciled", lang).format(sum=format_currency(all_sum)))
    else:
        st.warning(t("dep_not_reconciled", lang).format(
            sum=format_currency(all_sum), ebit=format_currency(pl["profit"]), diff=format_currency(all_sum - pl["profit"])))

    # ---- cost per department by account group -----------------------------------------------------
    st.write("")
    left, right = st.columns(2)
    colors = {"labor": CATEGORICAL[theme][0], "delivery": CATEGORICAL[theme][1], "other": CATEGORICAL[theme][2]}
    cost = ledger[ledger["group"].isin(GROUPS)]
    with left:
        _section(t("dep_cost_by_dept", lang))
        by_dept = cost.pivot_table(index="department", columns="group", values="amount", aggfunc="sum").reindex(
            [d for d in depts if d in cost["department"].unique()]).fillna(0.0)
        fig = go.Figure()
        for g in GROUPS:
            if g in by_dept:
                fig.add_bar(x=[t_department(d, lang) for d in by_dept.index], y=by_dept[g], name=t(GROUP_LABEL[g], lang),
                            marker_color=colors[g], marker_line_width=0,
                            hovertemplate="%{x}: %{y:,.0f} kr<extra>" + t(GROUP_LABEL[g], lang) + "</extra>")
        st.plotly_chart(_layout(fig, theme), use_container_width=True, config={"displayModeBar": False})
    with right:
        _section(t("dep_cost_over_time", lang))
        c = cost[cost["department"].isin(chosen)].copy()
        c["x"] = c["period"].dt.strftime("%Y-%m") if selected_year else c["period"].dt.year.astype(str)
        over = c.pivot_table(index="x", columns="group", values="amount", aggfunc="sum").fillna(0.0).sort_index()
        fig = go.Figure()
        for g in GROUPS:
            if g in over:
                fig.add_bar(x=over.index, y=over[g], name=t(GROUP_LABEL[g], lang), marker_color=colors[g], marker_line_width=0,
                            hovertemplate="%{x}: %{y:,.0f} kr<extra>" + t(GROUP_LABEL[g], lang) + "</extra>")
        st.plotly_chart(_layout(fig, theme), use_container_width=True, config={"displayModeBar": False})

    # ---- headcount and labour cost per head ---------------------------------------------------------
    st.write("")
    _section(t("dep_per_head", lang))
    months = ledger["period"].unique()
    h = heads[heads["period"].isin(months)]
    head_months = h.groupby("department")["headcount"].sum()
    n_months = max(len(months), 1)
    lab = ledger[ledger["group"] == "labor"].groupby("department")["amount"].sum()
    rows = []
    for d in depts:
        hm = float(head_months.get(d, 0))
        if hm == 0 and float(lab.get(d, 0)) == 0:
            continue
        rows.append({
            t("dep_title", lang): t_department(d, lang),
            t("dep_avg_headcount", lang): f"{hm / n_months:.1f}",
            t("dep_labor_total", lang): format_currency(float(lab.get(d, 0))),
            t("dep_cost_per_head", lang): format_currency(float(lab.get(d, 0)) / hm) if hm else "—",
        })
    if rows:
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    # ---- account x department -------------------------------------------------------------------------
    st.write("")
    _section(t("dep_table", lang))
    pv = ledger.pivot_table(index=["account_number", "account"], columns="department", values="amount", aggfunc="sum").fillna(0.0)
    pv = pv[[d for d in depts if d in pv.columns]]
    pv["__total"] = pv.sum(axis=1)
    pv.loc[("", t("dep_total", lang)), :] = pv.sum()
    tbl = pv.reset_index()
    tbl["account"] = [t_account(a, lang) if n != "" else a for n, a in zip(tbl["account_number"], tbl["account"])]
    tbl = tbl.rename(columns={"account_number": t("dep_account", lang), "account": " ", "__total": t("dep_total", lang),
                              **{d: t_department(d, lang) for d in depts}})
    for col in tbl.columns[2:]:
        tbl[col] = tbl[col].map(lambda v: format_currency(v) if abs(v) > 0.004 else "—")
    tbl[t("dep_account", lang)] = tbl[t("dep_account", lang)].astype(str)
    st.dataframe(tbl, use_container_width=True, hide_index=True, height=620)
