"""Offline DNS log triage: detect clusters of failed distinct queries."""
import argparse
import csv
import json
from collections import defaultdict, deque
from datetime import datetime, timedelta

def detect(rows, threshold=4, minutes=5):
    if threshold < 2 or minutes <= 0:
        raise ValueError("Require threshold >=2 and positive window")
    events = []
    for row in rows:
        if row["rcode"].upper() != "NXDOMAIN":
            continue
        ts = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
        if ts.tzinfo is None:
            raise ValueError("Timezone required")
        events.append((ts, row["client_ip"], row["query"].lower().rstrip(".")))
    history = defaultdict(deque)
    active = set()
    alerts = []
    for ts, client, query in sorted(events):
        window = history[client]
        while window and ts - window[0][0] > timedelta(minutes=minutes):
            window.popleft()
        distinct = {name for _, name in window}
        if len(distinct) < threshold:
            active.discard(client)
        window.append((ts, query))
        distinct.add(query)
        if len(distinct) >= threshold and client not in active:
            alerts.append({"client_ip": client, "timestamp": ts.isoformat(),
                           "distinct_failed_domains": sorted(distinct),
                           "severity": "low", "reason": "NXDOMAIN burst; investigate"})
            active.add(client)
    return alerts

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    parser.add_argument("--threshold", type=int, default=4)
    parser.add_argument("--minutes", type=float, default=5)
    args = parser.parse_args()
    with open(args.csv_file, encoding="utf-8", newline="") as f:
        print(json.dumps(detect(csv.DictReader(f), args.threshold, args.minutes), indent=2))
