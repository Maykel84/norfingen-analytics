import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from semantic.metrics import get_customer_payments, get_receivables, get_write_offs_by_month
from ui.charts import CATEGORICAL, CHROME, bar_breakdown, donut_chart, line_over_time, pct_bars
from ui.components import format_currency, format_int, kpi_tile
from ui.i18n import t
from ui.theme import PALETTE, tokens

STATUS_ORDER = ["PAID", "OPEN", "OVERDUE", "WRITTEN_OFF", "CREDITED"]
STATUS_KEY = {
    "PAID": "inv_paid", "OPEN": "inv_open", "OVERDUE": "inv_overdue", "WRITTEN_OFF": "inv_written_off",
    "CREDITED": "inv_credited",
}
# (label key, lower bound exclusive, upper bound inclusive) in days past due
AGEING_BUCKETS = [
    ("rcv_not_due", None, 0), ("1–30", 0, 30), ("31–60", 30, 60), ("61–90", 60, 90), ("90+", 90, None),
]


def _bucket(days: float) -> int:
    for i, (_, lo, hi) in enumerate(AGEING_BUCKETS):
        if (lo is None or days > lo) and (hi is None or days <= hi):
            return i
    return len(AGEING_BUCKETS) - 1


def _status_colors(theme: str) -> dict[str, str]:
    p = CATEGORICAL[theme]
    # overdue is a warning state: in the Orchid & Cobalt preview the 2nd categorical
    # slot is pink (not alarming), so it uses the shared critical red instead
    overdue = tokens(theme)["critical"] if PALETTE == "orchid-cobalt" else p[1]
    return {
        "PAID": p[0], "OPEN": p[2], "OVERDUE": overdue, "WRITTEN_OFF": CHROME[theme]["muted"],
        # a credit note is neither paid nor owed: a soft lavender apart from the grey write-off
        "CREDITED": "#b49ad8" if theme == "light" else "#9d86c4",
    }


def render(lang: str, theme: str, selected_year: int | None) -> None:
    """Receivables snapshot. Scoped by the global year selector on invoice date
    (ageing is always measured at the newest generated date, not the clock)."""
    with st.spinner(t("loading_data", lang)):
        df = get_receivables(selected_year)
        write_offs = get_write_offs_by_month(selected_year)

    if df.empty:
        st.caption(t("no_activity", lang))
        return

    unpaid = df[df["invoice_status"].isin(["OPEN", "OVERDUE"])]
    # slice sizes are invoice face values; what is still owed is open_amount (see rcv_gross_note)
    by_status = df.groupby("invoice_status").agg(
        amount=("amount", "sum"), open_amount=("open_amount", "sum"), n=("order_id", "count"))
    by_status = by_status.reindex(STATUS_ORDER).fillna(0)

    # Write-off tiles come from the same ledger query as the chart below (account 7830),
    # so tile == last point of the running total by construction.
    wo_net = float(write_offs["written_off"].sum()) if not write_offs.empty else 0.0
    wo_gross = float(write_offs["written_off_gross"].sum()) if not write_offs.empty else 0.0
    cols = st.columns(5)
    with cols[0]:
        kpi_tile(t("rcv_outstanding", lang), format_currency(unpaid["open_amount"].sum()), theme)
    with cols[1]:
        kpi_tile(t("rcv_overdue_amount", lang), format_currency(by_status.loc["OVERDUE", "open_amount"]), theme)
    with cols[2]:
        kpi_tile(t("rcv_written_off_net", lang), format_currency(wo_net), theme)
    with cols[3]:
        kpi_tile(t("rcv_written_off_gross", lang), format_currency(wo_gross), theme)
    with cols[4]:
        kpi_tile(t("rcv_paid_late_count", lang), format_int(int(df["paid_late"].sum())), theme)
    st.caption(f"ℹ️ {t('rcv_gross_note', lang)}")
    # Bad debt already decided but not booked yet: v_invoice_status keeps these OVERDUE
    # until write_off_planned_date, so say so (and when) right under the Overdue figure.
    pending = df[df["write_off_pending"]]
    if not pending.empty:
        planned = ", ".join(sorted({d.strftime("%Y-%m-%d") for d in pending["write_off_planned_date"].dropna()}))
        st.caption(
            f"ℹ️ {t('rcv_pending_note', lang).format(n=len(pending), amount=format_currency(pending['open_amount'].sum()), date=planned or '—')}"
        )
    # Reconciliation (all years only: with a year filter invoices are scoped by invoice year
    # and the ledger by voucher year): net of WRITTEN_OFF invoices must equal ledger 7830.
    if selected_year is None:
        inv_net = round(float(df.loc[df["invoice_status"] == "WRITTEN_OFF", "written_off_net"].sum()), 2)
        gl_net = round(wo_net, 2)
        if abs(inv_net - gl_net) <= 0.05:  # per-invoice net is a rounded VAT split
            st.caption(f"✓ {t('rcv_reconciled', lang).format(amount=format_currency(gl_net), outstanding=format_currency(unpaid['open_amount'].sum()))}")
        else:
            st.warning(t("rcv_not_reconciled", lang).format(
                inv=f"{inv_net:,.2f}", gl=f"{gl_net:,.2f}", diff=f"{inv_net - gl_net:,.2f}"))

    st.write("")
    left, right = st.columns(2)
    colors = _status_colors(theme)
    with left:
        # Paid invoices are 96 % of the value and would dwarf everything else, so they are only named in the caption:
        # the chart compares the statuses that need attention.
        st.markdown(f'<div class="section-label">{t("rcv_status_split2", lang)}</div>', unsafe_allow_html=True)
        shown = [s_ for s_ in ("OPEN", "OVERDUE", "CREDITED", "WRITTEN_OFF") if s_ in by_status.index]
        fig = go.Figure(go.Bar(
            y=[t(STATUS_KEY[s_], lang) for s_ in shown], x=[float(by_status.loc[s_, "amount"]) for s_ in shown], orientation="h",
            marker_color=[colors[s_] for s_ in shown], marker_line_width=0,
            text=[format_currency(by_status.loc[s_, "amount"]) for s_ in shown],
            textposition="outside", cliponaxis=False,
            customdata=[int(by_status.loc[s_, "n"]) for s_ in shown],
            hovertemplate="%{y}: %{x:,.0f} kr · %{customdata} " + t("rcv_inv_short", lang) + "<extra></extra>",
        ))
        fig.update_layout(height=380, margin=dict(l=10, r=150, t=10, b=10), paper_bgcolor="rgba(0,0,0,0)",
                          plot_bgcolor="rgba(0,0,0,0)", font=dict(color=CHROME[theme]["text_secondary"]))
        fig.update_yaxes(autorange="reversed")
        fig.update_xaxes(gridcolor=CHROME[theme]["grid"], title_text=t("rcv_invoice_value", lang))
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        if "PAID" in by_status.index:
            st.caption(f"ℹ️ {t('rcv_paid_not_shown', lang).format(n=int(by_status.loc['PAID', 'n']), amount=format_currency(by_status.loc['PAID', 'amount']))}")
        st.caption(t("rcv_status_help", lang))

    with right:
        # The "not yet due" bucket (about 90 % of what is unpaid) hid the overdue buckets, so the chart shows only the
        # overdue invoices by days past due, with count and amount on each bar; not yet due is a caption.
        st.markdown(f'<div class="section-label">{t("rcv_ageing2", lang)}</div>', unsafe_allow_html=True)
        idx = unpaid["days_past_due"].map(_bucket)
        rows = []
        for i, (key, _, _) in enumerate(AGEING_BUCKETS):
            if i == 0:
                continue
            part = unpaid[idx == i]
            rows.append({"bucket": key, "n": int(len(part)), "amount": float(part["open_amount"].sum())})
        od = pd.DataFrame(rows)
        fig = go.Figure(go.Bar(
            x=od["bucket"], y=od["amount"], marker_color=colors["OVERDUE"], marker_line_width=0,
            text=[format_currency(r.amount) for r in od.itertuples()], customdata=od["n"],
            textposition="outside", cliponaxis=False,
            hovertemplate="%{x} " + t("rcv_days", lang) + ": %{y:,.0f} kr · %{customdata} " + t("rcv_inv_short", lang) + "<extra></extra>",
        ))
        fig.update_layout(height=380, margin=dict(l=10, r=10, t=40, b=10), paper_bgcolor="rgba(0,0,0,0)",
                          plot_bgcolor="rgba(0,0,0,0)", font=dict(color=CHROME[theme]["text_secondary"]))
        fig.update_xaxes(title_text=t("rcv_days_past_due", lang))
        fig.update_yaxes(gridcolor=CHROME[theme]["grid"], title_text=t("amount", lang), rangemode="tozero",
                         range=[0, max(float(od["amount"].max()) * 1.3, 1.0)])
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        not_due = unpaid[idx == 0]
        st.caption(f"ℹ️ {t('rcv_not_due_note', lang).format(n=len(not_due), amount=format_currency(not_due['open_amount'].sum()))}")

    st.write("")
    tl, tr = st.columns(2)
    with tl:
        st.markdown(f'<div class="section-label">{t("rcv_top_late", lang)}</div>', unsafe_allow_html=True)
        late = (
            df[df["invoice_status"] == "PAID"].groupby("customer")
            .agg(late=("paid_late", "sum"), paid=("order_id", "count")).reset_index()
        )
        late = late[late["late"] > 0].sort_values(["late", "paid"], ascending=[False, False]).head(10)
        table = late.rename(columns={
            "customer": t("company", lang), "late": t("rcv_late_payments", lang), "paid": t("rcv_paid_invoices", lang),
        })
        st.dataframe(table, use_container_width=True, hide_index=True)
    with tr:
        st.markdown(f'<div class="section-label">{t("rcv_top_outstanding", lang)}</div>', unsafe_allow_html=True)
        out = (
            unpaid.assign(overdue_amount=unpaid["open_amount"].where(unpaid["invoice_status"] == "OVERDUE", 0.0))
            .groupby("customer")
            .agg(amount=("open_amount", "sum"), overdue_amount=("overdue_amount", "sum"), n=("order_id", "count"))
            .reset_index().sort_values("amount", ascending=False).head(10)
        )
        out["amount"] = out["amount"].map(format_currency)
        out["overdue_amount"] = out["overdue_amount"].map(format_currency)
        table = out.rename(columns={
            "customer": t("company", lang), "amount": t("rcv_outstanding", lang),
            "overdue_amount": t("rcv_overdue_amount", lang), "n": t("rcv_unpaid_invoices", lang),
        })
        st.dataframe(table, use_container_width=True, hide_index=True)

    # Partly paid: a payment and a balance, so the invoice is still OPEN/OVERDUE (a few days only)
    partial = unpaid[unpaid["is_partially_paid"]]
    if not partial.empty:
        st.write("")
        st.markdown(f'<div class="section-label">{t("rcv_partial_title", lang)}</div>', unsafe_allow_html=True)
        st.caption(t("rcv_partial_note", lang).format(
            n=len(partial), paid=format_currency(partial["paid_amount"].sum()),
            open=format_currency(partial["open_amount"].sum())))
        table = pd.DataFrame({
            t("company", lang): partial["customer"],
            t("rcv_invoice_gross", lang): partial["amount"].map(format_currency),
            t("rcv_paid_so_far", lang): partial["paid_amount"].map(format_currency),
            t("rcv_open_amount", lang): partial["open_amount"].map(format_currency),
            t("rcv_first_payment", lang): partial["first_payment_date"].dt.strftime("%Y-%m-%d").fillna("—"),
            t("liq_due_date", lang): partial["due_date"].dt.strftime("%Y-%m-%d"),
        })
        st.dataframe(table, use_container_width=True, hide_index=True)

    # Pending write-offs: bad debt already decided by the generator, voucher not booked yet
    # (v_invoice_status.write_off_pending); they stay Overdue until the planned date.
    pending = df[df["write_off_pending"]].sort_values("write_off_planned_date")
    if not pending.empty:
        st.write("")
        st.markdown(f'<div class="section-label">{t("rcv_pending_title", lang)}</div>', unsafe_allow_html=True)
        table = pd.DataFrame({
            t("company", lang): pending["customer"],
            t("rcv_pending_amount", lang): pending["open_amount"].map(format_currency),
            t("liq_due_date", lang): pending["due_date"].dt.strftime("%Y-%m-%d"),
            t("rcv_days_past_due", lang): pending["days_past_due"].map(lambda d: f"{int(d)}"),
            t("rcv_planned_writeoff", lang): pending["write_off_planned_date"].dt.strftime("%Y-%m-%d").fillna("—"),
        })
        st.dataframe(table, use_container_width=True, hide_index=True)

    written_off = df[df["invoice_status"] == "WRITTEN_OFF"].sort_values("invoice_date")
    if not written_off.empty:
        st.write("")
        st.markdown(f'<div class="section-label">{t("rcv_wo_invoices_title", lang)}</div>', unsafe_allow_html=True)
        table = pd.DataFrame({
            t("company", lang): written_off["customer"],
            t("rcv_invoice_date", lang): written_off["invoice_date"].dt.strftime("%Y-%m-%d"),
            t("rcv_invoice_gross", lang): written_off["amount"].map(format_currency),
            t("rcv_written_off_amt", lang): written_off["written_off_amount"].map(format_currency),
            t("rcv_dividend", lang): written_off["paid_amount"].map(lambda v: format_currency(v) if v > 0 else "—"),
        })
        st.dataframe(table, use_container_width=True, hide_index=True)
        if (written_off["paid_amount"] > 0).any():
            st.caption(f"ℹ️ {t('rcv_wo_note', lang)}")

    st.write("")
    st.markdown(f'<div class="section-label">{t("rcv_write_offs", lang)}</div>', unsafe_allow_html=True)
    if write_offs.empty:
        st.caption(t("rcv_no_write_offs", lang))
        _payment_behaviour(df, selected_year, lang, theme)
        return
    # continuous monthly axis (zero months included) so the running total reads as a staircase
    end = max(write_offs["period"].max(), df["invoice_date"].max().to_period("M").to_timestamp())
    months = pd.date_range(write_offs["period"].min(), end, freq="MS")
    series = write_offs.set_index("period")["written_off"].reindex(months, fill_value=0.0)
    monthly_label, total_label = t("rcv_monthly", lang), t("rcv_running_total", lang)
    long = pd.concat([
        pd.DataFrame({"period": months, "value": series.values, "series": monthly_label}),
        pd.DataFrame({"period": months, "value": series.cumsum().values, "series": total_label}),
    ])
    fig = line_over_time(
        long, "period", "value", "series", "", theme, value_suffix=" kr",
        x_title=t("month", lang), y_title=t("amount", lang), granularity="month",
    )
    fig.update_layout(height=380)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    _payment_behaviour(df, selected_year, lang, theme)


def _payment_behaviour(df: pd.DataFrame, selected_year: int | None, lang: str, theme: str) -> None:
    """How customers pay: delay distribution, late share per year, chronic late payers,
    instalments and default-interest income. Built from the customer receipts
    (get_customer_payments) joined with the invoice status. Scoped by the global year on the
    payment date; the per-year charts always show every year."""
    pay = get_customer_payments()
    if pay.empty:
        return
    st.write("")
    st.markdown(f'<div class="section-label">{t("pb_title", lang)}</div>', unsafe_allow_html=True)

    # one row per PAID invoice: its last payment decides whether (and by how much) it was late
    last = pay[pay["invoice_status"] == "PAID"].groupby("order_id").tail(1).copy()
    last["late"] = last["days_late"] > 0
    in_scope = last[last["payment_date"].dt.year == selected_year] if selected_year is not None else last
    pay_view = pay[pay["payment_date"].dt.year == selected_year] if selected_year is not None else pay
    late = in_scope[in_scope["late"]]
    per_invoice = pay.groupby("order_id").agg(n=("payment_id", "count"), first=("payment_date", "min"))
    two = per_invoice[per_invoice["n"] == 2]
    interest_rows = pay_view[pay_view["interest_amount"] > 0]

    cols = st.columns(5)
    with cols[0]:
        kpi_tile(t("pb_late_share", lang), f"{len(late) / len(in_scope) * 100:.1f}%" if len(in_scope) else "—", theme,
                 note=t("pb_late_share_note", lang).format(n=f"{len(late):,}", total=f"{len(in_scope):,}"))
    with cols[1]:
        kpi_tile(t("pb_avg_delay", lang), t("pb_days", lang).format(n=f"{late['days_late'].mean():.1f}") if len(late) else "—",
                 theme, note=t("pb_avg_delay_note", lang).format(median=f"{late['days_late'].median():.0f}") if len(late) else None)
    with cols[2]:
        view_late = df[df["order_id"].isin(in_scope["order_id"])]["paid_late"].sum()  # the view's own flag: > 7 days
        kpi_tile(t("rcv_paid_late_count", lang), format_int(int(view_late)), theme,
                 note=">7 " + t("rcv_days_past_due", lang).lower())
    with cols[3]:
        kpi_tile(t("pb_instalments", lang), format_int(len(two[two["first"].dt.year == selected_year]) if selected_year is not None else len(two)),
                 theme, note=t("pb_instalments_note", lang))
    with cols[4]:
        kpi_tile(t("pb_interest", lang), format_currency(pay_view["interest_amount"].sum()), theme,
                 note=t("pb_interest_note", lang).format(n=len(interest_rows)))
    st.caption(f"ℹ️ {t('pb_basis_note', lang)}")

    st.write("")
    left, right = st.columns(2)
    with left:
        st.markdown(f'<div class="section-label">{t("pb_distribution", lang)}</div>', unsafe_allow_html=True)
        d = in_scope["days_late"]
        buckets = [("pb_on_time", int((d <= 0).sum())), ("pb_1_7", int(((d > 0) & (d <= 7)).sum())),
                   ("pb_8_14", int(((d > 7) & (d <= 14)).sum())), ("pb_15_plus", int((d > 14).sum()))]
        frame = pd.DataFrame({"bucket": [t(k, lang) for k, _ in buckets], "n": [n for _, n in buckets]})
        fig = bar_breakdown(frame, "bucket", "n", None, "", theme, color_scale="sage",
                            x_title=t("pb_distribution", lang), y_title=t("pb_invoices", lang))
        fig.update_layout(height=340)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    with right:
        st.markdown(f'<div class="section-label">{t("pb_late_by_year", lang)}</div>', unsafe_allow_html=True)
        by_year = last.groupby(last["payment_date"].dt.year)["late"].agg(["sum", "count"]).reset_index(names="year")
        by_year["share"] = by_year["sum"] / by_year["count"] * 100
        fig = pct_bars(by_year, "year", "share", theme, x_title=t("year", lang), y_title="%")
        fig.update_layout(height=340)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    st.write("")
    tl, tr = st.columns(2)
    with tl:
        st.markdown(f'<div class="section-label">{t("pb_chronic", lang)}</div>', unsafe_allow_html=True)
        agg = in_scope.groupby("customer").agg(paid=("order_id", "count"), late=("late", "sum")).reset_index()
        delay = in_scope[in_scope["late"]].groupby("customer")["days_late"].mean()
        agg["avg"] = agg["customer"].map(delay)
        agg["pct"] = agg["late"] / agg["paid"] * 100
        agg = agg[(agg["paid"] >= 5) & (agg["late"] > 0)].sort_values(["pct", "late"], ascending=False).head(10)
        table = pd.DataFrame({
            t("company", lang): agg["customer"], t("pb_late_pct", lang): agg["pct"].map(lambda v: f"{v:.0f}%"),
            t("pb_late_n", lang): agg["late"].astype(int), t("pb_paid_n", lang): agg["paid"],
            t("pb_avg_days", lang): agg["avg"].map(lambda v: f"{v:.1f}"),
        })
        st.dataframe(table, use_container_width=True, hide_index=True)
    with tr:
        st.markdown(f'<div class="section-label">{t("pb_interest_title", lang)}</div>', unsafe_allow_html=True)
        by = pay.groupby(pay["payment_date"].dt.year)["interest_amount"].sum().rename_axis("year").reset_index()
        fig = bar_breakdown(by.assign(year=by["year"].astype(str)), "year", "interest_amount", None, "", theme,
                            value_suffix=" kr", x_title=t("year", lang), y_title=t("amount", lang))
        fig.update_xaxes(type="category")
        fig.update_layout(height=340)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.caption(f"ℹ️ {t('pb_interest_note_fin', lang)}")

    inst = pay[pay["order_id"].isin(two.index)]
    if selected_year is not None:
        inst = inst[inst["order_id"].isin(two.index[two["first"].dt.year == selected_year])]
    if not inst.empty:
        st.write("")
        st.markdown(f'<div class="section-label">{t("pb_instalments_title", lang)}</div>', unsafe_allow_html=True)
        first = inst.groupby("order_id").nth(0).set_index("order_id")
        second = inst.groupby("order_id").nth(1).set_index("order_id")
        gross = df.set_index("order_id")["amount"]
        table = pd.DataFrame({
            t("company", lang): first["customer"],
            t("pb_invoice_gross", lang): gross.reindex(first.index).map(format_currency),
            t("pb_first", lang): first["payment_date"].dt.strftime("%Y-%m-%d") + " · " + first["principal_amount"].map(format_currency),
            t("pb_second", lang): second["payment_date"].dt.strftime("%Y-%m-%d") + " · " + second["principal_amount"].map(format_currency),
            t("pb_gap_days", lang): (second["payment_date"] - first["payment_date"]).dt.days,
        }).sort_index(ascending=False)
        st.dataframe(table, use_container_width=True, hide_index=True)
