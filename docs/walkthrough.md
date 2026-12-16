# Control walkthrough — Q3 2026

**Fictional organization:** Aster Relay Wireless (fictional) | **Application:** Financial ERP and subscriber billing platform | **Period:** July 1–September 30, 2026. Evidence collection and follow-up occur in October.

## Audit support role
The support analyst coordinates requests, maps evidence to control IDs, checks report scope, documents preliminary observations, and follows up with owners. Internal Audit determines test scope, evaluates deviations, and approves conclusions; management owns control design and remediation.

## ITGC-01 | Quarterly access certification
- **Owner:** Finance Systems Manager. Each quarter, an authorized reviewer evaluates the complete active account listing, records a decision and business rationale per account, and completes the review within 15 calendar days of quarter-end.
- **Walkthrough questions:** Who exports the listing? Which roles are included? How are privileged users reviewed independently? How are removals verified?
- **Evidence:** PBC-01 (source listing), PBC-02 (review records). Reconcile four active records to four unique review records. The dataset assumes a complete synthetic population; real report parameters and system totals must be independently confirmed.
- **Preliminary result:** Four of four records meet the documented sample attributes; no broader effectiveness conclusion is implied.

## ITGC-02 | Terminated-user deprovisioning
- **Owner:** IAM Manager. HR termination events are matched to ERP disable logs. Access must be disabled within 24 elapsed hours of the recorded termination timestamp (UTC).
- **Walkthrough questions:** How is HR notification received? How are late events escalated? What happens when a disable action fails?
- **Evidence:** PBC-03 (HR register), PBC-04 (disable log). Match accounts; check timestamp order and calculate elapsed hours.
- **Preliminary result:** Two of three events meet the deadline; T002 took 50 hours, exceeding the fictional standard by 26 hours. F-01 requires management review and remediation.

## ITGC-03 | Production change approval
- **Owner:** Change Manager. Production ERP and billing-platform changes require recorded approval and passing UAT before deployment. Approver and implementer must be different roles.
- **Walkthrough questions:** How is the complete production population generated? How is emergency change treatment documented? Can approval be modified after deployment?
- **Evidence:** PBC-05 (change register), PBC-06 (CH001 approval/UAT), PBC-07 (CH002 approval/UAT, outstanding).
- **Preliminary result:** CH001 meets available sample attributes; CH002 remains pending evidence. Missing evidence is not automatically a confirmed control failure; follow up and escalate according to the audit plan.

## Limitations
All documents and records are synthetic. This is a training case, not an audit opinion, proof of actual employment activity, or a prescribed SOX sampling methodology. The tiny populations are inspected in full for demonstration; a real auditor approves population completeness, test procedures, sample size, conclusions, and issue severity.

## REV-01 | Monthly subscriber billing-to-GL reconciliation
- **Owner:** Revenue Accounting Controller. Reconcile monthly subscriber billing export to financial GL posting totals; separately document approved timing items and investigate unexplained differences. Independent review by the tenth calendar day of the following month.
- **Walkthrough questions:** Which billing feeds are included? How are posting cutoffs handled? Which reports and parameters support completeness? Who reviews reconciling items and their subsequent settlement?
- **Evidence:** PBC-08 (monthly reconciliation export), PBC-09 (timing adjustment support). Three monthly records are included. Confirm source completeness and detailed adjustment support in a real engagement.
- **Preliminary result:** All three monthly records reconcile after approved adjustments, with timely independent review. August contains a documented $20,000 timing difference; it is not an unexplained variance.
