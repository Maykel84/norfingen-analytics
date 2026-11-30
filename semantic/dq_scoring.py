"""Scores the detector hits (semantic.dq_detectors) against the ground-truth sheet of a dirty export.

The ground truth names records by DATABASE keys (orders.id, customers.id, postings.id, vouchers.id, ...). The export
carries only some of them, so a hit is mapped to a ground-truth row in one of three ways:
  record     the export carries the same key (order_id, customer_id);
  keys       the export has no such id, so the keys of the record are compared (the amount of the line, the date,
             the invoice number, the account and department, the customers on the line);
  aggregate  the ground truth has no value to compare (a VAT code that became empty): only the counts are compared.
Detection itself never reads the ground truth; this module is used only to score."""
from dataclasses import dataclass

import pandas as pd

from semantic import dq_detectors as D

# ground-truth types that a rule can find, and why the others cannot be found from the export
NOT_DETECTABLE_REASON = {
    "duplicate_customer_card": "no_orders_card",
    "invalid_organization_number": "suppliers_not_exported",
    "missing_organization_number": "suppliers_not_exported",
    "payment_differs_from_invoice": "bank_not_exported",
    "payment_without_invoice": "bank_not_exported",
    "voucher_without_lines": "no_vouchers_sheet",
    "unrealistic_hours": "hours_not_exported",
    "hours_before_project_start": "hours_not_exported",
    "hours_on_weekend": "hours_not_exported",
    "city_does_not_match_postal_code": "needs_register",
}
SUPPLIER_TABLES = ("suppliers",)  # the export has no supplier master data


def _iso(v) -> str | None:
    try:
        return pd.to_datetime(v).strftime("%Y-%m-%d")
    except Exception:
        return None


def _num(v) -> float | None:
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def _int(v) -> int | None:
    x = _num(v)
    return None if x is None or pd.isna(x) else int(x)


@dataclass(frozen=True)
class Matcher:
    mapping: str                                   # record | keys | aggregate
    hit_keys: callable                             # hit row (namedtuple) -> set of keys
    gt_keys: callable                              # (gt row, context) -> set of keys


def _ctx(sheets: dict) -> dict:
    gl = sheets.get("Postingi_GL")
    by_amount: dict[float, set] = {}
    if gl is not None and {"amount", "voucher_number"} <= set(gl.columns):
        for amount, vouchers in gl.assign(a=gl["amount"].round(2)).groupby("a")["voucher_number"]:
            by_amount[amount] = set(vouchers)
    return {"vouchers_by_amount": by_amount}


def _unbalanced_gt(r, ctx) -> set:
    a = _num(r.dirty_value)
    return ctx["vouchers_by_amount"].get(round(a, 2), set()) if a is not None else set()


MATCHERS: dict[str, Matcher] = {
    "unbalanced": Matcher("keys", lambda h: {h.voucher_number}, _unbalanced_gt),
    "weekend": Matcher("keys", lambda h: {_iso(h.date)}, lambda r, c: {_iso(r.dirty_value)}),
    "missing_vat": Matcher("aggregate", lambda h: set(), lambda r, c: set()),
    "miscoded": Matcher("keys", lambda h: {(int(h.account_number), _int(h.department_id))},
                        lambda r, c: {(_int(r.dirty_value), D.DEPARTMENT_RULE.get(_int(r.original_value)))}),
    "dup_purchase": Matcher("keys", lambda h: set(h.invoice_numbers), lambda r, c: {str(r.dirty_value)}),
    "purchase_due": Matcher("keys", lambda h: {_iso(h.payment_due_date)}, lambda r, c: {_iso(r.dirty_value)}),
    "net_vat": Matcher("keys", lambda h: {round(float(h.net), 2)}, lambda r, c: {round(_num(r.dirty_value), 2)} if _num(r.dirty_value) is not None else set()),
    "sales_due": Matcher("record", lambda h: {int(h.order_id)}, lambda r, c: {_int(r.record_id)}),
    "no_terms": Matcher("record", lambda h: {int(h.order_id)}, lambda r, c: {_int(r.record_id)}),
    "dup_sales": Matcher("record", lambda h: {int(h.order_id)}, lambda r, c: {_int(r.record_id)}),
    "name_differs": Matcher("record", lambda h: {int(h.customer_id)}, lambda r, c: {_int(r.record_id)}),
    "postal": Matcher("record", lambda h: {int(h.customer_id)}, lambda r, c: {_int(r.record_id)}),
    "dup_number": Matcher("record", lambda h: {int(x) for x in h.customer_ids}, lambda r, c: {_int(r.record_id)}),
    "wrong_customer": Matcher("keys", lambda h: {(int(h.line_customer_id), int(e)) for e in h.expected_customer_ids},
                              lambda r, c: {(_int(r.dirty_value), _int(r.original_value))}),
}

# hits are classified into a ground-truth defect type: by their 'kind' where the rule has several, else the single type
_KIND_TYPE = {
    "unbalanced": {"rounding": "unbalanced_ore_rounding", "unbalanced": "unbalanced_voucher", "sign_flipped": "sign_flipped"},
    "dup_purchase": {"open": "duplicate_supplier_invoice_open", "reversed": "duplicate_supplier_invoice_storno",
                     "paid_twice": "duplicate_supplier_invoice_paid_twice"},
    "name_differs": {"typo": "name_typo", "case_or_spacing": "name_case_or_spacing"},
}


def predicted_types(rule: D.Rule, hits: pd.DataFrame) -> pd.Series:
    if hits.empty:
        return pd.Series([], dtype=object)
    if rule.key in _KIND_TYPE:
        return hits["kind"].map(_KIND_TYPE[rule.key]).fillna(rule.defect_types[0])
    return pd.Series(rule.defect_types[0], index=hits.index)


def findable_mask(gt: pd.DataFrame) -> pd.Series:
    """Ground-truth rows a detector can in principle find from the export: the type has a rule, and the record is not
    a supplier master-data record (the export has no supplier master data)."""
    covered = {t for r in D.RULES for t in r.defect_types}
    return gt["defect_type"].isin(covered) & ~gt["table_name"].isin(SUPPLIER_TABLES)


def not_detectable_reason(row) -> str:
    if row["defect_type"] in NOT_DETECTABLE_REASON:
        return NOT_DETECTABLE_REASON[row["defect_type"]]
    return "suppliers_not_exported"  # a supplier record of a type that otherwise has a rule


def score(sheets: dict, gt: pd.DataFrame, results: dict[str, pd.DataFrame]) -> dict:
    """Match every hit to a ground-truth row and score per defect type. Returns
    {'types': table, 'hits': {rule: hits with matched_defect_id / predicted_type}, 'missed': gt rows not found,
     'overall': {...}, 'not_detectable': table}."""
    ctx = _ctx(sheets)
    gt = gt.reset_index(drop=True).copy()
    gt["findable"] = findable_mask(gt)
    gt["found"] = False
    gt["matched_hit"] = None
    scored_hits: dict[str, pd.DataFrame] = {}
    for rule in D.RULES:
        hits = results.get(rule.key, pd.DataFrame()).copy()
        m = MATCHERS[rule.key]
        rows = gt[gt["findable"] & gt["defect_type"].isin(rule.defect_types)]
        hits["predicted_type"] = predicted_types(rule, hits) if not hits.empty else pd.Series(dtype=object)
        hits["matched_defect_id"] = None
        used: set = set()
        if m.mapping == "aggregate":
            for (gi, _), hi in zip(rows.iterrows(), hits.index):
                hits.at[hi, "matched_defect_id"] = gt.at[gi, "defect_id"]
                gt.at[gi, "found"], gt.at[gi, "matched_hit"] = True, hi
        else:
            hit_keys = {hi: m.hit_keys(h) for hi, h in zip(hits.index, hits.itertuples())}
            for gi, r in zip(rows.index, rows.itertuples()):
                want = m.gt_keys(r, ctx)
                for hi, keys in hit_keys.items():
                    if hi not in used and want & keys:
                        used.add(hi)
                        hits.at[hi, "matched_defect_id"] = gt.at[gi, "defect_id"]
                        gt.at[gi, "found"], gt.at[gi, "matched_hit"] = True, hi
                        break
        # a match only counts as found for the hit's own predicted type when the types agree
        id_type = gt.set_index("defect_id")["defect_type"]
        hits["correct"] = [mid is not None and id_type.get(mid) == pt for mid, pt in zip(hits["matched_defect_id"], hits["predicted_type"])]
        scored_hits[rule.key] = hits

    rows = []
    for dtype, g in gt.groupby("defect_type", sort=False):
        rule = next((r for r in D.RULES if dtype in r.defect_types), None)
        hits = scored_hits[rule.key] if rule else pd.DataFrame()
        mine = hits[hits["predicted_type"] == dtype] if rule and not hits.empty else pd.DataFrame()
        found_ids = set(g.loc[g["found"], "defect_id"])
        tp = int(mine["correct"].sum()) if not mine.empty else 0
        n_find = int(g["findable"].sum())
        rows.append({
            "defect_type": dtype, "family": g["family"].iloc[0], "injected": len(g), "findable": n_find,
            "hits": int(len(mine)), "found": tp,
            "precision": (tp / len(mine)) if len(mine) else None, "recall": (tp / n_find) if n_find else None,
            "mapping": MATCHERS[rule.key].mapping if rule else "—",
            "_found_ids": found_ids,
        })
    types = pd.DataFrame(rows)

    total_hits = sum(len(h) for h in scored_hits.values())
    tp_all = int(sum(h["correct"].sum() for h in scored_hits.values() if not h.empty))
    findable_n = int(gt["findable"].sum())
    overall = {"injected": len(gt), "findable": findable_n, "hits": total_hits, "found": tp_all,
               "precision": tp_all / total_hits if total_hits else None, "recall": tp_all / findable_n if findable_n else None}

    nd = gt[~gt["findable"]].copy()
    nd["reason"] = nd.apply(not_detectable_reason, axis=1)
    nd_table = (nd.groupby(["defect_type", "table_name", "reason"], as_index=False)
                .agg(count=("defect_id", "count"), family=("family", "first"),
                     invariant=("invariant", lambda s: ", ".join(sorted({str(x) for x in s.dropna()})) or "—"))
                .sort_values(["reason", "count"], ascending=[True, False]).reset_index(drop=True))
    return {"types": types, "hits": scored_hits, "gt": gt, "overall": overall, "not_detectable": nd_table}


def by_family(gt: pd.DataFrame) -> pd.DataFrame:
    """Per family: injected, findable and found (for the bar chart)."""
    return gt.groupby("family", as_index=False).agg(injected=("defect_id", "count"), findable=("findable", "sum"), found=("found", "sum"))
