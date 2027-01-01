"""Identify accounts with recurrent lockout events and count source diversity. Offline practice only."""
from collections import defaultdict

def scan(rows, threshold=3):
    if threshold < 1:
        raise ValueError("threshold must be positive")
    counts, sources = defaultdict(int), defaultdict(set)
    for row in rows:
        if row["event"].upper() == "LOCKOUT":
            user = row["account"].strip().lower()
            if not user:
                continue
            counts[user] += 1
            sources[user].add(row["source"])
    return [{"account":u,"lockouts":counts[u],"sources":sorted(sources[u])}
            for u in sorted(counts) if counts[u] >= threshold]

if __name__ == "__main__":
    import argparse, csv, json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    with open(args.csv_file, encoding="utf-8", newline="") as f:
        print(json.dumps(scan(csv.DictReader(f)), indent=2))
