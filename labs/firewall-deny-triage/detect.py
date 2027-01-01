"""Find bursts of denied connections to distinct destination ports in synthetic logs."""
import argparse
import csv
import json
from datetime import datetime, timedelta
from collections import defaultdict, deque

def detect(rows, threshold=4, seconds=60):
    if threshold < 2 or seconds <= 0:
        raise ValueError("Threshold >= 2 and positive window required")
    events = []
    for row in rows:
        if row["action"].upper() != "DENY":
            continue
        timestamp = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
        if timestamp.tzinfo is None:
            raise ValueError("Use timezone-aware timestamps")
        port = int(row["dst_port"])
        if not 1 <= port <= 65535:
            raise ValueError("Invalid TCP/UDP port")
        events.append((timestamp, row["src_ip"], row["dst_ip"], row["protocol"].upper(), port))
    recent, active, alerts = defaultdict(deque), set(), []
    for ts, src, dst, proto, port in sorted(events):
        key = (src,dst,proto)
        q = recent[key]
        while q and ts-q[0][0] > timedelta(seconds=seconds):
            q.popleft()
        ports = {p for _,p in q}
        if len(ports) < threshold:
            active.discard(key)
        q.append((ts,port))
        ports.add(port)
        if len(ports) >= threshold and key not in active:
            alerts.append({"source":src,"destination":dst,"protocol":proto,
                          "ports":sorted(ports),"timestamp":ts.isoformat(),
                          "severity":"low","reason":"Distinct denied destination ports; investigate"})
            active.add(key)
    return alerts

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file")
    p.add_argument("--threshold", type=int, default=4)
    p.add_argument("--seconds", type=float, default=60)
    a = p.parse_args()
    with open(a.csv_file, encoding="utf-8", newline="") as f:
        print(json.dumps(detect(csv.DictReader(f),a.threshold,a.seconds),indent=2))
