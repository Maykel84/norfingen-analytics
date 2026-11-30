import pandas as pd
import pytest

from semantic import dq_detectors as D


def gl(rows: list[tuple]) -> pd.DataFrame:
    cols = ["date", "voucher_number", "voucher_type", "description", "account_number", "amount", "vat_amount",
            "customer_id", "supplier_id", "department_id"]
    df = pd.DataFrame(rows, columns=cols)
    df["date"] = pd.to_datetime(df["date"])
    return df


def test_unbalanced_vouchers_sizes_and_float_noise():
    rows = [
        ("2025-01-02", 1, "BANK", "a", 1910, 100.00, None, None, None, None), ("2025-01-02", 1, "BANK", "a", 2400, -100.00, None, None, None, None),
        ("2025-01-02", 2, "BANK", "b", 1910, 100.03, None, None, None, None), ("2025-01-02", 2, "BANK", "b", 2400, -100.00, None, None, None, None),
        ("2025-01-02", 3, "BANK", "c", 1910, 100.05, None, None, None, None), ("2025-01-02", 3, "BANK", "c", 2400, -100.00, None, None, None, None),
        ("2025-01-02", 4, "BANK", "d", 1910, 217.00, None, None, None, None), ("2025-01-02", 4, "BANK", "d", 2400, -100.00, None, None, None, None),
        ("2025-01-02", 5, "BANK", "e", 1910, 5000.0, None, None, None, None), ("2025-01-02", 5, "BANK", "e", 2400, -100.00, None, None, None, None),
    ]
    out = D.unbalanced_vouchers({"Postingi_GL": gl(rows)}).set_index("voucher_number")
    assert list(out.index) == [2, 3, 4, 5]  # voucher 1 balances
    assert out["kind"].to_dict() == {2: "rounding", 3: "rounding", 4: "unbalanced", 5: "sign_flipped"}


def test_weekend_postings_only_operating_cost():
    rows = [
        ("2025-03-01", 1, "OPERATING_COST", "sat", 6300, 10, None, None, None, 4),  # Saturday
        ("2025-03-03", 2, "OPERATING_COST", "mon", 6300, 10, None, None, None, 4),
        ("2025-03-02", 3, "BANK", "sun bank", 1910, 10, None, None, None, None),   # not an operating-cost voucher
    ]
    assert D.weekend_postings({"Postingi_GL": gl(rows)})["voucher_number"].tolist() == [1]


def test_missing_vat_code_needs_a_2710_line_in_the_voucher():
    rows = [
        ("2025-03-03", 1, "INCOMING_INVOICE", "x", 6800, 100, None, None, 1, 4), ("2025-03-03", 1, "INCOMING_INVOICE", "x", 2710, 25, None, None, 1, None),
        ("2025-03-03", 2, "OPERATING_COST", "y", 7350, 50, None, None, None, 4),    # no 2710: legitimately without VAT
        ("2025-03-03", 3, "INCOMING_INVOICE", "z", 6800, 100, 25, None, 1, 4), ("2025-03-03", 3, "INCOMING_INVOICE", "z", 2710, 25, None, None, 1, None),
    ]
    out = D.missing_vat_code({"Postingi_GL": gl(rows)})
    assert out["voucher_number"].tolist() == [1] and out["account_number"].tolist() == [6800]


def test_miscoded_account_uses_the_department_rule():
    rows = [
        ("2025-03-03", 1, "OPERATING_COST", "ok", 6300, 10, None, None, None, 4),
        ("2025-03-03", 2, "OPERATING_COST", "bad", 6300, 10, None, None, None, 2),
        ("2025-03-03", 3, "INCOMING_INVOICE", "ok", 4291, 10, 2.5, None, 1, 3),
        ("2025-03-03", 4, "SALARY", "payroll is not checked", 5000, 10, None, None, None, 2),
        ("2025-03-03", 5, "OPERATING_COST", "payroll account has no rule", 5000, 10, None, None, None, 2),
    ]
    out = D.miscoded_account({"Postingi_GL": gl(rows)})
    assert out["voucher_number"].tolist() == [2] and out["expected_department"].tolist() == [4]


def test_duplicate_supplier_invoices_classified_by_vouchers():
    inv = pd.DataFrame({
        "invoice_number": ["A-1", "A-1x", "B-1", "B-1y", "C-1", "C-1z", "D-1"],
        "supplier_id": [1, 1, 2, 2, 3, 3, 4], "invoice_date": ["2025-01-01"] * 7,
        "amount_currency": [100, 100, 200, 200, 300, 300, 400],
    })
    rows = [
        ("2025-01-05", 10, "INCOMING_INVOICE", "Storno A-1x — S", 2400, 100, None, None, 1, None),
        ("2025-01-06", 11, "BANK", "Utbetaling B-1", 1910, 200, None, None, 2, None),
        ("2025-01-07", 12, "BANK", "Utbetaling B-1y", 1910, 200, None, None, 2, None),
        ("2025-01-08", 13, "BANK", "Utbetaling C-1", 1910, 300, None, None, 3, None),
    ]
    out = D.duplicate_supplier_invoices({"Faktury_zakupu": inv, "Postingi_GL": gl(rows)})
    kinds = {tuple(r.invoice_numbers): r.kind for r in out.itertuples()}
    assert kinds == {("A-1", "A-1x"): "reversed", ("B-1", "B-1y"): "paid_twice", ("C-1", "C-1z"): "open"}


def test_purchase_due_and_net_vat():
    inv = pd.DataFrame({
        "invoice_number": ["a", "b", "c"], "supplier_id": [1, 2, 3],
        "invoice_date": ["2025-02-01", "2025-02-01", "2025-02-01"], "payment_due_date": ["2025-01-15", "2025-03-01", "2025-03-01"],
        "amount_excluding_vat_currency": [100.0, 100.0, 100.0], "vat_amount_currency": [25.0, 25.0, 30.0], "amount_currency": [125.0, 125.0, 125.0],
    })
    assert D.purchase_due_before_invoice({"Faktury_zakupu": inv})["invoice_number"].tolist() == ["a"]
    out = D.net_plus_vat_not_gross({"Faktury_zakupu": inv})
    assert out["invoice_number"].tolist() == ["c"] and out["difference"].tolist() == [5.0]


def _sales(rows: list[dict]) -> pd.DataFrame:
    base = {"customer_id": 1, "customer_number": "K01", "customer_name": "A AS", "postal_code": "1234", "paid_amount": 0.0,
            "credited_amount": 0.0, "amount_currency": 125.0, "amount_excluding_vat_currency": 100.0}
    return pd.DataFrame([{**base, **r} for r in rows])


def test_sales_due_before_invoice_counts_orders_not_lines():
    fs = _sales([
        {"order_id": 1, "invoice_date": "2025-02-10", "payment_due_date": "2025-02-01"},
        {"order_id": 1, "invoice_date": "2025-02-10", "payment_due_date": "2025-02-01"},   # second line of the same invoice
        {"order_id": 2, "invoice_date": "2025-02-10", "payment_due_date": "2025-03-12"},
        {"order_id": 3, "invoice_date": "2025-02-10", "payment_due_date": None},
    ])
    assert D.sales_due_before_invoice({"Faktury_sprzedazy": fs})["order_id"].tolist() == [1]
    assert D.missing_payment_terms({"Faktury_sprzedazy": fs})["order_id"].tolist() == [3]


def test_duplicate_sales_invoices_later_unpaid_copy_one_day_apart():
    fs = _sales([
        {"order_id": 1, "invoice_date": "2025-02-10", "payment_due_date": "2025-03-12", "paid_amount": 125.0},
        {"order_id": 2, "invoice_date": "2025-02-11", "payment_due_date": "2025-03-13"},                    # copy, never paid
        {"order_id": 3, "invoice_date": "2025-04-10", "payment_due_date": "2025-05-12", "customer_id": 2},   # other customer, same amount
        {"order_id": 4, "invoice_date": "2025-06-10", "payment_due_date": "2025-07-12"},                    # same amount, months apart
    ])
    out = D.duplicate_sales_invoices({"Faktury_sprzedazy": fs})
    assert out["order_id"].tolist() == [2] and out["original_order_id"].tolist() == [1]


def test_customer_name_differs_from_voucher_text_and_kind():
    fs = _sales([
        {"order_id": 1, "customer_id": 1, "customer_number": "K01", "customer_name": "Grenland nEergi AS", "invoice_date": "2025-02-10"},
        {"order_id": 2, "customer_id": 2, "customer_number": "K02", "customer_name": "Moss  Elektro AS ", "invoice_date": "2025-02-10"},
        {"order_id": 3, "customer_id": 3, "customer_number": "K03", "customer_name": "Fine AS", "invoice_date": "2025-02-10"},
    ])
    rows = [
        ("2025-02-10", 1, "OUTGOING_INVOICE", "Faktura K01 2025-02-10 — Grenland Energi AS", 1500, 125, None, 1, None, None),
        ("2025-02-10", 2, "OUTGOING_INVOICE", "Faktura K02 2025-02-10 — Moss Elektro AS", 1500, 125, None, 2, None, None),
        ("2025-02-10", 3, "OUTGOING_INVOICE", "Faktura K03 2025-02-10 — Fine AS", 1500, 125, None, 3, None, None),
    ]
    out = D.customer_name_differs({"Faktury_sprzedazy": fs, "Postingi_GL": gl(rows)}).set_index("customer_id")
    assert out["kind"].to_dict() == {1: "typo", 2: "case_or_spacing"}


def test_postal_code_pads_numeric_excel_cells_and_flags_bad_strings():
    fs = _sales([
        {"order_id": 1, "customer_id": 1, "postal_code": "5003"}, {"order_id": 2, "customer_id": 2, "postal_code": 150},   # 0150 lost its zero
        {"order_id": 3, "customer_id": 3, "postal_code": "0AB1"}, {"order_id": 4, "customer_id": 4, "postal_code": "15 0"},
        {"order_id": 5, "customer_id": 5, "postal_code": 15},                                                                # too short even padded
    ])
    for df in (fs,):
        df["invoice_date"] = "2025-02-10"
    out = D.invalid_postal_code({"Faktury_sprzedazy": fs})
    assert sorted(out["customer_id"]) == [3, 4]  # 15 pads to 0015: a valid code shape


def test_duplicate_customer_number():
    fs = _sales([{"order_id": 1, "customer_id": 1, "customer_number": "K23"}, {"order_id": 2, "customer_id": 2, "customer_number": "K23"},
                 {"order_id": 3, "customer_id": 3, "customer_number": "K24"}])
    out = D.duplicate_customer_number({"Faktury_sprzedazy": fs})
    assert out["customer_number"].tolist() == ["K23"] and out["customer_ids"].tolist() == [[1, 2]]


def test_receivable_on_wrong_customer_matches_by_date_and_amount_not_number():
    # customer 2 carries the number K23 that the voucher text of customer 1's invoice does not use
    fs = _sales([
        {"order_id": 1, "customer_id": 1, "customer_number": "K23", "invoice_date": "2025-02-10", "amount_currency": 125.0},
        {"order_id": 2, "customer_id": 3, "customer_number": "K03", "invoice_date": "2025-02-11", "amount_currency": 300.0},
    ])
    rows = [
        ("2025-02-10", 1, "OUTGOING_INVOICE", "Faktura K01 2025-02-10 — A", 1500, 125.0, None, 1, None, None),   # right customer
        ("2025-02-11", 2, "OUTGOING_INVOICE", "Faktura K03 2025-02-11 — C", 1500, 300.0, None, 9, None, None),   # wrong customer
    ]
    out = D.receivable_on_wrong_customer({"Faktury_sprzedazy": fs, "Postingi_GL": gl(rows)})
    assert out["voucher_number"].tolist() == [2] and out["expected_customer_ids"].tolist() == [[3]]


def test_detectors_return_empty_frames_when_sheets_are_missing():
    for rule in D.RULES:
        assert rule.func({}).empty


def test_run_all_covers_every_rule_and_counts_distinct_keys():
    res = D.run_all({})
    assert set(res) == {r.key for r in D.RULES}
    weekend = next(r for r in D.RULES if r.key == "weekend")
    assert D.hit_count(weekend, pd.DataFrame({"voucher_number": [1, 1, 2]})) == 2


DIRTY = "/Users/maykel/Desktop/Symulator danych tripletex/norfingen_export_dirty.xlsx"


@pytest.mark.skipif(not __import__("os").path.exists(DIRTY), reason="local dirty export not available")
def test_reference_dirty_export_hits_match_the_expected_counts():
    from semantic import dq

    with open(DIRTY, "rb") as fh:
        res = D.run_all(dq.read_workbook(fh.read()))
    got = {r.key: D.hit_count(r, res[r.key]) for r in D.RULES}
    assert got == {r.key: r.expected for r in D.RULES}
    assert res["unbalanced"]["kind"].value_counts().to_dict() == {"rounding": 20, "unbalanced": 8, "sign_flipped": 6}
    assert res["dup_purchase"]["kind"].value_counts().to_dict() == {"open": 4, "reversed": 4, "paid_twice": 4}
