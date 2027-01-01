# HTTP Error Burst Triage

AI-assisted defensive SOC exercise. Find clients producing repeated HTTP 404 or 403 responses in a bounded window. The sample is entirely synthetic; the script performs no network operations and makes no changes to source data.

## Run

```sh
python analyze.py sample.csv
python -m unittest -v
```

Expected: One alert for 198.51.100.7.

## Analyst checklist

1. Confirm data provenance, time range and field mapping.
2. Review flagged records, correlate with approved sources and identify potential false positives.
3. Record evidence, uncertainty and follow-up steps; escalate only under organizational policy.

## Limitations

404 and 403 errors can represent broken bookmarks, routine testing or access-control behavior. Correlate with application and proxy logs; do not infer compromise from status codes alone.

Use authorized data only and validate the exercise locally before claiming hands-on experience.
