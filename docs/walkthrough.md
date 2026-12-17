# Q3 2026 Control Walkthrough

**Company:** Aster Relay Wireless (fictional)  
**Systems:** Financial ERP and subscriber billing platform  
**Audit period:** July 1–September 30, 2026

## Audit support responsibilities

Coordinate evidence requests with control owners, review supporting records, document test results, and follow up on open items. Management owns the controls and corrective actions. Internal Audit determines the testing scope and approves conclusions.

## ITGC-01: Quarterly user access review

**Owner:** Finance Systems Manager

**Control:** An authorized reviewer checks the full list of active accounts, records decisions and business reasons, and completes the review within 15 calendar days after quarter-end.

**Walkthrough questions:** Who exports account records? How is the list checked for completeness? Who independently reviews privileged access? How are removals verified?

**Evidence:** PBC-01 and PBC-02. Match the four active accounts to the four review records and check dates, decisions, reviewer roles and supporting reasons.

**Result:** All four sample items passed. The complete sample population is assumed for this simulation.

## ITGC-02: Terminated user access removal

**Owner:** IAM Manager

**Control:** Remove ERP access within 24 elapsed hours of the HR termination timestamp (UTC).

**Walkthrough questions:** How does IAM receive HR notifications? How are overdue requests escalated? What happens if a disable action fails?

**Evidence:** PBC-03 and PBC-04. Match termination records to disable logs and calculate elapsed hours.

**Result:** Two of three items passed. T002 took 50 hours, exceeding the requirement by 26 hours. See [F-01](remediation.md).

## ITGC-03: Production change approval

**Owner:** Change Manager

**Control:** Production ERP and billing changes require documented approval and successful user acceptance testing (UAT) before deployment. The approver and implementer must be different roles.

**Walkthrough questions:** How is the production change list generated? How are emergency changes handled? Where are approval and UAT records stored?

**Evidence:** PBC-05 (change register), PBC-06 (CH001 approval and UAT), and PBC-07 (outstanding CH002 pre-deployment approval and UAT records).

**Result:** CH001 passed. CH002 remains pending until the requested evidence is received and evaluated; missing evidence is not automatically a confirmed control failure.

## REV-01: Monthly subscriber billing-to-GL reconciliation

**Owner:** Revenue Accounting Controller

**Control:** Compare monthly billing totals with general ledger postings. Document approved timing differences and investigate unexplained variances. Independent review is due by the tenth calendar day of the following month.

**Walkthrough questions:** Which billing feeds are included? How are posting cutoffs handled? How are source totals checked? Who reviews reconciling items and subsequent settlement?

**Evidence:** PBC-08 (monthly reconciliation) and PBC-09 (August timing adjustment).

**Result:** All three months reconciled after approved adjustments and were reviewed on time. August included a documented $20,000 timing difference, with no unexplained balance.

## Scope and limitations

All records and controls are fictional. The small populations are reviewed in full for demonstration. In a real audit, verify report completeness, agree on sampling and procedures, and obtain Internal Audit's approval of results and issue severity.
