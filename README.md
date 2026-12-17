# Telecommunications SOX Audit Support

## Overview

This is a SOX audit support case study for Aster Relay Wireless, a fictional telecommunications company. It covers IT general controls (ITGCs), financial reporting controls, evidence collection, and remediation tracking.

**Audit period:** July–September 2026. **Status date:** October 20, 2026.

## Project Scope

- User access reviews and terminated user access removal
- Production change management
- Subscriber billing reconciliation
- Audit evidence collection and validation
- Findings and remediation tracking

## Audit Results

| Control | Passed | Exceptions | Pending |
| --- | ---: | ---: | ---: |
| ITGC-01: User access review | 4 | 0 | 0 |
| ITGC-02: Terminated user access | 2 | 1 | 0 |
| ITGC-03: Change management | 1 | 0 | 1 |
| REV-01: Billing reconciliation | 3 | 0 | 0 |
| **Total** | **10** | **1** | **1** |

Eight of nine evidence requests are ready for submission. One terminated account was disabled after 50 hours, exceeding the 24-hour requirement. Pre-deployment approval and user acceptance testing (UAT) records for CH002 are outstanding. The August billing difference of $20,000 was explained by a documented timing adjustment.

## Project Files

- [Excel workbook](workbook/sox_audit_workbook.xlsx): audit dashboard, risk and control matrix, evidence request tracker, test results, findings, and billing reconciliation.
- [Audit walkthrough](docs/walkthrough.md): control objectives and testing procedures.
- [Evidence files](evidence/): sample access, change, and billing records.
- [Remediation tracking](docs/remediation.md): identified issue and proposed corrective actions.
- [Python script](tools/check_evidence.py): automated checks of sample evidence.

## Running the Python Script

```bash
python3 tools/check_evidence.py
```

Expected results: 10 pass, 1 exception, 1 pending. No additional packages are required. If the evidence files change, rerun the script and update the workbook separately. Extend the workbook formula ranges when adding records.

## Tools and Skills

SOX, ITGC, Internal Audit, Risk and Compliance, Microsoft Excel, Python

All company information, controls, and audit records are fictional and intended for demonstration purposes only. The sample results are not an audit opinion.
