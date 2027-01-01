"""Flag open incidents past a synthetic priority-based response deadline. Offline practice only."""
from datetime import datetime, timedelta
TARGETS = {"critical":15,"high":60,"medium":240,"low":1440}

def parse(value):
    ts=datetime.fromisoformat(value.replace("Z","+00:00"))
    if ts.tzinfo is None:
        raise ValueError("timezone required")
    return ts

def scan(rows, as_of="2027-01-01T12:00:00Z"):
    now = parse(as_of)
    overdue = []
    for row in rows:
        if row["status"].lower() in {"resolved","closed"}:
            continue
        priority = row["priority"].lower()
        if priority not in TARGETS:
            continue
        created = parse(row["created"])
        deadline = created + timedelta(minutes=TARGETS[priority])
        if now > deadline:
            overdue.append({"incident":row["incident"],"priority":priority,
                            "deadline":deadline.isoformat(),"minutes_overdue":int((now-deadline).total_seconds()/60)})
    return sorted(overdue,key=lambda x:(-x["minutes_overdue"],x["incident"]))

if __name__ == "__main__":
    import argparse, csv, json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    with open(args.csv_file, encoding="utf-8", newline="") as f:
        print(json.dumps(scan(csv.DictReader(f)), indent=2))
