import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from semantic.metrics import get_fx_differences_yearly, get_fx_documents, get_fx_rates
from ui.charts import CATEGORICAL, CHROME
from ui.components import format_currency, format_int, kpi_tile
from ui.i18n import t


def _section(label: str) -> None:
    st.markdown(f'<div class="section-label">{label}</div>', unsafe_allow_html=True)


def _amount(v: float) -> str:
    return f"{v:,.2f}".replace(",", " ")


def _rate_chart(rates: pd.DataFrame, docs: pd.DataFrame, cur: str, color_idx: int, lang: str, theme: str) -> go.Figure:
    """Rate line (left axis) and the purchases of that currency per month (right axis, in that
    currency, so nothing is added across currencies)."""
    r = rates[rates["currency"] == cur]
    monthly = (docs[docs["currency"] == cur].assign(m=lambda d: d["doc_date"].dt.to_period("M").dt.to_timestamp())
               .groupby("m", as_index=False)["foreign_amount"].sum())
    fig = go.Figure()
    fig.add_bar(x=monthly["m"], y=monthly["foreign_amount"], name=t("fxp_purchases", lang).format(cur=cur), yaxis="y2",
                marker_color=CATEGORICAL[theme][2], opacity=0.35, marker_line_width=0,
                hovertemplate="%{x|%Y-%m}: %{y:,.0f} " + cur + "<extra></extra>")
    fig.add_trace(go.Scatter(x=r["rate_date"], y=r["nok_per_unit"], mode="lines", name=t("fxp_rate", lang),
                             line=dict(color=CATEGORICAL[theme][color_idx], width=2),
                             hovertemplate="%{x|%Y-%m-%d}: %{y:.4f}<extra></extra>"))
    fig.update_layout(
        height=340, margin=dict(t=10), legend=dict(orientation="h", y=-0.2),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color=CHROME[theme]["text_secondary"]),
        yaxis=dict(title=f"NOK / {cur}", gridcolor=CHROME[theme]["grid"], zeroline=False),
        yaxis2=dict(title=cur, overlaying="y", side="right", showgrid=False, zeroline=False),
        xaxis=dict(gridcolor=CHROME[theme]["grid"]),
    )
    return fig


def render(lang: str, theme: str, selected_year: int | None) -> None:
    with st.spinner(t("loading_data", lang)):
        docs_all = get_fx_documents()
        rates_all = get_fx_rates()
        fx_year = get_fx_differences_yearly()

    yr = (lambda s: s.dt.year == selected_year) if selected_year else (lambda s: pd.Series(True, index=s.index))
    docs = docs_all[yr(docs_all["doc_date"])]
    rates = rates_all[yr(rates_all["rate_date"])]
    net = fx_year[fx_year["year"] == selected_year]["net"].sum() if selected_year else fx_year["net"].sum()

    # ---- KPI cards: one block per currency, never added together -------------------------------
    currencies = ["USD", "EUR"]
    latest = rates_all.sort_values("rate_date").groupby("currency").tail(1).set_index("currency")
    cols = st.columns(4)
    for col, cur in zip(cols[:2], currencies):
        d = docs[docs["currency"] == cur]
        with col:
            kpi_tile(t("fxp_docs", lang).format(cur=cur), format_int(len(d)), theme,
                     note=t("fxp_docs_note", lang).format(inv=(d["source"] == "invoice").sum(), cogs=(d["source"] == "cogs").sum()))
    for col, cur in zip(cols[2:], currencies):
        with col:
            kpi_tile(t("fxp_latest_rate", lang).format(cur=cur), f"{latest.loc[cur, 'nok_per_unit']:.4f}", theme,
                     note=f"{latest.loc[cur, 'rate_date']:%Y-%m-%d}")
    st.write("")
    cols = st.columns(4)
    for col, cur in zip(cols[:2], currencies):
        with col:
            kpi_tile(t("fxp_total", lang).format(cur=cur), f"{_amount(docs.loc[docs['currency'] == cur, 'foreign_amount'].sum())} {cur}", theme)
    with cols[2]:
        kpi_tile(t("fxp_net_diff", lang), format_currency(net), theme, note=t("fxp_net_diff_note", lang))

    # ---- rate chart + purchases ----------------------------------------------------------------
    st.write("")
    left, right = st.columns(2)
    for col, (cur, ci) in zip((left, right), (("USD", 0), ("EUR", 1))):
        with col:
            _section(t("fxp_rate_chart", lang).format(cur=cur))
            st.plotly_chart(_rate_chart(rates, docs, cur, ci, lang, theme), use_container_width=True,
                            config={"displayModeBar": False})

    # ---- documents table -----------------------------------------------------------------------
    st.write("")
    _section(t("fxp_docs_table", lang))
    if not docs.empty:
        tbl = pd.DataFrame({
            t("fxp_type", lang): docs["source"].map({"invoice": t("fxp_type_invoice", lang), "cogs": t("fxp_type_cogs", lang)}),
            t("supplier", lang): docs["supplier"],
            t("liq_accrual_date", lang): docs["doc_date"].dt.strftime("%Y-%m-%d"),
            t("fx_currency", lang): docs["currency"],
            t("fx_foreign_amount", lang): docs["foreign_amount"].map(_amount),
            t("fx_rate", lang): docs["exchange_rate"].map(lambda v: f"{v:.4f}"),
            t("fx_rate_date", lang): docs["rate_date"].dt.strftime("%Y-%m-%d").fillna("—"),
            t("fxp_booked_nok", lang): docs["gross_nok"].map(format_currency),
            t("fx_paid_nok", lang): docs["paid_nok"].map(lambda v: format_currency(v) if pd.notna(v) else "—"),
            t("fx_difference", lang): docs["fx_difference"].map(lambda v: format_currency(v) if pd.notna(v) else "—"),
            t("status", lang): docs["status"].map({"PAID": t("paid", lang), "UNPAID": t("unpaid", lang)}),
        })
        st.dataframe(tbl, use_container_width=True, hide_index=True, height=420)
    st.caption(f"ℹ️ {t('fxp_footnote', lang)}")
