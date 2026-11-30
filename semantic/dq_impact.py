"""Effect of the defects on the numbers: KPIs computed from the ledger sheet of an export (Postingi_GL) and the sales
sheet, a drift table of a dirty export against a clean one, and the measurable effect of each defect family.
Pure pandas; works on any export that has the sheets it needs and says what is missing instead of failing."""
import pandas as pd

from semantic import dq_detectors as D

MEASURES = ("revenue", "ebit", "receivables", "payables", "bank", "invoices", "vouchers")
FLOW = ("revenue", "ebit")
BALANCE = ("receivables", "payables", "bank")
COUNT = ("invoices", "vouchers")


def _gl(sheets: dict) -> pd.DataFrame | None:
    gl = sheets.get("Postingi_GL")
    if gl is None or not {"date", "account_number", "amount"} <= set(gl.columns):
        return None
    gl = gl[["date", "account_number", "amount", *(["voucher_number"] if "voucher_number" in gl.columns else [])]].copy()
    gl["date"] = pd.to_datetime(gl["date"])
    return gl


def monthly_kpis(sheets: dict) -> pd.DataFrame | None:
    """Per month: revenue (3000-3999), EBIT (all of 3000-7999, revenue positive), and the month-end balances of
    receivables (1500), supplier payables (2400, shown positive) and the bank (1910). None without a ledger sheet."""
    gl = _gl(sheets)
    if gl is None:
        return None
    gl["month"] = gl["date"].dt.to_period("M").dt.to_timestamp()
    acc = gl["account_number"]
    flow = pd.DataFrame({
        "revenue": -gl["amount"].where(acc.between(3000, 3999), 0.0),
        "ebit": -gl["amount"].where(acc.between(3000, 7999), 0.0),
        "receivables": gl["amount"].where(acc == 1500, 0.0),
        "payables": -gl["amount"].where(acc == 2400, 0.0),
        "bank": gl["amount"].where(acc == 1910, 0.0),
    }).groupby(gl["month"]).sum()
    flow[list(BALANCE)] = flow[list(BALANCE)].cumsum()
    return flow.round(2).reset_index()


def yearly_kpis(sheets: dict) -> pd.DataFrame | None:
    """Per year: revenue and EBIT of the year, balances at the last month of the year, the number of sales invoices
    (distinct order_id by invoice year) and of vouchers (distinct voucher_number). A count the export cannot give is NaN."""
    m = monthly_kpis(sheets)
    if m is None:
        return None
    m["year"] = m["month"].dt.year
    y = m.groupby("year").agg(revenue=("revenue", "sum"), ebit=("ebit", "sum"), receivables=("receivables", "last"),
                              payables=("payables", "last"), bank=("bank", "last"))
    fs = sheets.get("Faktury_sprzedazy")
    if fs is not None and {"order_id", "invoice_date"} <= set(fs.columns):
        y["invoices"] = fs.assign(year=pd.to_datetime(fs["invoice_date"]).dt.year).groupby("year")["order_id"].nunique()
    else:
        y["invoices"] = float("nan")
    gl = _gl(sheets)
    if "voucher_number" in gl.columns:
        y["vouchers"] = gl.assign(year=gl["date"].dt.year).groupby("year")["voucher_number"].nunique()
    else:
        y["vouchers"] = float("nan")
    return y.round(2).reset_index()


def missing_for_comparison(sheets: dict) -> list[str]:
    """What an export lacks for the KPIs (shown to the user)."""
    out = []
    gl = sheets.get("Postingi_GL")
    if gl is None:
        return ["Postingi_GL"]
    out += [f"Postingi_GL.{c}" for c in ("date", "account_number", "amount") if c not in gl.columns]
    if "voucher_number" not in gl.columns:
        out.append("Postingi_GL.voucher_number")
    fs = sheets.get("Faktury_sprzedazy")
    if fs is None or not {"order_id", "invoice_date"} <= set(fs.columns):
        out.append("Faktury_sprzedazy.order_id/invoice_date")
    return out


def drift_table(dirty: pd.DataFrame, clean: pd.DataFrame) -> pd.DataFrame:
    """Dirty against clean per year and measure: dirty, clean, absolute and percentage difference (dirty - clean)."""
    d = dirty.melt("year", list(MEASURES), var_name="measure", value_name="dirty")
    c = clean.melt("year", list(MEASURES), var_name="measure", value_name="clean")
    t = d.merge(c, on=["year", "measure"], how="inner")
    t["diff"] = t["dirty"] - t["clean"]
    t["pct"] = (t["diff"] / t["clean"].abs().where(t["clean"].abs() > 0.005)) * 100
    t["measure"] = pd.Categorical(t["measure"], MEASURES, ordered=True)
    return t.sort_values(["measure", "year"]).reset_index(drop=True)


def top_months(dirty_m: pd.DataFrame, clean_m: pd.DataFrame, measure: str, n: int = 10) -> pd.DataFrame:
    """The months where a monthly measure differs most between the dirty and the clean export (by absolute difference)."""
    t = dirty_m[["month", measure]].merge(clean_m[["month", measure]], on="month", suffixes=("_dirty", "_clean"))
    t["diff"] = t[f"{measure}_dirty"] - t[f"{measure}_clean"]
    t = t.rename(columns={f"{measure}_dirty": "dirty", f"{measure}_clean": "clean"})
    t["pct"] = (t["diff"] / t["clean"].abs().where(t["clean"].abs() > 0.005)) * 100
    return t.reindex(t["diff"].abs().sort_values(ascending=False).index).head(n).reset_index(drop=True)


def family_effects(sheets: dict, results: dict[str, pd.DataFrame]) -> list[dict]:
    """Measurable effect of each defect family on the numbers, from the detector hits (no clean file needed):
    {key, value (a number or None), unit, n}. The text explaining each one is a translation."""
    out = []
    fs = sheets.get("Faktury_sprzedazy")
    dup_s = results.get("dup_sales", pd.DataFrame())
    if fs is not None and not dup_s.empty and {"order_id", "amount_excluding_vat_currency", "amount_currency"} <= set(fs.columns):
        rows = fs[fs["order_id"].isin(dup_s["order_id"])]
        out.append({"key": "dup_sales", "n": int(dup_s["order_id"].nunique()),
                    "value": float(rows["amount_excluding_vat_currency"].sum()), "value2": float(rows["amount_currency"].sum())})
    else:
        out.append({"key": "dup_sales", "n": 0, "value": 0.0, "value2": 0.0})
    dup_p = results.get("dup_purchase", pd.DataFrame())
    unpaid = float((dup_p.loc[dup_p["kind"] == "open", "amount_currency"]).sum()) if not dup_p.empty else 0.0
    twice = float((dup_p.loc[dup_p["kind"] == "paid_twice", "amount_currency"]).sum()) if not dup_p.empty else 0.0
    out.append({"key": "dup_purchase", "n": int(len(dup_p)), "value": unpaid, "value2": twice})
    ub = results.get("unbalanced", pd.DataFrame())
    out.append({"key": "unbalanced", "n": int(len(ub)), "value": float(ub["imbalance"].abs().sum()) if not ub.empty else 0.0,
                "value2": float(pd.to_datetime(ub["date"]).dt.to_period("M").nunique()) if not ub.empty else 0.0})
    mv = results.get("missing_vat", pd.DataFrame())
    out.append({"key": "missing_vat", "n": int(len(mv)), "value": float(mv["amount"].sum() * 0.25) if not mv.empty else 0.0, "value2": 0.0})
    mc = results.get("miscoded", pd.DataFrame())
    out.append({"key": "miscoded", "n": int(len(mc)), "value": float(mc["amount"].abs().sum()) if not mc.empty else 0.0, "value2": 0.0})
    nv = results.get("net_vat", pd.DataFrame())
    out.append({"key": "net_vat", "n": int(len(nv)), "value": float(nv["difference"].sum()) if not nv.empty else 0.0, "value2": 0.0})
    wc = results.get("wrong_customer", pd.DataFrame())
    out.append({"key": "wrong_customer", "n": int(len(wc)), "value": float(wc["amount"].sum()) if not wc.empty else 0.0, "value2": 0.0})
    for key, rkey in (("due_dates", "sales_due"), ("terms", "no_terms"), ("weekend", "weekend"), ("master", "name_differs")):
        out.append({"key": key, "n": int(len(results.get(rkey, pd.DataFrame()))), "value": None, "value2": None})
    return out
