#!/usr/bin/env python3
"""Reperform demo evidence checks. Standard library only; not an audit opinion."""
from pathlib import Path
from datetime import datetime, date
import csv
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
def load(name, key):
    with (ROOT / "evidence" / name).open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert all(r[key] for r in rows), f"Missing {key} in {name}"
    assert len({r[key] for r in rows}) == len(rows), f"Duplicate {key} in {name}"
    return {r[key]: r for r in rows}

def stamp(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))

def run():
    results = []
    users = load("user_access_export.csv", "account_id")
    reviews = load("access_review.csv", "account_id")
    assert set(users) == set(reviews), "Access export/review populations do not reconcile"
    for uid, u in users.items():
        r = reviews[uid]
        ok = (u["status"] == "Active" and u["export_date"] == "2026-09-30"
              and date(2026, 9, 30) <= date.fromisoformat(r["review_date"]) <= date(2026, 10, 15)
              and r["decision"] == "Retain" and bool(r["rationale"].strip())
              and r["reviewer_role"] == ("IT Director" if u["role"] == "ERP Administrator" else "Finance Manager"))
        results.append(("ITGC-01", uid, "Pass" if ok else "Exception", r["review_date"]))
    events = load("termination_register.csv", "event_id")
    logs = load("disable_log.csv", "account_id")
    assert {e["account_id"] for e in events.values()} == set(logs), "Termination/log populations do not reconcile"
    for eid, e in events.items():
        hours = (stamp(logs[e["account_id"]]["disabled_utc"]) - stamp(e["termination_utc"])).total_seconds() / 3600
        results.append(("ITGC-02", eid, "Pass" if 0 <= hours <= 24 else "Exception", f"{hours:g} hours"))
    changes = load("change_register.csv", "change_id")
    approvals = load("change_approval_CH001.csv", "change_id")
    assert set(approvals) <= set(changes), "Approval without matching change"
    for cid, c in changes.items():
        a = approvals.get(cid)
        if not a:
            results.append(("ITGC-03", cid, "Pending", "Approval/UAT not provided"))
            continue
        ok = stamp(a["approved_utc"]) < stamp(c["deployed_utc"]) and a["uat_result"] == "Pass" and stamp(a["uat_completed_utc"]) < stamp(c["deployed_utc"]) and a["approver_role"] == "Change Manager" and a["approver_role"] != c["implementer_role"]
        results.append(("ITGC-03", cid, "Pass" if ok else "Exception", "Approval/UAT inspected"))
    billing = load("billing_reconciliation.csv", "month")
    assert set(billing) == {"2026-07", "2026-08", "2026-09"}, "Missing billing month"
    for month, r in billing.items():
        diff = int(r["billing_export_usd"]) - int(r["gl_posted_usd"]) - int(r["approved_timing_adjustment_usd"])
        review = date.fromisoformat(r["review_date"])
        y, m = map(int, month.split("-"))
        end = date(y + (m == 12), m % 12 + 1, 10)
        start = end.replace(day=1)
        adjustment_ok = (int(r["approved_timing_adjustment_usd"]) == 0 or
                         (r["adjustment_reference"] == "ADJ-0826" and (ROOT / "evidence/billing_adjustment_ADJ-0826.md").is_file()))
        ok = diff == 0 and start <= review <= end and r["reviewer_role"] == "Controller" and r["preparer_role"] != r["reviewer_role"] and adjustment_ok
        results.append(("REV-01", month, "Pass" if ok else "Exception", f"Unexplained difference: ${diff:,}"))
    return results

if __name__ == "__main__":
    rows = run()
    for row in rows:
        print(" | ".join(row))
    counts = Counter(row[2] for row in rows)
    print(f"Pass: {counts['Pass']} | Exception: {counts['Exception']} | Pending: {counts['Pending']}")
    assert counts == {"Pass": 10, "Exception": 1, "Pending": 1}, "Demo baseline changed; investigate."
