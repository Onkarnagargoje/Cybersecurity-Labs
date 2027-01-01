# Firewall denied-connection triage

AI-assisted, offline defensive lab using synthetic firewall logs with reserved example addresses. No traffic generation or network access.

```sh
python detect.py events.csv
python -m unittest -v
```

Default detection: four distinct denied destination ports within one minute for a single source, destination and protocol. The supplied sample raises one low-severity alert.

## Analyst workflow
Check firewall policy and direction, confirm source/destination identity and time alignment, and review adjacent allow/deny events. Determine if approved monitoring or a configuration issue explains the pattern. Document confidence and escalate per policy.

## Limitations
Denials alone do not demonstrate an intrusion. Legitimate service discovery or configuration problems may produce similar patterns. This detector does not analyze payloads, correlate distributed sources or take response actions. Validate thresholds before operational use.
