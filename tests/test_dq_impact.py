import pandas as pd
import pytest

from semantic import dq_impact as I


def _gl(rows):
    return pd.DataFrame(rows, columns=["date", "voucher_number", "account_number", "amount"])


def test_monthly_and_yearly_kpis_signs_and_cumulative_balances():
    gl = _gl([
        ("2024-01-10", 1, 1500, 125.0), ("2024-01-10", 1, 3000, -100.0), ("2024-01-10", 1, 2700, -25.0),
        ("2024-02-10", 2, 6300, 30.0), ("2024-02-10", 2, 1910, -30.0),
        ("2025-01-05", 3, 1500, 62.5), ("2025-01-05", 3, 3000, -50.0), ("2025-01-05", 3, 2700, -12.5),
        ("2025-01-06", 4, 2400, -80.0), ("2025-01-06", 4, 4291, 80.0),
    ])
    fs = pd.DataFrame({"order_id": [1, 2, 2], "invoice_date": ["2024-01-10", "2025-01-05", "2025-01-05"]})
    m = I.monthly_kpis({"Postingi_GL": gl}).set_index("month")
    assert m.loc[pd.Timestamp("2024-01-01"), "revenue"] == 100.0 and m.loc[pd.Timestamp("2024-02-01"), "ebit"] == -30.0
    assert m.loc[pd.Timestamp("2025-01-01"), "receivables"] == 187.5   # cumulative 125 + 62.5
    y = I.yearly_kpis({"Postingi_GL": gl, "Faktury_sprzedazy": fs}).set_index("year")
    assert y.loc[2024, "revenue"] == 100.0 and y.loc[2024, "ebit"] == 70.0
    assert y.loc[2025, "receivables"] == 187.5 and y.loc[2025, "payables"] == 80.0 and y.loc[2025, "bank"] == -30.0
    assert y.loc[2024, "invoices"] == 1 and y.loc[2025, "invoices"] == 1 and y.loc[2025, "vouchers"] == 2


def test_missing_for_comparison_names_what_is_absent():
    assert I.missing_for_comparison({}) == ["Postingi_GL"]
    gl = _gl([("2024-01-10", 1, 1500, 1.0)]).drop(columns="voucher_number")
    miss = I.missing_for_comparison({"Postingi_GL": gl})
    assert "Postingi_GL.voucher_number" in miss and "Faktury_sprzedazy.order_id/invoice_date" in miss
    y = I.yearly_kpis({"Postingi_GL": gl})
    assert y["vouchers"].isna().all() and y["invoices"].isna().all()


def test_drift_table_and_top_months():
    clean = _gl([("2024-01-10", 1, 3000, -100.0), ("2024-02-10", 2, 3000, -100.0)])
    dirty = _gl([("2024-01-10", 1, 3000, -100.0), ("2024-02-10", 2, 3000, -100.0), ("2024-02-11", 3, 3000, -100.0)])
    dy, cy = I.yearly_kpis({"Postingi_GL": dirty}), I.yearly_kpis({"Postingi_GL": clean})
    t = I.drift_table(dy, cy)
    rev = t[(t["measure"] == "revenue") & (t["year"] == 2024)].iloc[0]
    assert (rev["dirty"], rev["clean"], rev["diff"]) == (300.0, 200.0, 100.0) and rev["pct"] == pytest.approx(50.0)
    top = I.top_months(I.monthly_kpis({"Postingi_GL": dirty}), I.monthly_kpis({"Postingi_GL": clean}), "revenue", 1)
    assert top["month"].iloc[0] == pd.Timestamp("2024-02-01") and top["diff"].iloc[0] == 100.0


def test_family_effects_values_from_hits():
    fs = pd.DataFrame({"order_id": [7, 7], "amount_excluding_vat_currency": [100.0, 50.0], "amount_currency": [125.0, 62.5]})
    res = {
        "dup_sales": pd.DataFrame({"order_id": [7]}),
        "dup_purchase": pd.DataFrame({"kind": ["open", "paid_twice", "reversed"], "amount_currency": [10.0, 20.0, 30.0]}),
        "unbalanced": pd.DataFrame({"imbalance": [-5.0, 2.0], "date": ["2024-01-01", "2024-01-20"]}),
    }
    eff = {e["key"]: e for e in I.family_effects({"Faktury_sprzedazy": fs}, res)}
    assert eff["dup_sales"]["value"] == 150.0 and eff["dup_sales"]["value2"] == 187.5
    assert (eff["dup_purchase"]["value"], eff["dup_purchase"]["value2"]) == (10.0, 20.0)
    assert eff["unbalanced"]["value"] == 7.0 and eff["unbalanced"]["value2"] == 1.0
