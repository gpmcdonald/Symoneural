# Stage -1 — Current-System Reference Capture

## Purpose

Capture the running system's evidence, measurements, known failures, and migration/reference artifacts before the rebuild reaches the same subsystems.

## Prerequisites

- applicable preceding hold points are satisfied or explicitly identified as unresolved
- required source/configuration identity is known
- prior evidence is preserved

## Hold Point

Current behavior, evidence, defects, state locations, security gaps, and migration/reference status are documented without treating current binaries as accepted rebuild artifacts.

## Long-Hand Method

1. Inventory running services/processes and their start mechanisms.
2. Record current engine binaries and SHA-256 values.
3. Record model/adapter locations, sizes, checksums, licenses, and current serving status.
4. Record current API/UI behavior and measured latency/resource results.
5. Capture the current test-suite revision/result.
6. Capture GPU lease/governor evidence and negative controls.
7. Capture known defect findings from handoff/work logs.
8. Identify current persistent state, backups/offload, and secrets locations without copying secret values into docs.
9. Classify each artifact as reference, migration input, rebuildable, disposable, or intentionally replaced.

## Script Method

`./workflows/00a-current-system-reference/run.sh` (planned; long-hand remains authoritative)

## Evidence To Preserve

- service inventory
- binary hashes
- model manifest
- test results
- performance measurements
- known-defect list
- state/backup map

## Common Failures And Workarounds

- **Service inventory incomplete:** Use system/user service listings plus process/socket inspection; record unknowns rather than guessing.
- **Binary provenance unknown:** Hash and archive the binary as reference evidence, then mark source provenance unresolved.
- **Model metadata missing:** Record file identity/checksum and locate the source/license record before treating it as migratable.
- **Secret exposure discovered:** Do not copy the secret into evidence; rotate it and record only the remediation status.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/00a-current-system-reference-fallback.md`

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
