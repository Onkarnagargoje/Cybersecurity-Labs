"""Compare synthetic event values against a local set of illustrative indicators. Offline practice only."""
import ipaddress

def normalize(value, kind):
    value = value.strip()
    if kind == "ip":
        return str(ipaddress.ip_address(value))
    if kind == "domain":
        return value.rstrip(".").casefold()
    if kind == "sha256":
        normalized = value.lower()
        if len(normalized)!=64 or any(c not in "0123456789abcdef" for c in normalized):
            raise ValueError("invalid SHA-256 indicator")
        return normalized
    raise ValueError("unsupported indicator type")

def scan(rows):
    # The CSV contains local synthetic indicator and event records.
    known, events = {}, []
    for row in rows:
        kind = row["kind"].lower()
        value = normalize(row["value"],kind)
        if row["record_type"] == "indicator":
            known[(kind,value)] = row["label"]
        elif row["record_type"] == "event":
            events.append((kind,value,row["label"]))
    return [{"kind":k,"value":v,"event":label,"indicator":known[(k,v)]}
            for k,v,label in events if (k,v) in known]

if __name__ == "__main__":
    import argparse, csv, json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    with open(args.csv_file, encoding="utf-8", newline="") as f:
        print(json.dumps(scan(csv.DictReader(f)), indent=2))
