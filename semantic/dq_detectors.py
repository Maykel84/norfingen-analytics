"""Rule-based data-quality detectors on the sheets of a NorFinGen export (pandas only, no SQL).

Each detector is a small pure function: sheets in, a DataFrame of flagged records out, carrying the keys needed to
compare a hit with the ground truth later (voucher_number, invoice_number, order_id, customer_id, ...). They use
only the rules below; they never look at invoice-number suffixes, ground-truth text or any other leak."""
import re
from dataclasses import dataclass
from typing import Callable

import pandas as pd

Sheets = dict[str, pd.DataFrame]

# department of an operating account (the ledger's department rule); payroll accounts follow the employee
DEPARTMENT_RULE: dict[int, int] = {
    3000: 1, 3100: 1, 4290: 2, 4292: 2, 4291: 3, 6410: 3, 6540: 3, 7000: 1, 7320: 1, 7420: 1,
    5900: 4, 6015: 4, 6300: 4, 6600: 4, 6700: 4, 6800: 4, 6900: 4, 7350: 4, 7500: 4, 7790: 4, 7830: 4,
}
ROUNDING_MAX = 0.05
SIGN_FLIP_MIN = 250.0
_INVOICE_TEXT = re.compile(r"^Faktura (\S+) (\d{4}-\d{2}-\d{2}) \S (.+)$")


def _sheet(sheets: Sheets, name: str, columns: tuple[str, ...] = ()) -> pd.DataFrame | None:
    df = sheets.get(name)
    if df is None or any(c not in df.columns for c in columns):
        return None
    return df


def _empty(*columns: str) -> pd.DataFrame:
    return pd.DataFrame(columns=list(columns))


# ---- general ledger ---------------------------------------------------------------------------------
def unbalanced_vouchers(sheets: Sheets) -> pd.DataFrame:
    """Vouchers whose lines do not sum to zero (abs(sum) > 0.004). Classified by the size of the gap: up to
    0.05 an ore-rounding difference, up to 250 an unbalanced voucher, above that a flipped sign (the gap is
    twice the VAT)."""
    gl = _sheet(sheets, "Postingi_GL", ("voucher_number", "amount"))
    if gl is None:
        return _empty("voucher_number", "date", "voucher_type", "imbalance", "kind")
    v = gl.groupby("voucher_number").agg(
        date=("date", "first"), voucher_type=("voucher_type", "first"), imbalance=("amount", "sum")).reset_index()
    v = v[v["imbalance"].abs() > 0.004].copy()
    v["imbalance"] = v["imbalance"].round(2)  # 0.05 is a rounding gap, not float noise just above it
    size = v["imbalance"].abs()
    v["kind"] = pd.cut(size, [0, ROUNDING_MAX, SIGN_FLIP_MIN, float("inf")],
                       labels=["rounding", "unbalanced", "sign_flipped"]).astype(str)
    return v.reset_index(drop=True)


def weekend_postings(sheets: Sheets) -> pd.DataFrame:
    """OPERATING_COST vouchers dated on a Saturday or Sunday (they are booked on working days)."""
    gl = _sheet(sheets, "Postingi_GL", ("voucher_number", "voucher_type", "date"))
    if gl is None:
        return _empty("voucher_number", "date", "weekday", "description")
    v = gl[gl["voucher_type"] == "OPERATING_COST"].groupby("voucher_number").agg(
        date=("date", "first"), description=("description", "first")).reset_index()
    v["date"] = pd.to_datetime(v["date"])
    v = v[v["date"].dt.dayofweek >= 5].copy()
    v["weekday"] = v["date"].dt.day_name()
    return v.reset_index(drop=True)


def missing_vat_code(sheets: Sheets) -> pd.DataFrame:
    """Expense lines (accounts 4000-7999) with an empty vat_amount inside a voucher that has an input-VAT line
    (2710): the VAT code was left off the line."""
    gl = _sheet(sheets, "Postingi_GL", ("voucher_number", "account_number", "vat_amount"))
    if gl is None:
        return _empty("voucher_number", "date", "account_number", "amount")
    with_vat = set(gl.loc[gl["account_number"] == 2710, "voucher_number"])
    m = gl["account_number"].between(4000, 7999) & gl["vat_amount"].isna() & gl["voucher_number"].isin(with_vat)
    return gl.loc[m, ["voucher_number", "date", "account_number", "amount", "description"]].reset_index(drop=True)


def miscoded_account(sheets: Sheets) -> pd.DataFrame:
    """Lines of OPERATING_COST / INCOMING_INVOICE vouchers whose department differs from the department rule
    of their account (the account was moved to one of another department)."""
    gl = _sheet(sheets, "Postingi_GL", ("voucher_number", "voucher_type", "account_number", "department_id"))
    if gl is None:
        return _empty("voucher_number", "date", "account_number", "department_id", "expected_department", "amount")
    d = gl[gl["voucher_type"].isin(["OPERATING_COST", "INCOMING_INVOICE"]) & gl["account_number"].isin(DEPARTMENT_RULE)].copy()
    d["expected_department"] = d["account_number"].map(DEPARTMENT_RULE)
    d = d[d["department_id"] != d["expected_department"]]
    return d[["voucher_number", "date", "account_number", "department_id", "expected_department", "amount", "description"]].reset_index(drop=True)


# ---- purchase documents -------------------------------------------------------------------------------
def duplicate_supplier_invoices(sheets: Sheets) -> pd.DataFrame:
    """Groups of purchase invoices with the same supplier, invoice date and gross amount under more than one
    invoice number. Classified with the vouchers: a 'Storno <number>' voucher = reversed; two 'Utbetaling'
    (payment) vouchers for the numbers of the group = paid twice; otherwise the duplicate is still open."""
    inv = _sheet(sheets, "Faktury_zakupu", ("invoice_number", "supplier_id", "invoice_date", "amount_currency"))
    cols = ["group_id", "supplier_id", "invoice_date", "amount_currency", "invoice_numbers", "n_invoices", "kind"]
    if inv is None:
        return _empty(*cols)
    key = ["supplier_id", "invoice_date", "amount_currency"]
    grp = inv.groupby(key).agg(invoice_numbers=("invoice_number", lambda s: sorted(s)), n_invoices=("invoice_number", "nunique")).reset_index()
    grp = grp[grp["n_invoices"] > 1].copy()
    gl = _sheet(sheets, "Postingi_GL", ("voucher_number", "description"))
    kinds = []
    if gl is not None and not grp.empty:
        desc = gl.drop_duplicates("voucher_number")["description"].fillna("")
        for numbers in grp["invoice_numbers"]:
            storno = sum(d.startswith("Storno") and any(n in d for n in numbers) for d in desc)
            paid = sum(d.startswith("Utbetaling") and any(n in d for n in numbers) for d in desc)
            kinds.append("reversed" if storno else "paid_twice" if paid >= 2 else "open")
    else:
        kinds = ["unknown"] * len(grp)
    grp["kind"] = kinds
    grp["group_id"] = range(1, len(grp) + 1)
    return grp[cols].reset_index(drop=True)


def purchase_due_before_invoice(sheets: Sheets) -> pd.DataFrame:
    """Purchase invoices whose payment due date is before the invoice date."""
    inv = _sheet(sheets, "Faktury_zakupu", ("invoice_number", "invoice_date", "payment_due_date"))
    if inv is None:
        return _empty("invoice_number", "supplier_id", "invoice_date", "payment_due_date")
    m = pd.to_datetime(inv["payment_due_date"]) < pd.to_datetime(inv["invoice_date"])
    return inv.loc[m, ["invoice_number", "supplier_id", "invoice_date", "payment_due_date"]].reset_index(drop=True)


def net_plus_vat_not_gross(sheets: Sheets) -> pd.DataFrame:
    """Purchase invoices where net + VAT differs from gross by more than 0.01."""
    inv = _sheet(sheets, "Faktury_zakupu", ("invoice_number", "amount_excluding_vat_currency", "vat_amount_currency", "amount_currency"))
    if inv is None:
        return _empty("invoice_number", "supplier_id", "net", "vat", "gross", "difference")
    diff = inv["amount_excluding_vat_currency"] + inv["vat_amount_currency"] - inv["amount_currency"]
    out = inv.loc[diff.abs() > 0.01, ["invoice_number", "supplier_id", "amount_excluding_vat_currency", "vat_amount_currency", "amount_currency"]].copy()
    out.columns = ["invoice_number", "supplier_id", "net", "vat", "gross"]
    out["difference"] = diff[diff.abs() > 0.01].round(2)
    return out.reset_index(drop=True)


# ---- sales invoices and customers ----------------------------------------------------------------------
def _invoices(sheets: Sheets) -> pd.DataFrame | None:
    return _sheet(sheets, "Faktury_sprzedazy", ("order_id", "customer_id", "invoice_date", "payment_due_date"))


def sales_due_before_invoice(sheets: Sheets) -> pd.DataFrame:
    """Sales invoices (one row per order, the sheet has one row per line) whose due date is before the invoice date."""
    fs = _invoices(sheets)
    if fs is None:
        return _empty("order_id", "customer_id", "invoice_date", "payment_due_date")
    m = pd.to_datetime(fs["payment_due_date"]) < pd.to_datetime(fs["invoice_date"])
    return fs.loc[m, ["order_id", "customer_id", "invoice_date", "payment_due_date"]].drop_duplicates("order_id").reset_index(drop=True)


def missing_payment_terms(sheets: Sheets) -> pd.DataFrame:
    """Sales invoices with no payment due date."""
    fs = _invoices(sheets)
    if fs is None:
        return _empty("order_id", "customer_id", "invoice_date")
    return fs.loc[fs["payment_due_date"].isna(), ["order_id", "customer_id", "invoice_date"]].drop_duplicates("order_id").reset_index(drop=True)


def duplicate_sales_invoices(sheets: Sheets) -> pd.DataFrame:
    """Pairs of invoices of the same customer with the same set of line amounts, issued one day apart, where the
    later one was never paid or credited (a re-issued copy). The later invoice is flagged, the earlier is the
    original."""
    fs = _sheet(sheets, "Faktury_sprzedazy", ("order_id", "customer_id", "invoice_date", "amount_excluding_vat_currency", "paid_amount", "credited_amount"))
    cols = ["order_id", "original_order_id", "customer_id", "invoice_date", "original_invoice_date"]
    if fs is None:
        return _empty(*cols)
    per = fs.groupby("order_id").agg(
        customer_id=("customer_id", "first"), invoice_date=("invoice_date", "first"),
        paid=("paid_amount", "max"), credited=("credited_amount", "max"),
        signature=("amount_excluding_vat_currency", lambda s: tuple(sorted(round(x, 2) for x in s)))).reset_index()
    per["invoice_date"] = pd.to_datetime(per["invoice_date"])
    rows = []
    for (_, _), g in per.groupby(["customer_id", "signature"]):
        if len(g) < 2:
            continue
        g = g.sort_values(["invoice_date", "order_id"])
        prev = None
        for r in g.itertuples():
            if prev is not None and (r.invoice_date - prev.invoice_date).days == 1 and (r.paid or 0) == 0 and (r.credited or 0) == 0:
                rows.append({"order_id": r.order_id, "original_order_id": prev.order_id, "customer_id": r.customer_id,
                             "invoice_date": r.invoice_date, "original_invoice_date": prev.invoice_date})
            prev = r
    return pd.DataFrame(rows, columns=cols)


def _voucher_names(sheets: Sheets) -> pd.DataFrame | None:
    """customer_number, invoice date and customer name as written in the text of the sales vouchers."""
    gl = _sheet(sheets, "Postingi_GL", ("voucher_type", "description", "voucher_number"))
    if gl is None:
        return None
    t = gl.loc[gl["voucher_type"] == "OUTGOING_INVOICE", ["voucher_number", "description"]].drop_duplicates("voucher_number")
    parsed = t["description"].astype(str).str.extract(_INVOICE_TEXT)
    parsed.columns = ["customer_number", "date", "voucher_name"]
    parsed["voucher_number"] = t["voucher_number"].values
    return parsed.dropna(subset=["customer_number"])


def customer_name_differs(sheets: Sheets) -> pd.DataFrame:
    """Customers whose customer_name differs from the name in the text of their own invoice vouchers
    ('Faktura <number> <date> - <name>'): a typo, a wrong case, a double or trailing space."""
    fs = _sheet(sheets, "Faktury_sprzedazy", ("customer_id", "customer_number", "customer_name", "invoice_date"))
    cols = ["customer_id", "customer_number", "customer_name", "voucher_name", "kind"]
    names = _voucher_names(sheets)
    if fs is None or names is None:
        return _empty(*cols)
    fs = fs.assign(date=pd.to_datetime(fs["invoice_date"]).dt.strftime("%Y-%m-%d"))
    seen = fs[["customer_id", "customer_number", "customer_name", "date"]].drop_duplicates()
    merged = seen.merge(names[["customer_number", "date", "voucher_name"]], on=["customer_number", "date"], how="inner")
    rows = []
    for (cid, num, name), g in merged.groupby(["customer_id", "customer_number", "customer_name"]):
        voucher_names = set(g["voucher_name"])
        if str(name) in voucher_names:
            continue
        ref = sorted(voucher_names)[0]
        same_letters = re.sub(r"\s+", " ", str(name).strip()).lower() == re.sub(r"\s+", " ", ref.strip()).lower()
        kind = "case_or_spacing" if same_letters else "typo"
        rows.append({"customer_id": cid, "customer_number": num, "customer_name": name, "voucher_name": ref, "kind": kind})
    return pd.DataFrame(rows, columns=cols)


def invalid_postal_code(sheets: Sheets) -> pd.DataFrame:
    """Customers whose postal code is not four digits (^[0-9]{4}$). Numeric cells are padded to four digits first, because
    Excel drops the leading zero of a code such as 0150."""
    fs = _sheet(sheets, "Faktury_sprzedazy", ("customer_id", "customer_number", "postal_code"))
    if fs is None:
        return _empty("customer_id", "customer_number", "customer_name", "postal_code")
    c = fs[["customer_id", "customer_number", "customer_name", "postal_code"]].drop_duplicates()

    def normal(v) -> str:
        # an Excel numeric cell has lost its leading zero (0150 -> 150): pad numbers back to four digits
        return str(int(v)).zfill(4) if isinstance(v, (int, float)) and not pd.isna(v) and float(v).is_integer() else str(v)

    ok = c["postal_code"].map(normal).str.fullmatch(r"[0-9]{4}")
    return c[~ok].reset_index(drop=True)


def duplicate_customer_number(sheets: Sheets) -> pd.DataFrame:
    """Customer numbers shared by more than one customer_id."""
    fs = _sheet(sheets, "Faktury_sprzedazy", ("customer_id", "customer_number"))
    if fs is None:
        return _empty("customer_number", "customer_ids", "n_customers")
    g = fs.groupby("customer_number")["customer_id"].agg(customer_ids=lambda s: sorted(s.unique()), n_customers="nunique").reset_index()
    return g[g["n_customers"] > 1].reset_index(drop=True)


def receivable_on_wrong_customer(sheets: Sheets) -> pd.DataFrame:
    """The receivable line (1500) of a sales voucher carries a customer other than the one the invoice belongs to.
    The invoice is identified by the voucher date and the gross amount of the 1500 line (the sum of the invoice
    lines' gross amounts), not by customer_number: a customer number can itself be wrong or shared (the duplicated
    numbers would make the naive match flag every invoice of those customers). A voucher that matches no invoice
    is skipped, and a gross amount shared by two invoices on the same day accepts either customer."""
    gl = _sheet(sheets, "Postingi_GL", ("voucher_number", "voucher_type", "account_number", "customer_id", "amount", "date"))
    fs = _sheet(sheets, "Faktury_sprzedazy", ("order_id", "customer_id", "invoice_date", "amount_currency"))
    cols = ["voucher_number", "date", "line_customer_id", "expected_customer_ids", "amount"]
    if gl is None or fs is None:
        return _empty(*cols)
    inv = fs.groupby("order_id").agg(customer_id=("customer_id", "first"), invoice_date=("invoice_date", "first"),
                                     gross=("amount_currency", "sum")).reset_index()
    inv["day"] = pd.to_datetime(inv["invoice_date"]).dt.strftime("%Y-%m-%d")
    inv["gross"] = inv["gross"].round(2)
    allowed = inv.groupby(["day", "gross"])["customer_id"].agg(lambda s: sorted(set(s.dropna().astype(int)))).rename("expected").reset_index()
    lines = gl[(gl["voucher_type"] == "OUTGOING_INVOICE") & (gl["account_number"] == 1500)].copy()
    lines["day"] = pd.to_datetime(lines["date"]).dt.strftime("%Y-%m-%d")
    lines["gross"] = lines["amount"].round(2)
    m = lines.merge(allowed, on=["day", "gross"], how="inner")
    bad = m[[(-1 if pd.isna(c) else int(c)) not in exp for c, exp in zip(m["customer_id"], m["expected"])]]
    return pd.DataFrame({
        "voucher_number": bad["voucher_number"], "date": bad["day"], "line_customer_id": bad["customer_id"],
        "expected_customer_ids": bad["expected"], "amount": bad["amount"],
    }).reset_index(drop=True)


@dataclass(frozen=True)
class Rule:
    key: str                         # translation key suffix and registry id
    func: Callable[[Sheets], pd.DataFrame]
    unit: str                        # what one hit is: voucher / line / group / invoice / customer / number
    count_col: str | None = None     # column to count distinct hits on (None = rows)
    expected: int | None = None      # reference-run hits, for the "expected" column
    defect_types: tuple[str, ...] = ()


RULES: tuple[Rule, ...] = (
    Rule("unbalanced", unbalanced_vouchers, "voucher", "voucher_number", 34, ("unbalanced_ore_rounding", "unbalanced_voucher", "sign_flipped")),
    Rule("weekend", weekend_postings, "voucher", "voucher_number", 15, ("weekend_posting",)),
    Rule("missing_vat", missing_vat_code, "line", None, 20, ("missing_vat_code",)),
    Rule("miscoded", miscoded_account, "line", None, 30, ("miscoded_account",)),
    Rule("dup_purchase", duplicate_supplier_invoices, "group", None, 12,
         ("duplicate_supplier_invoice_open", "duplicate_supplier_invoice_paid_twice", "duplicate_supplier_invoice_storno")),
    Rule("purchase_due", purchase_due_before_invoice, "invoice", "invoice_number", 10, ("due_date_before_invoice_date",)),
    Rule("net_vat", net_plus_vat_not_gross, "invoice", "invoice_number", 8, ("net_plus_vat_not_gross",)),
    Rule("sales_due", sales_due_before_invoice, "invoice", "order_id", 25, ("due_before_invoice_date",)),
    Rule("no_terms", missing_payment_terms, "invoice", "order_id", 15, ("missing_payment_terms",)),
    Rule("dup_sales", duplicate_sales_invoices, "invoice", "order_id", 12, ("duplicate_sales_invoice",)),
    Rule("name_differs", customer_name_differs, "customer", "customer_id", 7, ("name_typo", "name_case_or_spacing")),
    Rule("postal", invalid_postal_code, "customer", "customer_id", 3, ("invalid_postal_code",)),
    Rule("dup_number", duplicate_customer_number, "number", "customer_number", 2, ("duplicate_customer_number",)),
    Rule("wrong_customer", receivable_on_wrong_customer, "line", None, 10, ("receivable_on_wrong_customer",)),
)


def run_all(sheets: Sheets) -> dict[str, pd.DataFrame]:
    """Every detector on the sheets: {rule key: hits}."""
    return {r.key: r.func(sheets) for r in RULES}


def hit_count(rule: Rule, hits: pd.DataFrame) -> int:
    return int(hits[rule.count_col].nunique()) if rule.count_col and not hits.empty else int(len(hits))
