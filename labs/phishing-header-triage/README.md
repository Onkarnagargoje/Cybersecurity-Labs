# Phishing header triage

AI-assisted defensive exercise. Analyze synthetic email headers without sending mail, opening links or executing attachments.

```sh
python triage.py sample.eml
python -m unittest -v
```

The supplied sample has a Reply-To domain differing from From; the tool flags it for review.

## Analyst workflow
Confirm the message source and examine authentication evidence only at a trusted mail gateway. Compare the sender with known business context, inspect attachment metadata without opening it, and document indicators and uncertainty. Escalate according to policy.

## Limitations
This is a simple static heuristic. Legitimate email services often use different return paths; a matching sender does not imply safety. The tool does not verify DKIM signatures, SPF, DMARC or sender reputation. Use only authorized emails.
