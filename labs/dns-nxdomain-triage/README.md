# SOC Lab — DNS NXDOMAIN Burst Triage

AI-assisted defensive practice lab. The CSV is synthetic, with reserved example IPs and domains. No external requests or active scanning.

## Run (Python 3.9+)

```sh
python detect_dns.py dns_events.csv
python -m unittest -v
```

Expected: one low-severity alert for 198.51.100.25 at 10:04 UTC. Four distinct failed domain queries within five minutes trigger the default heuristic.

## Investigation
- Confirm the resolver and client attribution.
- Review successful DNS queries and relevant endpoint process telemetry.
- Consider misconfigured software, DNS outages or repeated typos before escalating.
- Record evidence and uncertainty. A burst of NXDOMAIN responses alone cannot establish malware.

## Limitations
This is offline CSV analysis, not a production SIEM rule. It does not inspect traffic, identify domain generation algorithms, or establish compromise. Thresholds need validation against local baseline traffic. No third-party dependencies.

## Hands-on task
Add a synthetic client that repeats the same misspelled domain six times; verify it does not trigger the distinct-domain rule. Then change the default minimum from four to five and compare output.
