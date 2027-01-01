"""Find clients producing repeated HTTP 404 or 403 responses in a bounded window. Offline practice only."""
from collections import defaultdict, deque
from datetime import datetime, timedelta

def scan(rows, threshold=4, seconds=60):
    if threshold < 2 or seconds <= 0:
        raise ValueError("invalid threshold or time window")
    events = []
    for row in rows:
        if int(row["status"]) in (403, 404):
            ts = datetime.fromisoformat(row["time"].replace("Z","+00:00"))
            if ts.tzinfo is None:
                raise ValueError("timezone required")
            events.append((ts, row["client"], row["path"]))
    windows, active, alerts = defaultdict(deque), set(), []
    for ts, client, path in sorted(events):
        q = windows[client]
        while q and ts - q[0][0] > timedelta(seconds=seconds):
            q.popleft()
        if len(q) < threshold:
            active.discard(client)
        q.append((ts,path))
        if len(q) >= threshold and client not in active:
            alerts.append({"client":client,"count":len(q),"time":ts.isoformat(),"reason":"repeated 403/404 responses"})
            active.add(client)
    return alerts

if __name__ == "__main__":
    import argparse, csv, json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    with open(args.csv_file, encoding="utf-8", newline="") as f:
        print(json.dumps(scan(csv.DictReader(f)), indent=2))
