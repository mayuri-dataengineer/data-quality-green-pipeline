# Green Pipeline. Red Decision.

A green pipeline only means the job did not crash.
It does not mean the numbers are correct.

I have seen this problem many times. The job is green. The dashboard
looks fine. Then someone asks why revenue is different in two reports.

This small toolkit checks the five silent failures:

1. Duplicate keys
2. Late or stale data
3. Missing required fields
4. Source total does not match target total
5. No owner, or no shared definition for the dataset

```bash
python src/green_pipeline_checks.py
pip install pytest && python -m pytest tests -q
```

Sample data only. No client code, no client data.
