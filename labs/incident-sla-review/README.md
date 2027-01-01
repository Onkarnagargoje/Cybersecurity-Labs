# Incident Queue SLA Review

AI-assisted defensive SOC exercise. Flag open incidents past a synthetic priority-based response deadline. The sample is entirely synthetic; the script performs no network operations and makes no changes to source data.

## Run

```sh
python analyze.py sample.csv
python -m unittest -v
```

Expected: Two overdue incidents, sorted by minutes overdue.

## Analyst checklist

1. Confirm data provenance, time range and field mapping.
2. Review flagged records, correlate with approved sources and identify potential false positives.
3. Record evidence, uncertainty and follow-up steps; escalate only under organizational policy.

## Limitations

SLA windows are illustrative practice values, not agreed contracts. The tool ignores closed incidents and unknown priority values; it does not account for business calendars or approved pauses.

Use authorized data only and validate the exercise locally before claiming hands-on experience.
