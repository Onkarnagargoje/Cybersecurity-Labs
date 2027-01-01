"""Offline triage of an authorized .eml; no links or attachments are opened."""
import argparse
import json
from email import policy
from email.parser import BytesParser
from email.utils import parseaddr

def domain(value):
    address = parseaddr(str(value or ""))[1]
    return address.rsplit("@", 1)[1].lower() if "@" in address else ""

def triage(raw):
    message = BytesParser(policy=policy.default).parsebytes(raw)
    sender = domain(message.get("From"))
    reply = domain(message.get("Reply-To"))
    return_path = domain(message.get("Return-Path"))
    indicators = []
    if not sender:
        indicators.append("Missing or invalid From address")
    if reply and sender and reply != sender:
        indicators.append("Reply-To domain differs from From")
    if return_path and sender and return_path != sender:
        indicators.append("Return-Path domain differs from From")
    attachments = sum(1 for part in message.iter_attachments())
    return {
        "from_domain": sender, "reply_to_domain": reply,
        "return_path_domain": return_path, "attachments_present": attachments,
        "indicators": indicators,
        "disposition": "review" if indicators or attachments else "no basic indicator",
        "caution": "Header mismatches are not proof of phishing; verify trusted mail gateway evidence."
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("eml")
    args = parser.parse_args()
    with open(args.eml, "rb") as f:
        print(json.dumps(triage(f.read()), indent=2))
