# Finding F-01: Delayed access removal

**Control:** ITGC-02  
**Sample:** T002 / U006  
**Evidence:** PBC-03 and PBC-04  
**Owner:** IAM Manager  
**Target date:** November 15, 2026  
**Status as of October 20, 2026:** Open

## Finding

Access was disabled 50 hours after the HR termination timestamp. The control requires access removal within 24 hours, so the delay exceeded the requirement by 26 hours.

## Risk

Former employees could retain unauthorized access to the ERP and potentially affect financial reporting. There is no evidence of actual misuse in this case.

## Proposed corrective action

- Investigate the timing of HR notifications and IAM ticket handoffs to identify the root cause.
- Add monitoring and escalation for overdue access removal requests.
- Review recent termination events to confirm timely access removal.

## Closure criteria

Document the root cause, provide evidence of the updated monitoring process, and provide new access removal records for Internal Audit's independent review before closing the finding.

## Outstanding evidence request PBC-07

Request CH002 pre-deployment approval and UAT records. If the records are unavailable, escalate to Internal Audit for review. Do not create or backdate approval records.
