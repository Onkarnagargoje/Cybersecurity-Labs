# Account Lockout Pattern Review

AI-assisted defensive SOC exercise. Identify accounts with recurrent lockout events and count source diversity. The sample is entirely synthetic; the script performs no network operations and makes no changes to source data.

## Run

```sh
python analyze.py sample.csv
python -m unittest -v
```

Expected: One result for operator with three lockouts across two synthetic sources.

## Analyst checklist

1. Confirm data provenance, time range and field mapping.
2. Review flagged records, correlate with approved sources and identify potential false positives.
3. Record evidence, uncertainty and follow-up steps; escalate only under organizational policy.

## Limitations

Counts span the supplied CSV rather than a rolling interval. Repeated lockouts can arise from stale credentials or service misconfiguration; investigate before escalation.

Use authorized data only and validate the exercise locally before claiming hands-on experience.
