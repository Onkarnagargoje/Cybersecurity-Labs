"""Surface additions to high-impact groups for analyst verification. Offline practice only."""
PRIVILEGED = {"domain admins","local administrators","security admins","global administrators"}

def scan(rows):
    alerts = []
    for row in rows:
        group = row["group"].strip().casefold()
        if row["action"].upper() == "ADD" and group in PRIVILEGED:
            alerts.append({"time":row["time"],"actor":row["actor"],"member":row["member"],
                           "group":row["group"],"ticket":row["ticket"],
                           "reason":"verify privileged membership addition against change approval"})
    return alerts

if __name__ == "__main__":
    import argparse, csv, json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    with open(args.csv_file, encoding="utf-8", newline="") as f:
        print(json.dumps(scan(csv.DictReader(f)), indent=2))
