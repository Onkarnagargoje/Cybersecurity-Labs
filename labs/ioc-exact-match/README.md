# Offline IOC Exact Match

AI-assisted defensive SOC exercise. Compare synthetic event values against a local set of illustrative indicators. The sample is entirely synthetic; the script performs no network operations and makes no changes to source data.

## Run

```sh
python analyze.py sample.csv
python -m unittest -v
```

Expected: Two local exact matches: one simulated domain and one simulated IP.

## Analyst checklist

1. Confirm data provenance, time range and field mapping.
2. Review flagged records, correlate with approved sources and identify potential false positives.
3. Record evidence, uncertainty and follow-up steps; escalate only under organizational policy.

## Limitations

All indicators are invented training values, not real threat intelligence. Exact-match indicators can expire or be shared infrastructure; validation and context are required.

Use authorized data only and validate the exercise locally before claiming hands-on experience.
