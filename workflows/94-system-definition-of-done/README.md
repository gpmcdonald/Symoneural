# System Definition Of Done

## Purpose

Evaluate the whole rebuilt system against provenance, runtime, security, data, testing, operations, and hardware acceptance criteria.

## Prerequisites

- applicable preceding hold points are satisfied or explicitly identified as unresolved
- required source/configuration identity is known
- prior evidence is preserved

## Hold Point

All mandatory acceptance areas in `System-Definition-of-Done.md` are Verified; deferred optional runtimes are explicitly scoped out.

## Long-Hand Method

1. Review build/provenance acceptance.
2. Review core runtime acceptance.
3. Review security acceptance.
4. Review data/backup/restore acceptance.
5. Review testing/negative-control acceptance.
6. Review operations acceptance.
7. Review GPU/physical safety acceptance.
8. List deferred optional runtimes/features.
9. Run final end-to-end Core Bring-Up regression.
10. Record the accepted release/build identity.

## Script Method

`./workflows/94-system-definition-of-done/run.sh` (planned)

## Evidence To Preserve

- acceptance matrix
- core regression
- release identity
- deferred-scope list
- final sign-off

## Common Failures And Workarounds

- **One area is only Selected/Planned:** System is not Done; complete or explicitly remove the area from required scope.
- **Optional runtime blocks release:** Decide whether it is actually required; defer only with explicit scope statement.
- **Recovery cannot be demonstrated:** Operations acceptance fails regardless of functional success.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/94-system-definition-of-done-fallback.md`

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
