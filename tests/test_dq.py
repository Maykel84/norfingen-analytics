import io

import pandas as pd
import pytest

from semantic import dq


def _gt() -> pd.DataFrame:
    return pd.DataFrame({
        "defect_id": ["DQ1", "DQ2", "DQ3", "DQ4"],
        "family": ["general_ledger", "general_ledger", "master_data", "sales_and_hours"],
        "defect_type": ["weekend_posting", "weekend_posting", "name_typo", "due_before_invoice_date"],
        "table_name": ["vouchers", "vouchers", "customers", "orders"],
        "record_id": [1, 2, 3, 4], "field": ["date", "date", "name", "payment_due_date"],
        "original_value": ["a", "b", "c", "d"], "dirty_value": ["e", "f", "g", "h"],
        "description": ["x"] * 4, "detection": ["y"] * 4,
        "severity": ["high", "high", "low", "medium"], "invariant": ["T1", None, None, None],
    })


def _workbook(sheets: dict[str, pd.DataFrame]) -> bytes:
    buf = io.BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as xw:
        for name, df in sheets.items():
            df.to_excel(xw, sheet_name=name, index=False)
    return buf.getvalue()


def test_read_workbook_roundtrip_and_hash_is_stable():
    data = _workbook({"dq_ground_truth": _gt()})
    sheets = dq.read_workbook(data)
    assert list(sheets) == ["dq_ground_truth"] and len(sheets["dq_ground_truth"]) == 4
    assert dq.file_hash(data) == dq.file_hash(bytes(data)) and dq.file_hash(data) != dq.file_hash(data + b"x")


def test_validate_reports_missing_sheets_and_columns_instead_of_failing():
    sheets = {s: pd.DataFrame(columns=list(cols)) for s, cols in dq.EXPECTED_SHEETS.items()}
    assert dq.validate(sheets)["ok"] and not dq.validate(sheets)["has_ground_truth"]
    del sheets["Postingi_GL"]
    sheets["Faktury_zakupu"] = sheets["Faktury_zakupu"].drop(columns=["amount_currency"])
    r = dq.validate(sheets)
    assert r["missing_sheets"] == ["Postingi_GL"] and r["missing_columns"] == {"Faktury_zakupu": ["amount_currency"]} and not r["ok"]


def test_clean_export_has_no_ground_truth():
    assert dq.ground_truth({"PL_miesiecznie": pd.DataFrame()}) is None


def test_gt_overview_counts():
    ov = dq.gt_overview(_gt())
    assert ov["total"] == 4 and ov["by_family"]["general_ledger"] == 2 and ov["by_family"]["purchase_documents"] == 0
    assert ov["by_severity"] == {"high": 2, "medium": 1, "low": 1}
    row = ov["types"][ov["types"]["defect_type"] == "weekend_posting"].iloc[0]
    assert row["count"] == 2 and row["high"] == 2 and row["breaks_invariant"] == 1


def test_filter_ground_truth():
    gt = _gt()
    assert len(dq.filter_ground_truth(gt)) == 4
    assert len(dq.filter_ground_truth(gt, families=["general_ledger"])) == 2
    assert len(dq.filter_ground_truth(gt, types=["name_typo"], severities=["low"])) == 1
    assert dq.filter_ground_truth(gt, tables=["orders"])["defect_id"].tolist() == ["DQ4"]


DIRTY = "/Users/maykel/Desktop/Symulator danych tripletex/norfingen_export_dirty.xlsx"


@pytest.mark.skipif(not __import__("os").path.exists(DIRTY), reason="local dirty export not available")
def test_reference_dirty_export_counts():
    with open(DIRTY, "rb") as fh:
        sheets = dq.read_workbook(fh.read())
    assert dq.validate(sheets)["ok"]
    ov = dq.gt_overview(dq.ground_truth(sheets))
    assert ov["total"] == 350
    assert [ov["by_family"][f] for f in dq.FAMILY_ORDER] == [26, 48, 104, 172]


def test_load_export_cache_is_keyed_by_file_content():
    a = _workbook({"Sheet": pd.DataFrame({"x": [1]})})
    b = _workbook({"Sheet": pd.DataFrame({"x": [2]})})
    assert dq.load_export(a)["Sheet"]["x"].tolist() == [1]
    assert dq.load_export(b)["Sheet"]["x"].tolist() == [2]   # a different file must not get the first one's cached sheets
    assert dq.load_export(a)["Sheet"]["x"].tolist() == [1]
