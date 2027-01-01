# Security Log Severity Summary

AI-assisted defensive SOC exercise. Summarize alert severity by source and track unrecognized categories. The sample is entirely synthetic; the script performs no network operations and makes no changes to source data.

## Run

```sh
python analyze.py sample.csv
python -m unittest -v
```

Expected: Six events summarized, including one critical and one unmapped severity.

## Analyst checklist

1. Confirm data provenance, time range and field mapping.
2. Review flagged records, correlate with approved sources and identify potential false positives.
3. Record evidence, uncertainty and follow-up steps; escalate only under organizational policy.

## Limitations

Vendor severity scales differ. This lab does not deduplicate events or prioritize incidents from the severity field alone.

Use authorized data only and validate the exercise locally before claiming hands-on experience.
