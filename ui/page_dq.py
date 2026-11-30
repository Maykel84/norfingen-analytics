import pandas as pd
import streamlit as st

import plotly.graph_objects as go

from semantic import dq, dq_detectors, dq_scoring
from ui.charts import CHROME, DIVERSE
from ui.components import format_int, format_pct, kpi_tile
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
    results = _detectors(sheets, lang)
    _scoring(sheets, gt, results, lang, theme)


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
    return results


def _scoring(sheets: dict, gt: pd.DataFrame, results: dict, lang: str, theme: str) -> None:
    sc = dq_scoring.score(sheets, gt, results)
    ov = sc["overall"]
    st.write("")
    _section(t("dq_score_title", lang))
    st.caption(f"ℹ️ {t('dq_score_note', lang)}")
    cols = st.columns(5)
    for col, (key, val) in zip(cols, [
        ("dq_kpi_findable", format_int(ov["findable"])), ("dq_kpi_hits", format_int(ov["hits"])),
        ("dq_kpi_found", format_int(ov["found"])),
        ("dq_kpi_precision", format_pct(ov["precision"] * 100) if ov["precision"] is not None else "—"),
        ("dq_kpi_recall", format_pct(ov["recall"] * 100) if ov["recall"] is not None else "—"),
    ]):
        with col:
            kpi_tile(t(key, lang), val, theme)

    types = sc["types"]
    types = types[types["findable"] > 0]
    pct = lambda v: "—" if v is None or pd.isna(v) else f"{v * 100:.0f} %"  # noqa: E731
    st.write("")
    st.dataframe(pd.DataFrame({
        t("dq_col_family", lang): types["family"].map(lambda f: t(f"dq_family_{f}", lang)),
        t("dq_col_type", lang): types["defect_type"],
        t("dq_col_injected", lang): types["injected"], t("dq_col_findable", lang): types["findable"],
        t("dq_col_hits", lang): types["hits"], t("dq_col_found", lang): types["found"],
        t("dq_col_precision", lang): types["precision"].map(pct), t("dq_col_recall", lang): types["recall"].map(pct),
        t("dq_col_mapping", lang): types["mapping"].map(lambda m: t(f"dq_map_{m}", lang)),
    }), use_container_width=True, hide_index=True, height=640)

    fam = dq_scoring.by_family(sc["gt"])
    fam = fam.set_index("family").reindex([f for f in dq.FAMILY_ORDER if f in set(fam["family"])]).reset_index()
    names = [t(f"dq_family_{f}", lang) for f in fam["family"]]
    fig = go.Figure()
    for col, label_key, color in (("injected", "dq_col_injected", CHROME[theme]["muted"]),
                                  ("findable", "dq_col_findable", DIVERSE[theme][0]), ("found", "dq_col_found", DIVERSE[theme][2])):
        fig.add_bar(x=names, y=fam[col], name=t(label_key, lang), marker_color=color, marker_line_width=0,
                    text=fam[col], textposition="outside", cliponaxis=False)
    fig.update_layout(barmode="group", height=340, margin=dict(t=20), legend=dict(orientation="h", y=-0.2),
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color=CHROME[theme]["text_secondary"]))
    fig.update_yaxes(gridcolor=CHROME[theme]["grid"], zeroline=False)
    st.write("")
    _section(t("dq_chart_family", lang))
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    # ---- missed defects and false positives ------------------------------------------------------------
    _section(t("dq_missed_title", lang))
    gtm = sc["gt"]
    shown = False
    for dtype in types["defect_type"]:
        missed = gtm[(gtm["defect_type"] == dtype) & gtm["findable"] & ~gtm["found"]]
        fps = pd.concat([h[(h["predicted_type"] == dtype) & ~h["correct"]] for h in sc["hits"].values() if not h.empty] or [pd.DataFrame()])
        if missed.empty and fps.empty:
            continue
        shown = True
        with st.expander(f"{dtype} — {t('dq_missed', lang)}: {len(missed)} · {t('dq_false_positives', lang)}: {len(fps)}"):
            if not missed.empty:
                st.markdown(f"**{t('dq_missed', lang)}**")
                st.dataframe(missed[["defect_id", "record_id", "field", "original_value", "dirty_value"]].astype(str), hide_index=True, use_container_width=True)
            if not fps.empty:
                st.markdown(f"**{t('dq_false_positives', lang)}**")
                st.dataframe(_fmt(fps.drop(columns=["correct"], errors="ignore")), hide_index=True, use_container_width=True)
    if not shown:
        st.caption("✓ " + t("dq_none_missed", lang))

    # ---- not detectable ---------------------------------------------------------------------------------------
    nd = sc["not_detectable"]
    st.write("")
    _section(t("dq_nd_title", lang))
    st.caption(f"ℹ️ {t('dq_nd_note', lang)} ({format_int(int(nd['count'].sum()))})")
    st.dataframe(pd.DataFrame({
        t("dq_col_family", lang): nd["family"].map(lambda f: t(f"dq_family_{f}", lang)),
        t("dq_col_type", lang): nd["defect_type"], t("dq_filter_table", lang): nd["table_name"],
        t("dq_col_count", lang): nd["count"],
        t("dq_col_reason", lang): nd["reason"].map(lambda r: t(f"dq_nd_{r}", lang)),
        t("dq_col_check", lang): nd["invariant"],
    }), use_container_width=True, hide_index=True, height=520)
