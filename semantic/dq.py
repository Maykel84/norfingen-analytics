"""Data-quality lab: reads an uploaded NorFinGen Excel export (clean or 'dirty') and, when present, its
ground-truth sheet. Pure pandas, no SQL and no database: the file is read once per file hash and never
written anywhere. Detectors (step B) and scoring (step C) build on the sheets loaded here."""
import hashlib
import io

import pandas as pd
import streamlit as st

GROUND_TRUTH_SHEET = "dq_ground_truth"

# sheet -> columns the page relies on (a missing one is reported, never fatal)
EXPECTED_SHEETS: dict[str, tuple[str, ...]] = {
    "PL_miesiecznie": ("month", "revenue", "labor_cost", "operating_cost", "cogs", "operating_result", "is_partial"),
    "Bilans_miesiecznie": ("month", "receivables", "cash", "trade_payables", "total_assets", "balance_check", "is_partial"),
    "Faktury_sprzedazy": (
        "order_id", "customer_id", "order_date", "invoice_date", "customer_name", "customer_number", "city", "postal_code",
        "amount_excluding_vat_currency", "amount_currency", "invoice_status", "payment_due_date", "open_amount",
    ),
    "Noty_kredytowe": ("credit_note_id", "order_id", "customer_id", "credit_date", "net_amount", "voucher_number"),
    "Platnosci_klientow": ("payment_id", "date", "order_id", "customer_id", "amount", "voucher_number"),
    "Faktury_zakupu": (
        "invoice_number", "supplier_id", "invoice_date", "payment_due_date", "amount_excluding_vat_currency",
        "vat_amount_currency", "amount_currency", "status",
    ),
    "Zobowiazania_COGS": ("payable_id", "accrual_date", "supplier_id", "amount_currency", "status"),
    "Rozliczenia_MVA": ("term", "period_start", "period_end", "output_vat", "input_vat", "balance"),
    "Payroll_miesiecznie": ("month", "date", "headcount", "total_net_payroll"),
    "Payroll_per_pracownik": ("date", "employee_id", "employee_name", "department_name", "net_amount", "gross_amount"),
    "Postingi_GL": (
        "date", "voucher_number", "voucher_type", "description", "account_number", "amount", "vat_amount",
        "customer_id", "supplier_id", "department_id",
    ),
    "Budzet_vs_wykonanie": ("month", "account_number", "department_id", "budget_amount", "actual_amount"),
}

GROUND_TRUTH_COLUMNS = (
    "defect_id", "family", "defect_type", "table_name", "record_id", "field", "original_value", "dirty_value",
    "description", "detection", "severity", "invariant",
)
FAMILY_ORDER = ("master_data", "purchase_documents", "general_ledger", "sales_and_hours")
SEVERITY_ORDER = ("high", "medium", "low")


def file_hash(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


@st.cache_data(show_spinner=False, max_entries=4)
def _read_cached(file_digest: str, _data: bytes) -> dict[str, pd.DataFrame]:
    # file_digest is the cache key (a parameter starting with an underscore is NOT hashed by st.cache_data, so the
    # bytes are excluded and the digest must be a normal parameter, else every file would share one cache entry)
    return read_workbook(_data)


def read_workbook(data: bytes) -> dict[str, pd.DataFrame]:
    """All sheets of an .xlsx given as bytes (in memory only)."""
    return pd.read_excel(io.BytesIO(data), sheet_name=None, engine="openpyxl")


def load_export(data: bytes) -> dict[str, pd.DataFrame]:
    """Read once per file hash (st.cache_data); the bytes themselves are not part of the cache key."""
    return _read_cached(file_hash(data), data)


def validate(sheets: dict[str, pd.DataFrame]) -> dict:
    """What is missing: whole sheets, and columns of the sheets that are there. Also whether the file has a
    ground truth (a dirty export) and whether that sheet has all its columns."""
    missing_sheets = [s for s in EXPECTED_SHEETS if s not in sheets]
    missing_columns = {
        s: [c for c in cols if c not in sheets[s].columns]
        for s, cols in EXPECTED_SHEETS.items() if s in sheets and any(c not in sheets[s].columns for c in cols)
    }
    has_gt = GROUND_TRUTH_SHEET in sheets
    gt_missing = [c for c in GROUND_TRUTH_COLUMNS if has_gt and c not in sheets[GROUND_TRUTH_SHEET].columns]
    return {"missing_sheets": missing_sheets, "missing_columns": missing_columns, "has_ground_truth": has_gt,
            "ground_truth_missing_columns": gt_missing,
            "ok": not missing_sheets and not missing_columns and not gt_missing}


def ground_truth(sheets: dict[str, pd.DataFrame]) -> pd.DataFrame | None:
    """The ground-truth table, or None for a clean export."""
    if GROUND_TRUTH_SHEET not in sheets:
        return None
    gt = sheets[GROUND_TRUTH_SHEET].copy()
    for c in GROUND_TRUTH_COLUMNS:
        if c not in gt.columns:
            gt[c] = None
    return gt


def gt_overview(gt: pd.DataFrame) -> dict:
    """Counts for the KPI cards and the type table: total, per family, per severity, and one row per defect type
    (family, count, table, severity mix, how many break a clean-suite invariant)."""
    by_family = {f: int((gt["family"] == f).sum()) for f in FAMILY_ORDER}
    for f in gt["family"].dropna().unique():
        by_family.setdefault(f, int((gt["family"] == f).sum()))
    by_severity = {s: int((gt["severity"] == s).sum()) for s in SEVERITY_ORDER}
    types = (gt.groupby(["family", "defect_type"], as_index=False)
             .agg(count=("defect_id", "count"), tables=("table_name", lambda s: ", ".join(sorted(s.dropna().unique()))),
                  high=("severity", lambda s: int((s == "high").sum())),
                  medium=("severity", lambda s: int((s == "medium").sum())),
                  low=("severity", lambda s: int((s == "low").sum())),
                  breaks_invariant=("invariant", lambda s: int(s.notna().sum()))))
    types["family"] = pd.Categorical(types["family"], list(by_family), ordered=True)
    types = types.sort_values(["family", "count"], ascending=[True, False]).reset_index(drop=True)
    return {"total": int(len(gt)), "by_family": by_family, "by_severity": by_severity, "types": types}


def filter_ground_truth(gt: pd.DataFrame, families=None, types=None, severities=None, tables=None) -> pd.DataFrame:
    """Explorer filter: every argument is a list of allowed values or None/empty for 'no filter'."""
    mask = pd.Series(True, index=gt.index)
    for col, vals in (("family", families), ("defect_type", types), ("severity", severities), ("table_name", tables)):
        if vals:
            mask &= gt[col].isin(vals)
    return gt[mask]
