import sys
from datetime import date, timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from green_pipeline_checks import *

def test_duplicate_detected():
    assert duplicate_keys([{"id":1},{"id":1}], "id") == [1]

def test_stale_data_fails():
    assert not is_fresh(date.today() - timedelta(days=3), date.today())

def test_reconciliation_break_fails():
    assert not totals_reconcile(1000, 990)

def test_all_green_only_when_trusted():
    result = dataset_is_trusted(
        [{"id":1,"amount":10}], "id", ["id","amount"],
        date.today(), date.today(), 10, 10, "data-team", "paid orders")
    assert all(result.values())
