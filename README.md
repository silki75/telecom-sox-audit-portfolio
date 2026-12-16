# SOX audit support portfolio — Aster Relay Wireless

A hands-on, fictional telecommunications internal audit support project. Aster Relay Wireless is a simulated mobile network operator with a subscriber billing platform and financial ERP. Neither the company nor the data represents Verizon or any other real operator.

**Audit cycle:** Q3 2026 (July–September); status as of October 20, 2026. All figures, records, policies, IDs, and roles are synthetic.

## What this project demonstrates

- Mapping financial reporting risks to IT general controls (ITGCs) and a revenue process control.
- Coordinating evidence requests, identifying control owners, and checking evidence quality.
- Reconciling populations, cross-referencing sample evidence, and documenting preliminary results.
- Tracking an observed deviation, managing an outstanding evidence request, and proposing remediation.
- Reperforming structured evidence checks using Python and presenting actionable Excel metrics.

![Audit dashboard preview](docs/dashboard.png)

## Review the case

| Control | Coverage | Preliminary sample results |
| --- | --- | --- |
| ITGC-01 | Quarterly access review | 4 pass |
| ITGC-02 | Terminated user access | 2 pass, 1 exception |
| ITGC-03 | Production change approval | 1 pass, 1 pending |
| REV-01 | Monthly billing-to-GL reconciliation | 3 pass |
| **Total** | **12 sample items** | **10 pass, 1 exception, 1 pending** |

Eight of nine demo requests have evidence prepared for submission. The late termination (T002) took 50 hours against a fictional 24-hour standard. CH002 is pending contemporaneous approval/UAT evidence. An August billing variance of $20,000 is a documented timing item, not an unexplained difference. These are preliminary observations; neither the pass count nor the tracker is an effectiveness opinion.

## Repository map

- [Excel workbook](workbook/sox_audit_workbook.xlsx): Dashboard, risk/control matrix, PBC tracker, test workpapers, findings, and billing reconciliation.
- [Walkthrough](docs/walkthrough.md): control objectives, questions, populations, procedures, and limitations.
- [Evidence](evidence/): source exports, reviewer records, timestamps, approvals, and adjustment documentation.
- [Remediation case](docs/remediation.md): condition, risk, root-cause investigation, action, and closure criteria.
- [Evidence checker](tools/check_evidence.py): reproducible checks with no external dependencies.

## Reproduce the demo

1. Open the workbook in Excel; start on **Dashboard**.
2. Trace ITGC-02 sample T002 from **Tests** to PBC-03 and PBC-04, then to finding F-01.
3. Trace REV-01 August from **Billing** to the synthetic billing reconciliation and adjustment support.
4. Run the independent evidence checker from the repository root:

   ```bash
   python3 tools/check_evidence.py
   ```

   Expected baseline: 10 Pass, 1 Exception, 1 Pending. The checker verifies this synthetic baseline and exits nonzero if the baseline changes. It performs limited structured checks only; it does not authenticate reports, underlying ledger detail, actual approvals, control design, or audit conclusions.

5. In a workbook copy, change a PBC status or test result to demonstrate that the dashboard recalculates. The source evidence and workbook are separate snapshots; rerun the checker and manually update the workbook if editing evidence files. Extend the formula ranges if adding rows.

## Independence and privacy

This is a self-directed simulation, legal advice, an audit opinion, or company-specific SOX guidance. Sample sizes and control standards are fictional. In practice, management owns remediation and Internal Audit independently determines testing scope, severity, conclusions and closure. Do not upload confidential reports, real employee identifiers, production configuration, customer data, or proprietary screenshots.