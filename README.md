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
| [HTTP Error Burst Triage](./labs/http-error-burst/) | Find clients producing repeated HTTP 404 or 403 responses in a bounded window | Python, 4 passing unit tests |
| [Account Lockout Pattern Review](./labs/account-lockout-review/) | Identify accounts with recurrent lockout events and count source diversity | Python, 4 passing unit tests |
| [Privileged Group Change Review](./labs/privileged-group-review/) | Surface additions to high-impact groups for analyst verification | Python, 4 passing unit tests |
| [Endpoint Heartbeat Gap](./labs/endpoint-heartbeat-gap/) | Find synthetic monitored hosts whose most recent heartbeat is stale relative to a fixed timestamp | Python, 4 passing unit tests |
| [Offline IOC Exact Match](./labs/ioc-exact-match/) | Compare synthetic event values against a local set of illustrative indicators | Python, 4 passing unit tests |
| [Security Log Severity Summary](./labs/log-severity-summary/) | Summarize alert severity by source and track unrecognized categories | Python, 4 passing unit tests |
| [Incident Queue SLA Review](./labs/incident-sla-review/) | Flag open incidents past a synthetic priority-based response deadline | Python, 4 passing unit tests |
| [Authentication Failure-to-Success Correlation](./labs/auth-failure-success/test_auth_sequence.py) | Correlate repeated failed logins followed by successful authentication | Python, 6 passing unit tests |
| [Certificate Expiry Review](./labs/certificate-expiry/test_expiry.py) | Prioritize expiry risk in a synthetic service inventory | Python, 5 passing unit tests |
| [Alert Deduplication](./labs/alert-deduplication/test_deduplication.py) | Group repeat alerts with an anchored window while retaining evidence IDs | Python, 5 passing unit tests |
| [Patch SLA review](./labs/patch-overdue/test_patch_overdue.py) | Identify overdue security patches from an offline inventory | Python, 4 passing unit tests |
| [Log ingestion latency review](./labs/ingestion-latency/test_ingestion_latency.py) | Detect delayed or clock-skewed events from synthetic timestamps | Python, 4 passing unit tests |
| [Incident handoff validation](./labs/incident-handoff/test_handoff.py) | Check that synthetic shift handoffs include actionable evidence and owners | Python, 4 passing unit tests |
| [Service inventory policy review](./labs/service-policy-review/test_service_policy.py) | Compare declared host services against an approved protocol/port baseline | Python, 4 passing unit tests |
| [Backup recovery readiness review](./labs/backup-recovery-readiness/test_backup_readiness.py) | Check synthetic backup inventory against age and restore-test requirements | Python, 4 passing unit tests |
| [Asset ownership coverage](./labs/asset-ownership/test_ownership.py) | Find missing, unknown or inactive owners in synthetic asset records | Python, 4 passing unit tests |
| [Alert triage quality metrics](./labs/alert-quality-metrics/test_alert_quality.py) | Calculate detection precision and review backlog by rule on labeled synthetic cases | Python, 4 passing unit tests |
| [Evidence chain consistency](./labs/evidence-chain-review/test_evidence_chain.py) | Validate synthetic evidence transfer records for continuity and integrity metadata | Python, 4 passing unit tests |
| [MFA policy coverage](./labs/mfa-coverage/test_mfa_coverage.py) | Review active accounts for missing required MFA enrollment | Python, 5 passing unit tests |
| [Security event field validation](./labs/log-field-validation/test_log_fields.py) | Identify malformed security event records before ingestion | Python, 4 passing unit tests |
| [Dormant account review](./labs/stale-account-review/test_stale_accounts.py) | Flag active synthetic identities with stale or missing sign-in history | Python, 4 passing unit tests |

## Run all labs

From the repository root, run `python run_all_tests.py` using Python 3.9+ to execute each lab suite independently. Use the [SOC triage worksheet](./docs/analyst-triage-template.md) to record findings.

## Suggested SOC L1 practice path

Start with a synthetic case, reproduce the relevant test, and record your own observations before escalating.

| Phase | Labs to practice | Evidence to record |
| --- | --- | --- |
| 1. Monitoring | Log severity, DNS, firewall, ingestion latency | Source, time range, event volume, collection limitations |
| 2. Authentication triage | Lockouts, failure-to-success, privileged group changes | Account, observed sequence, scope and benign explanations |
| 3. Investigation | Phishing headers, IOC matching, file integrity | Indicator provenance, original evidence reference, confidence |
| 4. Incident operations | Alert deduplication, SLA review, handoff, evidence chain | Case owner, impact, next action, evidence integrity checks |
| 5. Security posture | Patch SLA, certificates, service inventory, backups, asset ownership | Inventory freshness, owner, remediation priority |
| 6. Detection improvement | Alert quality metrics | Reviewed sample size, pending cases, precision and limitations |

### Reproduce an individual lab

```bash
git clone https://github.com/Onkarnagargoje/Cybersecurity-Labs.git
cd Cybersecurity-Labs/labs/auth-failure-success
python -m unittest discover -v
```

For each exercise, change one synthetic input, predict the result, run the tests, and write down whether the result matched your prediction. These exercises support learning; they are not evidence of real-world incident response experience or a production security assessment.

## Approach

Each lab includes a learning objective, a reproducible exercise, documented detection logic, test cases where applicable, triage steps and limitations. No real targets are scanned and no production systems are modified.
