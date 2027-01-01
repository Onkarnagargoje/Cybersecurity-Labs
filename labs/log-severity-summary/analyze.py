"""Summarize alert severity by source and track unrecognized categories. Offline practice only."""
from collections import Counter, defaultdict
LEVELS = {"critical","high","medium","low","info"}

def scan(rows):
    counts = Counter()
    sources = defaultdict(Counter)
    unknown = 0
    for row in rows:
        level = row["severity"].strip().casefold()
        if level not in LEVELS:
            level = "unknown"
            unknown += 1
        source = row["source"].strip() or "unknown"
        counts[level] += 1
        sources[source][level] += 1
    return {"counts":dict(sorted(counts.items())),"unknown_events":unknown,
            "by_source":{k:dict(sorted(v.items())) for k,v in sorted(sources.items())}}

if __name__ == "__main__":
    import argparse, csv, json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    with open(args.csv_file, encoding="utf-8", newline="") as f:
        print(json.dumps(scan(csv.DictReader(f)), indent=2))
