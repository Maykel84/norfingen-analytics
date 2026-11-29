import pandas as pd
import streamlit as st

from semantic.metrics import get_credit_notes, get_credit_share_yearly, get_invoice_count
from ui.charts import bar_breakdown, pct_bars
from ui.components import format_currency, format_int, format_pct, kpi_tile
from ui.i18n import t, t_credit_reason


def render(lang: str, theme: str, selected_year: int | None) -> None:
    """Credit notes, scoped by the global year selector on the credit date (the month the note
    reduces revenue in). The yearly share chart always shows every year."""
    with st.spinner(t("loading_data", lang)):
        notes = get_credit_notes()
        share = get_credit_share_yearly()
        invoices = get_invoice_count(selected_year)

    view = notes[notes["credit_date"].dt.year == selected_year] if selected_year is not None else notes
    if view.empty:
        st.caption(t("cn_none", lang))
        return

    n, n_full = len(view), int(view["is_full"].sum())
    cols = st.columns(4)
    with cols[0]:
        kpi_tile(t("cn_count", lang), format_int(n), theme)
    with cols[1]:
        kpi_tile(t("cn_share_invoices", lang), format_pct(n / invoices * 100 if invoices else 0.0), theme,
                 note=t("cn_share_note", lang).format(n=f"{invoices:,}"))
    with cols[2]:
        kpi_tile(t("cn_net_credited", lang), format_currency(view["net_amount"].sum()), theme,
                 note=f"{t('cn_gross', lang)} {format_currency(view['gross_amount'].sum())}")
    with cols[3]:
        kpi_tile(t("cn_full_notes", lang), f"{n_full} / {n}", theme,
                 note=t("cn_full_note", lang).format(pct=format_pct(n_full / n * 100)))

    st.write("")
    left, right = st.columns(2)
    with left:
        # a continuous axis (zero periods included): per month inside one year, per quarter over all years
        monthly = selected_year is not None
        freq, fmt = ("MS", "%Y-%m") if monthly else ("QS", None)
        credit_date = view["credit_date"]
        keys = credit_date.dt.to_period("M" if monthly else "Q").dt.to_timestamp()
        series = view.groupby(keys)["net_amount"].sum()
        if monthly:
            idx = pd.date_range(f"{selected_year}-01-01", f"{selected_year}-12-01", freq=freq)
        else:
            idx = pd.date_range(series.index.min(), series.index.max(), freq=freq)
        series = series.reindex(idx, fill_value=0.0)
        label = series.index.strftime(fmt) if monthly else [f"{d.year} Q{(d.month - 1) // 3 + 1}" for d in series.index]
        frame = pd.DataFrame({"period": list(label), "net": series.values})
        st.markdown(
            f'<div class="section-label">{t("cn_over_time_month" if monthly else "cn_over_time_quarter", lang)}</div>',
            unsafe_allow_html=True,
        )
        fig = bar_breakdown(frame, "period", "net", None, "", theme, value_suffix=" kr",
                            x_title=t("month" if monthly else "quarter", lang), y_title=t("amount", lang))
        fig.update_layout(height=360)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with right:
        st.markdown(f'<div class="section-label">{t("cn_share_by_year", lang)}</div>', unsafe_allow_html=True)
        fig = pct_bars(share, "year", "share_pct", theme, x_title=t("year", lang), y_title="%")
        fig.update_layout(height=360)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.caption(t("cn_share_by_year_note", lang))

    st.write("")
    left, right = st.columns(2)
    with left:
        st.markdown(f'<div class="section-label">{t("cn_by_reason", lang)}</div>', unsafe_allow_html=True)
        by_reason = (
            view.groupby("reason").agg(net=("net_amount", "sum"), n=("id", "count")).reset_index()
            .sort_values("net", ascending=False)
        )
        by_reason["reason_label"] = by_reason["reason"].map(lambda r: t_credit_reason(r, lang))
        fig = bar_breakdown(by_reason, "reason_label", "net", None, "", theme, orientation="h", value_suffix=" kr",
                            color_scale="sage", x_title=t("cn_reason", lang), y_title=t("cn_net", lang))
        fig.update_layout(height=320)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with right:
        st.markdown(f'<div class="section-label">{t("cn_top_customers", lang)}</div>', unsafe_allow_html=True)
        top = (
            view.groupby("customer").agg(net=("net_amount", "sum"), n=("id", "count")).reset_index()
            .sort_values("net", ascending=False).head(10)
        )
        table = pd.DataFrame({
            t("company", lang): top["customer"],
            t("cn_notes_total", lang): top["n"],
            t("cn_net", lang): top["net"].map(format_currency),
        })
        st.dataframe(table, use_container_width=True, hide_index=True)

    st.write("")
    st.markdown(f'<div class="section-label">{t("cn_table_title", lang)}</div>', unsafe_allow_html=True)
    table = pd.DataFrame({
        t("company", lang): view["customer"],
        t("cn_invoice_date", lang): view["invoice_date"].dt.strftime("%Y-%m-%d"),
        t("cn_credit_date", lang): view["credit_date"].dt.strftime("%Y-%m-%d"),
        t("cn_net", lang): view["net_amount"].map(format_currency),
        t("cn_gross", lang): view["gross_amount"].map(format_currency),
        t("cn_type", lang): view["is_full"].map({True: t("cn_full", lang), False: t("cn_partial", lang)}),
        t("cn_reason", lang): view["reason"].map(lambda r: t_credit_reason(r, lang)),
    })
    st.dataframe(table, use_container_width=True, hide_index=True)
    st.caption(f"ℹ️ {t('cn_footnote', lang)}")
