# Operations Readiness

## Purpose

Ensure services can be monitored, restarted, rolled back, backed up, restored, and alerted without relying on user discovery.

## Prerequisites

- applicable preceding hold points are satisfied or explicitly identified as unresolved
- required source/configuration identity is known
- prior evidence is preserved

## Hold Point

Critical service health is observable, alerts work, restart/rollback works, and backup/restore evidence exists.

## Long-Hand Method

1. Define service owners/start/stop/restart paths.
2. Add health/readiness checks.
3. Define logs and resource metrics.
4. Configure critical alerts.
5. Test a controlled service failure.
6. Verify alert fires.
7. Restart/recover service.
8. Verify application health.
9. Verify last-known-good rollback procedure.
10. Confirm backup/restore readiness.

## Script Method

`./workflows/93-operations-readiness/run.sh` (planned)

## Evidence To Preserve

- service runbook
- health tests
- alert test
- failure/recovery log
- rollback result
- backup/restore link

## Common Failures And Workarounds

- **Service is down but health stays green:** Fix health semantics before unattended operation.
- **Alert does not fire:** Treat monitoring as failed; do not rely on manual observation.
- **Rollback requires undocumented manual state:** Capture that state and make rollback reproducible.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/93-operations-readiness-fallback.md`

Procedure:

1. Stop the workflow at the failed hold point.
2. Preserve the exact command, exit code, stdout/stderr, logs, source/config identity, and environment details.
3. Open the fallback prompt.
4. Fill in its Failure Report Template with actual evidence.
5. Send the completed prompt to Coder.
6. Apply only the smallest reviewed corrective change.
7. Re-run the failed step and all downstream verification required by this README.
8. If Coder recommends changing architecture, licensing, security policy, source provenance, a frozen interface, or hold-point criteria, stop for Garrett's technical approval.

Coder is a diagnostic/escalation path, not a bypass path.

## Deviation Rule

A deviation must be documented before the resulting state is accepted.

The deviation record must include:

- reason
- affected hold point
- source/security/operations impact
- alternative method
- equivalent or stronger verification
- required documentation updates

Do not silently weaken the hold point.
