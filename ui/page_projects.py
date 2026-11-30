import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from semantic.metrics import get_labor_total_monthly, get_project_monthly, get_projects, get_yearly_totals
from ui.charts import CATEGORICAL, CHROME
from ui.components import format_currency, format_int, format_pct, kpi_tile
from ui.i18n import t


def _section(label: str) -> None:
    st.markdown(f'<div class="section-label">{label}</div>', unsafe_allow_html=True)


def render(lang: str, theme: str, selected_year: int | None) -> None:
    with st.spinner(t("loading_data", lang)):
        monthly = get_project_monthly()
        projects = get_projects()
        labor_all = get_labor_total_monthly()
        pl = get_yearly_totals(selected_year)

    def in_year(df: pd.DataFrame) -> pd.DataFrame:
        return df[df["period"].dt.year == selected_year] if selected_year else df

    cur = in_year(monthly)
    per = (cur.groupby("project_id")[["revenue", "labor_cost", "hours"]].sum().reset_index()
           .merge(projects, on="project_id", how="left"))
    per["margin"] = per["revenue"] - per["labor_cost"]
    per["margin_pct"] = per["margin"] / per["revenue"].where(per["revenue"] > 0) * 100
    per["rev_per_hour"] = per["revenue"] / per["hours"].where(per["hours"] > 0)
    per["cost_per_hour"] = per["labor_cost"] / per["hours"].where(per["hours"] > 0)
    per = per[(per["revenue"].abs() > 0.005) | (per["labor_cost"].abs() > 0.005) | (per["hours"] > 0)]
    if per.empty:
        return

    rev, lab, hrs = per["revenue"].sum(), per["labor_cost"].sum(), per["hours"].sum()
    margin = rev - lab
    cols = st.columns(4)
    for col, (key, value) in zip(cols, [("prj_count", format_int(len(per))), ("prj_revenue", format_currency(rev)),
                                        ("prj_labor", format_currency(lab)), ("prj_margin", format_currency(margin))]):
        with col:
            kpi_tile(t(key, lang), value, theme, note=format_pct(margin / rev * 100) if key == "prj_margin" and rev else None)
    st.write("")
    cols = st.columns(4)
    with cols[0]:
        kpi_tile(t("prj_hours", lang), f"{hrs:,.0f}".replace(",", " "), theme)
    with cols[1]:
        kpi_tile(t("prj_rev_per_hour", lang), format_currency(rev / hrs) if hrs else "—", theme)
    with cols[2]:
        kpi_tile(t("prj_cost_per_hour", lang), format_currency(lab / hrs) if hrs else "—", theme)

    # reconciliation: project revenue = P&L revenue of the period; share of labour that carries a project
    total_lab = float(in_year(labor_all)["labor_cost"].sum())
    if abs(rev - pl["revenue"]) <= 0.05:
        st.caption("✓ " + t("prj_reconciled", lang).format(
            rev=format_currency(rev), lab=format_currency(lab), pct=format_pct(lab / total_lab * 100 if total_lab else 0),
            total=format_currency(total_lab)))
    else:
        st.warning(t("prj_not_reconciled", lang).format(
            rev=format_currency(rev), pl=format_currency(pl["revenue"]), diff=format_currency(rev - pl["revenue"])))
    st.caption(f"ℹ️ {t('prj_note', lang)}")

    # ---- ranking by margin -------------------------------------------------------------------------
    st.write("")
    left, right = st.columns(2)
    with left:
        _section(t("prj_ranking", lang))
        top = per.sort_values("margin", ascending=False).head(15).sort_values("margin")
        fig = go.Figure(go.Bar(
            x=top["margin"], y=top["customer"], orientation="h", marker_color=CATEGORICAL[theme][0], marker_line_width=0,
            hovertemplate="%{y}: %{x:,.0f} kr<extra></extra>"))
        fig.update_layout(height=460, margin=dict(t=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                          font=dict(color=CHROME[theme]["text_secondary"]))
        fig.update_xaxes(gridcolor=CHROME[theme]["grid"])
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    # ---- one project over time ---------------------------------------------------------------------------
    with right:
        _section(t("prj_cumulative", lang))
        options = per.sort_values("margin", ascending=False)["project_id"].tolist()
        names = projects.set_index("project_id")["customer"]
        pid = st.selectbox(t("prj_choose", lang), options, key="prj_choose", format_func=lambda i: names.get(i, str(i)))
        one = monthly[monthly["project_id"] == pid].sort_values("period")
        cum_rev, cum_margin = one["revenue"].cumsum(), (one["revenue"] - one["labor_cost"]).cumsum()
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=one["period"], y=cum_rev, name=t("prj_cum_revenue", lang), mode="lines",
                                 line=dict(color=CATEGORICAL[theme][0], width=2.5),
                                 hovertemplate="%{x|%Y-%m}: %{y:,.0f} kr<extra>" + t("prj_cum_revenue", lang) + "</extra>"))
        fig.add_trace(go.Scatter(x=one["period"], y=cum_margin, name=t("prj_cum_margin", lang), mode="lines",
                                 line=dict(color=CATEGORICAL[theme][1], width=2.5),
                                 hovertemplate="%{x|%Y-%m}: %{y:,.0f} kr<extra>" + t("prj_cum_margin", lang) + "</extra>"))
        fig.update_layout(height=390, margin=dict(t=10), legend=dict(orientation="h", y=-0.2),
                          paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color=CHROME[theme]["text_secondary"]))
        fig.update_yaxes(gridcolor=CHROME[theme]["grid"], zeroline=False)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    # ---- all projects ---------------------------------------------------------------------------------------
    st.write("")
    _section(t("prj_table", lang))
    tbl = per.sort_values("margin", ascending=False)
    money = lambda v: format_currency(v) if pd.notna(v) else "—"  # noqa: E731
    st.dataframe(pd.DataFrame({
        t("prj_project", lang): tbl["number"] + " " + tbl["name"].str.replace("—", "-"),
        t("prj_customer", lang): tbl["customer"],
        t("prj_start", lang): tbl["start_date"].dt.strftime("%Y-%m-%d"),
        t("prj_revenue", lang): tbl["revenue"].map(money),
        t("prj_labor", lang): tbl["labor_cost"].map(money),
        t("prj_margin", lang): tbl["margin"].map(money),
        t("prj_margin_pct", lang): tbl["margin_pct"].map(lambda v: f"{v:.1f} %" if pd.notna(v) else "—"),
        t("prj_hours", lang): tbl["hours"].map(lambda v: f"{v:,.0f}".replace(",", " ")),
        t("prj_rev_per_hour", lang): tbl["rev_per_hour"].map(money),
        t("prj_cost_per_hour", lang): tbl["cost_per_hour"].map(money),
    }), use_container_width=True, hide_index=True, height=560)
