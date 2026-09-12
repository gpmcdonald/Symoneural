# Stage 12 — Commissioning

## Purpose

Commission the accepted build from local-only operation through the approved network exposure level with monitoring, recovery, and soak evidence.

## Prerequisites

- System Definition of Done candidate passes
- security/data/testing/operations gates current
- no unresolved P0 immediate action

## Hold Point

Accepted scope completes local commissioning, soak, recovery/rollback checks, required network exposure tests, and final regression with evidence.

## Long-Hand Method

1. Record candidate build/source-lock/host-toolchain identity.
2. Commission Level 0 local process operation.
3. Commission Level 1 local UI/API operation.
4. Run restart/rollback and backup/restore spot checks.
5. Run 24-hour local/core soak.
6. If required, commission private-network access and repeat security/monitoring checks.
7. If accepted scope requires public ingress, satisfy Level 3 prerequisites and enable it deliberately.
8. Run additional public soak if applicable.
9. Re-run final security, operations, and core regression checks.
10. Record technical approval and accepted limitations.

## Script Method

`./workflows/95-commissioning/run.sh --preflight`

The script never enables public interfaces automatically.

## Evidence To Preserve

- candidate build identity
- commissioning level results
- soak record
- rollback/recovery result
- alert evidence
- final regression
- approval record

## Common Failures And Workarounds

- **Monitoring destination TBD:** Commissioning cannot pass for unattended/public operation.
- **Soak has correctness failure:** Fix/reverify and reset the affected soak clock.
- **Rollback cannot restore service:** Operations gate reopens.
- **Public ingress changes local behavior:** Disable ingress and fix the edge boundary.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/95-commissioning-fallback.md`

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

A deviation must record reason, affected hold point, alternative, license/security/provenance impact, equivalent-or-stronger verification, and required documentation updates. Architecture or hold-point changes require Garrett's approval.
