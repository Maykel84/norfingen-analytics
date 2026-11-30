import datetime as dt

import pandas as pd
import streamlit as st

from semantic.metrics import (
    get_absence_by_department,
    get_absence_trend,
    get_cash_flow_trend, get_headcount_monthly,
    get_cogs_by_supplier,
    get_cost_by_account,
    get_customer_lifecycle_events,
    get_payroll_by_employee,
    get_partial_months_in_range,
    get_payroll_trend,
    get_product_revenue,
    get_staffing_summary,
    get_supplier_spend,
    get_utilization_trend,
)
from ui.charts import (
    CATEGORICAL, SEQUENTIAL, absence_colors, bar_breakdown, donut_chart, grouped_bar_compare, line_over_time, step_lines,
)
from ui.components import format_currency, format_int
from ui import page_currency, page_departments, page_dq, page_projects
from ui.i18n import t, t_account, t_department, t_employment_type


def _year_to_range(year: int | None) -> tuple | None:
    if year is None:
        return None
    return (dt.date(year, 1, 1), dt.date(year, 12, 31))


def _products_section(lang: str, theme: str, date_range: tuple | None) -> None:
    df = get_product_revenue(date_range)
    if df.empty:
        return
    fig = bar_breakdown(
        df.head(10), "product", "revenue", None, t("revenue", lang), theme,
        orientation="h", value_suffix=" kr", color_scale="sage",
        x_title=t("product", lang), y_title=t("revenue", lang),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    table = df.rename(
        columns={
            "product": t("product", lang), "service": t("service", lang),
            "revenue": t("revenue", lang), "order_count": t("order_count", lang),
        }
    )
    table[t("revenue", lang)] = table[t("revenue", lang)].map(format_currency)
    st.dataframe(table.drop(columns=["billing_model"]), use_container_width=True, hide_index=True)
    st.caption(f"ℹ️ {t('prod_gross_note', lang)}")


def _suppliers_section(lang: str, theme: str, date_range: tuple | None) -> None:
    df = get_supplier_spend(date_range)
    if df.empty:
        return
    fig = bar_breakdown(
        df, "supplier", "spend", None, t("spend", lang), theme,
        orientation="h", value_suffix=" kr", color_scale="warm",
        x_title=t("supplier", lang), y_title=t("spend", lang),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    table = df.rename(
        columns={
            "supplier": t("supplier", lang), "currency": t("sup_currency_col", lang), "invoice_count": t("invoice_count", lang),
            "spend": t("spend", lang), "unpaid_amount": t("unpaid", lang),
        }
    )
    table[t("spend", lang)] = table[t("spend", lang)].map(format_currency)
    table[t("unpaid", lang)] = table[t("unpaid", lang)].map(format_currency)
    st.dataframe(table, use_container_width=True, hide_index=True)
    st.caption(f"ℹ️ {t('suppliers_note', lang)}")

    # Concentration: share of net pass-through COGS per supplier (names from the data).
    cogs = get_cogs_by_supplier(date_range)
    if not cogs.empty:
        st.write("")
        st.markdown(f'<div class="section-label">{t("cogs_by_supplier", lang)}</div>', unsafe_allow_html=True)
        ramp = list(reversed(SEQUENTIAL[theme]))  # biggest supplier = strongest shade
        colors = [ramp[min(i, len(ramp) - 1)] for i in range(len(cogs))]
        fig = donut_chart(
            [f"{r.supplier} · {r.share_pct:.1f}% · {format_currency(r.net_cogs)}" for r in cogs.itertuples()],
            cogs["net_cogs"].tolist(), colors, theme,
            center_text=format_currency(cogs["net_cogs"].sum()),
            customdata=[f"{r.share_pct:.1f}%" for r in cogs.itertuples()],
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


def _staffing_section(lang: str, theme: str) -> None:
    df = get_staffing_summary()
    if df.empty:
        return
    # Headcount over time as a step line: it only changes when somebody is hired or leaves, and the
    # markers (hover = names) show the hire dates. Two lines: the roster (employments) and the
    # employees who actually log hours that month.
    hc = get_headcount_monthly()
    if not hc.empty:
        st.markdown(f'<div class="section-label">{t("headcount_over_time", lang)}</div>', unsafe_allow_html=True)
        pal = CATEGORICAL[theme]
        fig_hc = step_lines(
            hc, "period",
            [("roster", t("hc_roster", lang), pal[0], "solid"), ("logging_hours", t("hc_logging_hours", lang), pal[2], "dot")],
            theme, joiners_col="joiners", leavers_col="leavers", joined_label=t("hc_joined", lang),
            left_label=t("hc_left", lang), x_title=t("month", lang), y_title=t("headcount", lang),
        )
        st.plotly_chart(fig_hc, use_container_width=True, config={"displayModeBar": False})
        st.caption(f"ℹ️ {t('hc_note', lang)}")
        st.markdown(f'<div class="section-label">{t("headcount_now", lang)}</div>', unsafe_allow_html=True)
    df = df.copy()
    df["department"] = df["department"].map(lambda d: t_department(d, lang))
    df["employment_type"] = df["employment_type"].map(lambda e: t_employment_type(e, lang))
    df = df.rename(columns={"employment_type": t("employment_type", lang)})
    fig = bar_breakdown(
        df, "department", "headcount", t("employment_type", lang), t("headcount", lang), theme, value_suffix="",
        x_title=t("department", lang), y_title=t("headcount", lang),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


_ABSENCE_LABELS = {
    "VACATION": "vacation", "SICK": "sick", "PARENTAL_LEAVE": "parental_leave", "WELFARE_LEAVE": "welfare_leave",
    "CHILD_CARE_LEAVE": "child_care_leave", "FLEX_LEAVE": "flex_leave",
}


def _utilization_section(lang: str, theme: str, date_range: tuple | None) -> None:
    # Billable/internal HOURS and absence DAYS are two different units — never
    # one chart (see get_utilization_trend/get_absence_trend docstrings: the
    # DB now logs vacation/sick/parental/welfare leave as day-markers with
    # hours always 0, which would draw as flat zero lines if mixed in here).
    #
    # Yearly bars by default, not monthly: a 100+-point monthly series
    # spanning the full history (bursty data — vacation concentrated in a
    # few months a year) reads as jagged noise with no readable values.
    # BUT once a single year is pinned via the global selector, that's only
    # ~12 points, not 100+ — the original crowding problem doesn't apply,
    # and monthly bars are strictly more informative than one bar for the
    # whole year, so switch granularity along with date_range.
    monthly = date_range is not None
    granularity = "month" if monthly else "year"
    period_col = "period_label"
    period_title = t("month" if monthly else "year", lang)

    def _label_period(d: pd.DataFrame) -> pd.DataFrame:
        d = d.sort_values("period").copy()
        d[period_col] = d["period"].dt.strftime("%b %Y") if monthly else d["period"].dt.year
        return d

    df = get_utilization_trend(granularity=granularity, date_range=date_range)
    if not df.empty:
        label_map = {"BILLABLE": t("billable", lang), "INTERNAL": t("internal", lang)}
        df = _label_period(df)
        df[t("activity_type", lang)] = df["activity_type"].map(lambda a: label_map.get(a, a.title()))
        fig = bar_breakdown(
            df, period_col, "hours", t("activity_type", lang), t("hours", lang), theme,
            x_title=period_title, y_title=t("hours", lang),
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    st.write("")
    st.markdown(f'<div class="section-label">{t("absences", lang)}</div>', unsafe_allow_html=True)
    # same label -> color mapping for both absence charts (and their legends)
    absence_color_map = {t(_ABSENCE_LABELS[code], lang): hex_ for code, hex_ in absence_colors(theme).items()}
    absence_df = get_absence_trend(granularity=granularity, date_range=date_range)
    if not absence_df.empty:
        absence_df = _label_period(absence_df)
        absence_df[t("activity_type", lang)] = absence_df["activity_type"].map(
            lambda a: t(_ABSENCE_LABELS.get(a, ""), lang) if a in _ABSENCE_LABELS else a.title()
        )
        fig_absence = bar_breakdown(
            absence_df, period_col, "days", t("activity_type", lang), t("days", lang), theme,
            x_title=period_title, y_title=t("days", lang), color_map=absence_color_map,
        )
        st.plotly_chart(fig_absence, use_container_width=True, config={"displayModeBar": False})

    # "Where" (department) x "how" (absence type) — a grouped bar answers
    # exactly that question, which a time trend alone can't. Department is
    # an aggregate of several employees, not personally identifying — see
    # get_absence_by_department()'s docstring for the privacy line this
    # respects (no per-employee breakdown without separate sign-off).
    st.write("")
    st.markdown(f'<div class="section-label">{t("absences_by_department", lang)}</div>', unsafe_allow_html=True)
    dept_df = get_absence_by_department(date_range)
    if dept_df.empty:
        return
    dept_df = dept_df.copy()
    dept_df["department"] = dept_df["department"].map(lambda d: t_department(d, lang))
    dept_df[t("activity_type", lang)] = dept_df["activity_type"].map(
        lambda a: t(_ABSENCE_LABELS.get(a, ""), lang) if a in _ABSENCE_LABELS else a.title()
    )
    fig_dept = bar_breakdown(
        dept_df, "department", "days", t("activity_type", lang), t("days", lang), theme,
        x_title=t("department", lang), y_title=t("days", lang), color_map=absence_color_map,
    )
    st.plotly_chart(fig_dept, use_container_width=True, config={"displayModeBar": False})


def _cost_by_account_section(lang: str, theme: str, date_range: tuple | None) -> None:
    df = get_cost_by_account(date_range)
    if df.empty:
        return
    df = df.copy()
    df["account"] = df["account"].map(lambda a: t_account(a, lang))
    fig = bar_breakdown(
        df.head(12), "account", "cost", None, t("cost", lang), theme,
        orientation="h", value_suffix=" kr", color_scale="warm",
        x_title=t("account", lang), y_title=t("cost", lang),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


def _payroll_section(lang: str, theme: str, date_range: tuple | None) -> None:
    df = get_payroll_trend(date_range=date_range)
    if not df.empty:
        fig = line_over_time(
            df, "period", "payroll", None, t("payroll_net", lang), theme, value_suffix=" kr", fill=True,
            x_title=t("month", lang), y_title=t("payroll_net", lang), granularity="month",
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.caption(f"ℹ️ {t('payroll_net_note', lang)}")

    st.write("")
    st.markdown(f'<div class="section-label">{t("payroll_by_employee", lang)}</div>', unsafe_allow_html=True)
    emp_df = get_payroll_by_employee()
    if emp_df.empty:
        return

    full_years = emp_df.loc[emp_df["is_full_year"], "year"]
    latest_year = int(full_years.max()) if not full_years.empty else int(emp_df["year"].max())
    latest = emp_df[emp_df["year"] == latest_year].sort_values("gross_annual", ascending=False).copy()
    latest["yoy_growth_pct"] = latest["yoy_growth_pct"].map(
        lambda v: f"{v:+.1f}%" if pd.notna(v) else "—"
    )
    latest["department"] = latest["department"].map(lambda d: t_department(d, lang))
    table = latest.rename(
        columns={
            "employee": t("employee", lang), "department": t("department", lang),
            "gross_annual": t("gross_annual", lang), "yoy_growth_pct": t("yoy_growth", lang),
            "employer_cost": t("employer_cost", lang),
        }
    )
    table[t("gross_annual", lang)] = table[t("gross_annual", lang)].map(format_currency)
    table[t("employer_cost", lang)] = table[t("employer_cost", lang)].map(format_currency)
    st.caption(f"{t('payroll_year_label', lang)} {latest_year} · {t('employer_cost_note', lang)}")
    st.dataframe(
        table[[
            t("employee", lang), t("department", lang), t("gross_annual", lang),
            t("yoy_growth", lang), t("employer_cost", lang),
        ]],
        use_container_width=True, hide_index=True,
    )

    st.write("")
    employees = sorted(emp_df["employee"].unique())
    selected_emp = st.selectbox(t("select_employee", lang), employees, key="payroll_employee_select")
    emp_trend = emp_df[emp_df["employee"] == selected_emp].sort_values("year")
    if not emp_trend.empty and not bool(emp_trend.iloc[-1]["is_full_year"]):
        st.caption(f"{int(emp_trend.iloc[-1]['year'])}: {t('partial_year_note', lang)}")
    melted = emp_trend.melt(
        id_vars=["year"], value_vars=["gross_annual", "employer_cost"],
        var_name="cost_type", value_name="amount",
    )
    melted["cost_type"] = melted["cost_type"].map(
        {"gross_annual": t("gross_annual", lang), "employer_cost": t("employer_cost", lang)}
    )
    melted = melted.rename(columns={"cost_type": t("amount_type", lang)})
    # Grouped, not stacked: employer_cost already includes gross_annual
    # (it's gross x 1.141), so stacking would double-count it.
    fig_emp = grouped_bar_compare(
        melted, "year", "amount", t("amount_type", lang), t("amount", lang), theme, value_suffix=" kr",
        x_title=t("year", lang), y_title=t("amount", lang),
    )
    st.plotly_chart(fig_emp, use_container_width=True, config={"displayModeBar": False})


def _cash_flow_section(lang: str, theme: str, date_range: tuple | None) -> None:
    df = get_cash_flow_trend(date_range=date_range)
    if df.empty:
        return
    melted = df.melt(id_vars=["period"], value_vars=["incoming", "outgoing"], var_name="flow", value_name="amount")
    melted["flow"] = melted["flow"].map({"incoming": t("incoming", lang), "outgoing": t("outgoing", lang)})
    melted = melted.rename(columns={"flow": t("flow_type", lang)})
    # Same grey "month in progress" band as the Overview/Time Analysis/VAT charts
    # (line_over_time's partial_periods): the open month's bank movements are not
    # final — payroll, supplier and VAT payments land later in the month — so its
    # incoming/outgoing points must not read as a collapse.
    open_months = get_partial_months_in_range(date_range)
    fig = line_over_time(
        melted, "period", "amount", t("flow_type", lang), t("cash_flow", lang), theme, value_suffix=" kr",
        x_title=t("month", lang), y_title=t("amount", lang), granularity="month",
        partial_periods=open_months, partial_label=t("partial_month_label", lang),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    if open_months:
        st.caption(f"ℹ️ {t('cash_partial_note', lang).format(month=open_months[-1].strftime('%Y-%m'))}")
    st.caption(f"ℹ️ {t('cash_ledger_note', lang)}")


def _lifecycle_section(lang: str, theme: str, date_range: tuple | None) -> None:
    # One row per client: acquisition date + current status (active/churned)
    # — not a flat event log. 50/50 clients have an onboarding date but only
    # 3/50 have ever churned, so a log of "events" was almost entirely
    # onboarding rows and never actually answered "is this client active?".
    df = get_customer_lifecycle_events(date_range)
    if df.empty:
        return
    status_map = {"active": t("active_status", lang), "churned": t("churned", lang)}
    df = df.copy()
    df["status"] = df["status"].map(lambda s: status_map.get(s, s))
    table = df.rename(
        columns={
            "name": t("company", lang), "segment": t("segment", lang),
            "onboarding_date": t("onboarded", lang), "churn_date": t("churned", lang),
            "status": t("status_label", lang),
        }
    )
    st.dataframe(table, use_container_width=True, hide_index=True)


_SECTION_KEYS = [
    "products", "suppliers", "staffing", "utilization",
    "cost_by_account", "payroll", "cash_flow", "lifecycle", "currency", "departments", "projects", "dq",
]
_SECTION_LABEL_KEYS = {
    "products": "products_services", "suppliers": "suppliers", "staffing": "staffing",
    "utilization": "utilization", "cost_by_account": "cost_by_account", "payroll": "payroll",
    "cash_flow": "cash_flow", "lifecycle": "lifecycle_events", "currency": "fxp_title", "departments": "dep_title", "projects": "prj_title", "dq": "dq_title",
}


def render(lang: str, theme: str, selected_year: int | None) -> None:
    """selected_year (None = all years) comes from the global year selector
    in the header — every section here respects it (staffing is current-
    headcount only, so it's the one exception with no time dimension).

    Uses a session_state-backed st.radio for the sub-section picker instead
    of st.tabs(): Streamlit runs the Python body of every st.tabs() panel on
    every rerun regardless of which one is visually active (only CSS hides
    the rest), so all 8 sections' queries fired on every single interaction
    — profiling measured ~2.5s of that, ~2.1s of it pure DB round-trip time
    for sections the user wasn't even looking at. A radio's selected value
    is known before any section code runs, so only the one actually being
    viewed executes.
    """
    date_range = _year_to_range(selected_year)

    if "operations_section" not in st.session_state:
        st.session_state.operations_section = _SECTION_KEYS[0]

    with st.container(key="pill_operations_section"):
        st.radio(
            "operations_section_picker", options=_SECTION_KEYS,
            format_func=lambda k: t(_SECTION_LABEL_KEYS[k], lang),
            horizontal=True, key="operations_section", label_visibility="collapsed",
        )
    selected = st.session_state.operations_section

    st.write("")
    with st.spinner(t("loading_data", lang)):
        if selected == "products":
            _products_section(lang, theme, date_range)
        elif selected == "suppliers":
            _suppliers_section(lang, theme, date_range)
        elif selected == "dq":
            page_dq.render(lang, theme, selected_year)
        elif selected == "projects":
            page_projects.render(lang, theme, selected_year)
        elif selected == "departments":
            page_departments.render(lang, theme, selected_year)
        elif selected == "currency":
            page_currency.render(lang, theme, selected_year)
        elif selected == "staffing":
            _staffing_section(lang, theme)
        elif selected == "utilization":
            _utilization_section(lang, theme, date_range)
        elif selected == "cost_by_account":
            _cost_by_account_section(lang, theme, date_range)
        elif selected == "payroll":
            _payroll_section(lang, theme, date_range)
        elif selected == "cash_flow":
            _cash_flow_section(lang, theme, date_range)
        elif selected == "lifecycle":
            _lifecycle_section(lang, theme, date_range)
