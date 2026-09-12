# Testing Guard Validation

## Purpose

Prove that critical guards fail against the defect they claim to catch.

## Prerequisites

- applicable preceding hold points are satisfied or explicitly identified as unresolved
- required source/configuration identity is known
- prior evidence is preserved

## Hold Point

Each critical guard has a positive control and at least one relevant negative control with recorded expected/actual behavior.

## Long-Hand Method

1. List critical guards and the defect each claims to prevent.
2. Run positive-control good state.
3. Introduce a safe intentional bad state or fixture.
4. Run negative control.
5. Confirm the guard turns red for the intended reason.
6. Restore the good state.
7. Link the evidence to the build/test version.

## Script Method

`./workflows/92-testing-guard-validation/run.sh` (planned)

## Evidence To Preserve

- guard inventory
- positive-control result
- negative-control result
- fixture identity
- restoration result

## Common Failures And Workarounds

- **Guard stays green on bad fixture:** The guard is not verified; fix the guard or fixture.
- **Negative fixture triggers unrelated failure:** Refine the fixture so the test discriminates the intended defect.
- **Test is destructive:** Replace with an isolated fixture/simulator; never endanger production state just to prove a guard.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/92-testing-guard-validation-fallback.md`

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
