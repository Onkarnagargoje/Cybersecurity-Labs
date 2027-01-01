# Privileged Group Change Review

AI-assisted defensive SOC exercise. Surface additions to high-impact groups for analyst verification. The sample is entirely synthetic; the script performs no network operations and makes no changes to source data.

## Run

```sh
python analyze.py sample.csv
python -m unittest -v
```

Expected: Two additions require approval verification, including one with no ticket value.

## Analyst checklist

1. Confirm data provenance, time range and field mapping.
2. Review flagged records, correlate with approved sources and identify potential false positives.
3. Record evidence, uncertainty and follow-up steps; escalate only under organizational policy.

## Limitations

The group list is illustrative, not a directory inventory. A ticket ID does not prove authorization. This tool does not query or modify identity systems.

Use authorized data only and validate the exercise locally before claiming hands-on experience.
