"""Checks that catch a green pipeline producing a red decision."""
from collections import Counter
from datetime import date

def duplicate_keys(rows, key):
    counts = Counter(r[key] for r in rows)
    return sorted(k for k, c in counts.items() if c > 1)

def missing_required(rows, fields):
    return [r for r in rows if any(r.get(f) in (None, "") for f in fields)]

def is_fresh(latest_data_date, today, max_age_days=1):
    return (today - latest_data_date).days <= max_age_days

def totals_reconcile(source_total, target_total, tolerance=0.01):
    return abs(source_total - target_total) <= tolerance

def dataset_is_trusted(rows, key, required, latest_date, today,
                       source_total, target_total, owner, definition):
    """All checks must pass. One silent failure = do not trust the answer."""
    return {
        "no_duplicates": not duplicate_keys(rows, key),
        "no_missing_required": not missing_required(rows, required),
        "fresh": is_fresh(latest_date, today),
        "reconciled": totals_reconcile(source_total, target_total),
        "owner_named": bool(owner),
        "definition_named": bool(definition),
    }

if __name__ == "__main__":
    rows = [{"order_id": 1, "amount": 100}, {"order_id": 2, "amount": 50}]
    print(dataset_is_trusted(rows, "order_id", ["order_id", "amount"],
          date.today(), date.today(), 150, 150,
          owner="data-team", definition="revenue = paid orders only"))
