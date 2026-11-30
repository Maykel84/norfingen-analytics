import pandas as pd
import streamlit as st

from semantic import dq, dq_detectors
from ui.components import format_int, kpi_tile
from ui.i18n import t


def _section(label: str) -> None:
    st.markdown(f'<div class="section-label">{label}</div>', unsafe_allow_html=True)


def render(lang: str, theme: str, selected_year: int | None) -> None:
    """Data-quality lab on an uploaded export. The year filter does not apply (the file is the whole data set)."""
    st.caption(f"ℹ️ {t('dq_intro', lang)}")
    up = st.file_uploader(t("dq_upload", lang), type=["xlsx"], key="dq_upload_dirty", help=t("dq_upload_help", lang))
    if up is None:
        st.info(t("dq_waiting", lang))
        return
    try:
        with st.spinner(t("loading_data", lang)):
            sheets = dq.load_export(up.getvalue())
    except Exception as exc:  # a corrupt or non-Excel file
        st.error(t("dq_read_error", lang).format(error=str(exc)[:200]))
        return

    check = dq.validate(sheets)
    if check["ok"]:
        st.caption("✓ " + t("dq_file_ok", lang).format(sheets=len(sheets)))
    if check["missing_sheets"]:
        st.warning(t("dq_missing_sheets", lang).format(names=", ".join(check["missing_sheets"])))
    for sheet, cols in check["missing_columns"].items():
        st.warning(t("dq_missing_columns", lang).format(sheet=sheet, names=", ".join(cols)))
    if check["ground_truth_missing_columns"]:
        st.warning(t("dq_gt_missing_columns", lang).format(names=", ".join(check["ground_truth_missing_columns"])))

    gt = dq.ground_truth(sheets)
    if gt is None:
        st.info(t("dq_no_ground_truth", lang))
        _detectors(sheets, lang)
        return
    ov = dq.gt_overview(gt)

    # ---- KPI cards ------------------------------------------------------------------------------
    cols = st.columns(5)
    with cols[0]:
        kpi_tile(t("dq_defects", lang), format_int(ov["total"]), theme)
    for col, fam in zip(cols[1:], dq.FAMILY_ORDER):
        with col:
            kpi_tile(t(f"dq_family_{fam}", lang), format_int(ov["by_family"].get(fam, 0)), theme)
    st.write("")
    cols = st.columns(3)
    for col, sev in zip(cols, dq.SEVERITY_ORDER):
        with col:
            kpi_tile(t(f"dq_severity_{sev}", lang), format_int(ov["by_severity"][sev]), theme)

    # ---- defect types ----------------------------------------------------------------------------
    st.write("")
    _section(t("dq_types_title", lang))
    types = ov["types"]
    st.dataframe(pd.DataFrame({
        t("dq_col_family", lang): types["family"].astype(str).map(lambda f: t(f"dq_family_{f}", lang)),
        t("dq_col_type", lang): types["defect_type"],
        t("dq_col_count", lang): types["count"],
        t("dq_col_tables", lang): types["tables"],
        t("dq_col_severity_mix", lang): types["high"].astype(str) + " / " + types["medium"].astype(str) + " / " + types["low"].astype(str),
        t("dq_col_invariant", lang): types["breaks_invariant"],
    }), use_container_width=True, hide_index=True, height=420)

    # ---- explorer ---------------------------------------------------------------------------------
    st.write("")
    _section(t("dq_explorer", lang))
    f1, f2, f3, f4 = st.columns(4)
    with f1:
        fam = st.multiselect(t("dq_filter_family", lang), list(dq.FAMILY_ORDER), key=f"dq_f_family_{lang}",
                             format_func=lambda f: t(f"dq_family_{f}", lang))
    with f2:
        typ = st.multiselect(t("dq_filter_type", lang), sorted(gt["defect_type"].dropna().unique()), key=f"dq_f_type_{lang}")
    with f3:
        sev = st.multiselect(t("dq_filter_severity", lang), list(dq.SEVERITY_ORDER), key=f"dq_f_sev_{lang}",
                             format_func=lambda s: t(f"dq_severity_{s}", lang))
    with f4:
        tab = st.multiselect(t("dq_filter_table", lang), sorted(gt["table_name"].dropna().unique()), key=f"dq_f_table_{lang}")
    view = dq.filter_ground_truth(gt, fam, typ, sev, tab)
    st.caption(t("dq_shown", lang).format(n=len(view), total=len(gt)))
    st.dataframe(pd.DataFrame({
        "ID": view["defect_id"],
        t("dq_col_type", lang): view["defect_type"],
        t("dq_col_severity", lang): view["severity"],
        t("dq_filter_table", lang): view["table_name"],
        t("dq_col_record", lang): view["record_id"].astype(str),
        t("dq_col_field", lang): view["field"],
        t("dq_col_original", lang): view["original_value"].astype(str),
        t("dq_col_dirty", lang): view["dirty_value"].astype(str),
        t("dq_col_description", lang): view["description"],
        t("dq_col_detection", lang): view["detection"],
    }), use_container_width=True, hide_index=True, height=460)
    st.caption(f"ℹ️ {t('dq_gt_note', lang)}")
    _detectors(sheets, lang)


def _fmt(df: pd.DataFrame) -> pd.DataFrame:
    """Display copy of a hits table: dates as text, lists joined, no float noise."""
    out = df.copy()
    for c in out.columns:
        if pd.api.types.is_datetime64_any_dtype(out[c]):
            out[c] = out[c].dt.strftime("%Y-%m-%d")
        elif out[c].map(lambda v: isinstance(v, (list, set, tuple))).any():
            out[c] = out[c].map(lambda v: ", ".join(map(str, v)) if isinstance(v, (list, set, tuple)) else v)
    return out


def _detectors(sheets: dict, lang: str) -> None:
    st.write("")
    _section(t("dq_detectors_title", lang))
    st.caption(f"ℹ️ {t('dq_detectors_note', lang)}")
    results = dq_detectors.run_all(sheets)
    for rule in dq_detectors.RULES:
        hits = results[rule.key]
        n = dq_detectors.hit_count(rule, hits)
        ref = f" · {t('dq_reference', lang).format(n=rule.expected)}" if rule.expected is not None else ""
        with st.expander(f"{t(f'dqr_{rule.key}_title', lang)} — {t('dq_hits', lang).format(n=n)}{ref}"):
            st.write(t(f"dqr_{rule.key}_desc", lang))
            if "kind" in hits.columns and not hits.empty:
                kinds = hits["kind"].value_counts()
                st.caption(t("dq_kinds", lang).format(kinds=", ".join(f"{k}: {v}" for k, v in kinds.items())))
            if hits.empty:
                st.caption(t("dq_no_hits", lang))
            else:
                st.dataframe(_fmt(hits), use_container_width=True, hide_index=True, height=min(400, 38 + 35 * len(hits)))
