# Endpoint Heartbeat Gap

AI-assisted defensive SOC exercise. Find synthetic monitored hosts whose most recent heartbeat is stale relative to a fixed timestamp. The sample is entirely synthetic; the script performs no network operations and makes no changes to source data.

## Run

```sh
python analyze.py sample.csv
python -m unittest -v
```

Expected: Workstation-a has not reported for 30 minutes at the fixed reference time.

## Analyst checklist

1. Confirm data provenance, time range and field mapping.
2. Review flagged records, correlate with approved sources and identify potential false positives.
3. Record evidence, uncertainty and follow-up steps; escalate only under organizational policy.

## Limitations

Only hosts observed in this CSV are considered; missing inventory records cannot be evaluated. Planned downtime and connectivity issues may explain stale telemetry.

Use authorized data only and validate the exercise locally before claiming hands-on experience.
