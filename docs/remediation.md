# Finding F-01 — Delayed access removal

**Control:** ITGC-02 | **Sample:** T002 / U006 | **Evidence:** PBC-03 and PBC-04  
**Condition:** Terminated-user access was disabled 50 elapsed hours after the HR termination timestamp; the demo control permits 24 hours. The excess is 26 hours.  
**Risk:** Former personnel could retain inappropriate access to the ERP, potentially affecting financial reporting. No unauthorized activity is asserted.  
**Root cause:** Not confirmed. Proposed investigation: compare HR notification and IAM ticket handoff timestamps, assess alerts and escalation ownership.  
**Management action:** IAM Manager to confirm the cause, implement SLA monitoring with escalation for overdue terminations, and document an independent review of recent termination events.  
**Target date:** November 15, 2026 (fictional).  
**Status as of October 20:** Open.  
**Closure evidence:** Approved root-cause analysis, implemented monitoring configuration, and a fresh period's timely disable records. Internal Audit independently validates remediation before closure.

## Follow-up PBC-07
Separately, CH002 approval and UAT evidence is outstanding. Request a contemporaneous approval record and test evidence; if unavailable, escalate to Internal Audit for evaluation. Do not backdate or create replacement approval evidence.
