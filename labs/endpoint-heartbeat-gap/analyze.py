"""Find synthetic monitored hosts whose most recent heartbeat is stale relative to a fixed timestamp. Offline practice only."""
from datetime import datetime, timedelta

def parse(value):
    t = datetime.fromisoformat(value.replace("Z","+00:00"))
    if t.tzinfo is None:
        raise ValueError("timezone required")
    return t

def scan(rows, as_of="2027-01-01T12:00:00Z", minutes=15):
    if minutes <= 0:
        raise ValueError("minutes must be positive")
    now = parse(as_of)
    latest = {}
    for row in rows:
        ts = parse(row["time"])
        if ts > now:
            continue
        host = row["host"]
        if host not in latest or ts > latest[host]:
            latest[host] = ts
    return [{"host":host,"last_seen":t.isoformat(),"minutes_missing":int((now-t).total_seconds()/60)}
            for host,t in sorted(latest.items()) if now-t > timedelta(minutes=minutes)]

if __name__ == "__main__":
    import argparse, csv, json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    with open(args.csv_file, encoding="utf-8", newline="") as f:
        print(json.dumps(scan(csv.DictReader(f)), indent=2))
