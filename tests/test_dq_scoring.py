import pandas as pd
import pytest

from semantic import dq_detectors as D
from semantic import dq_scoring as SC


def _gt(rows):
    cols = ["defect_id", "family", "defect_type", "table_name", "record_id", "field", "original_value", "dirty_value",
            "description", "detection", "severity", "invariant"]
    base = {"family": "sales_and_hours", "field": "x", "original_value": None, "dirty_value": None, "description": "",
            "detection": "", "severity": "low", "invariant": None}
    return pd.DataFrame([{**base, **r} for r in rows])[cols]


def test_findable_excludes_types_without_rule_and_supplier_records():
    gt = _gt([
        {"defect_id": "1", "defect_type": "weekend_posting", "table_name": "vouchers", "record_id": 1},
        {"defect_id": "2", "defect_type": "name_case_or_spacing", "table_name": "suppliers", "record_id": 1},
        {"defect_id": "3", "defect_type": "name_case_or_spacing", "table_name": "customers", "record_id": 1},
        {"defect_id": "4", "defect_type": "hours_on_weekend", "table_name": "hour_entries", "record_id": 1},
    ])
    assert SC.findable_mask(gt).tolist() == [True, False, True, False]


def test_not_detectable_reasons():
    assert SC.not_detectable_reason({"defect_type": "unrealistic_hours"}) == "hours_not_exported"
    assert SC.not_detectable_reason({"defect_type": "voucher_without_lines"}) == "no_vouchers_sheet"
    assert SC.not_detectable_reason({"defect_type": "invalid_postal_code"}) == "suppliers_not_exported"  # a supplier record of a ruled type


def _sales_hits(order_ids):
    return {"sales_due": pd.DataFrame({"order_id": order_ids})}


def test_score_counts_found_missed_and_false_positive_by_record():
    gt = _gt([
        {"defect_id": "A", "defect_type": "due_before_invoice_date", "table_name": "orders", "record_id": 1},
        {"defect_id": "B", "defect_type": "due_before_invoice_date", "table_name": "orders", "record_id": 2},   # missed
    ])
    sc = SC.score({}, gt, _sales_hits([1, 99]))                                                               # 99 is a false positive
    row = sc["types"].set_index("defect_type").loc["due_before_invoice_date"]
    assert (row["injected"], row["findable"], row["hits"], row["found"]) == (2, 2, 2, 1)
    assert row["precision"] == pytest.approx(0.5) and row["recall"] == pytest.approx(0.5)
    hits = sc["hits"]["sales_due"].set_index("order_id")
    assert hits.loc[1, "matched_defect_id"] == "A" and hits.loc[99, "matched_defect_id"] is None
    assert sc["gt"].set_index("defect_id")["found"].to_dict() == {"A": True, "B": False}
    assert sc["overall"]["precision"] == pytest.approx(0.5) and sc["overall"]["recall"] == pytest.approx(0.5)


def test_unbalanced_matched_by_the_amount_of_the_line_and_classified_by_kind():
    gl = pd.DataFrame({
        "date": pd.to_datetime(["2025-01-02"] * 4), "voucher_number": [10, 10, 11, 11], "voucher_type": ["BANK"] * 4,
        "description": ["a"] * 4, "account_number": [1910, 2400, 1910, 2400], "amount": [100.03, -100.00, 5000.0, -100.0],
        "vat_amount": [None] * 4, "customer_id": [None] * 4, "supplier_id": [None] * 4, "department_id": [None] * 4,
    })
    sheets = {"Postingi_GL": gl}
    gt = _gt([
        {"defect_id": "R", "defect_type": "unbalanced_ore_rounding", "table_name": "postings", "record_id": 7, "dirty_value": 100.03, "family": "general_ledger"},
        {"defect_id": "S", "defect_type": "sign_flipped", "table_name": "postings", "record_id": 8, "dirty_value": 5000.0, "family": "general_ledger"},
    ])
    sc = SC.score(sheets, gt, {"unbalanced": D.unbalanced_vouchers(sheets)})
    t = sc["types"].set_index("defect_type")
    assert t.loc["unbalanced_ore_rounding", "found"] == 1 and t.loc["sign_flipped", "found"] == 1
    assert t.loc["unbalanced_voucher", "hits"] == 0 if "unbalanced_voucher" in t.index else True


def test_aggregate_mapping_compares_counts_only():
    gt = _gt([{"defect_id": f"V{i}", "defect_type": "missing_vat_code", "table_name": "postings", "record_id": i, "family": "general_ledger"} for i in (1, 2, 3)])
    hits = pd.DataFrame({"voucher_number": [1, 2], "date": [None] * 2, "account_number": [6800, 6800], "amount": [1.0, 2.0], "description": ["a", "b"]})
    sc = SC.score({}, gt, {"missing_vat": hits})
    row = sc["types"].set_index("defect_type").loc["missing_vat_code"]
    assert (row["hits"], row["found"], row["mapping"]) == (2, 2, "aggregate") and row["recall"] == pytest.approx(2 / 3)


def test_by_family_sums():
    gt = _gt([{"defect_id": "1", "defect_type": "weekend_posting", "table_name": "vouchers", "record_id": 1, "family": "general_ledger"},
              {"defect_id": "2", "defect_type": "unrealistic_hours", "table_name": "hour_entries", "record_id": 1}])
    gt["findable"], gt["found"] = [True, False], [True, False]
    fam = SC.by_family(gt).set_index("family")
    assert fam.loc["general_ledger", ["injected", "findable", "found"]].tolist() == [1, 1, 1]
    assert fam.loc["sales_and_hours", ["injected", "findable", "found"]].tolist() == [1, 0, 0]


DIRTY = "/Users/maykel/Desktop/Symulator danych tripletex/norfingen_export_dirty.xlsx"


@pytest.mark.skipif(not __import__("os").path.exists(DIRTY), reason="local dirty export not available")
def test_reference_dirty_export_scores_perfectly_on_unbalanced_and_weekend():
    from semantic import dq

    with open(DIRTY, "rb") as fh:
        sheets = dq.read_workbook(fh.read())
    sc = SC.score(sheets, dq.ground_truth(sheets), D.run_all(sheets))
    t = sc["types"].set_index("defect_type")
    for dtype in ("unbalanced_ore_rounding", "unbalanced_voucher", "sign_flipped", "weekend_posting"):
        assert t.loc[dtype, "precision"] == 1.0 and t.loc[dtype, "recall"] == 1.0
    assert sc["overall"]["findable"] == 203 and sc["overall"]["found"] == 203
