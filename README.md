# Cybersecurity Labs

A defensive cybersecurity learning portfolio focused on SOC L1 workflows, security monitoring, investigation, and detection engineering fundamentals.

All exercises use synthetic or authorized data. Lab materials are AI-assisted and should be reproduced and reviewed before presenting them as practical experience.

## Lab index

| Lab | Focus | Validation |
| --- | --- | --- |
| [DNS NXDOMAIN Burst Triage](./labs/dns-nxdomain-triage/) | Detect repeated failed queries for distinct domains using a sliding time window | Python, synthetic CSV, 6 passing unit tests |
| [Phishing Header Triage](./labs/phishing-header-triage/) | Identify basic sender header mismatches from synthetic email | Python, 5 passing unit tests |
| [File Integrity Monitor](./labs/file-integrity-monitor/) | Compare SHA-256 snapshots for added, removed and changed files | Python, 4 passing unit tests |
| [Firewall Deny Triage](./labs/firewall-deny-triage/) | Detect bursts of denied connections to distinct ports | Python, synthetic CSV, 6 passing unit tests |

## Approach

Each lab includes a learning objective, a reproducible exercise, documented detection logic, test cases where applicable, triage steps and limitations. No real targets are scanned and no production systems are modified.
