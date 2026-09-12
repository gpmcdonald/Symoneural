# Data / State / Backup Readiness

## Purpose

Classify state, define backup scope, and prove restore before unattended operation.

## Prerequisites

- applicable preceding hold points are satisfied or explicitly identified as unresolved
- required source/configuration identity is known
- prior evidence is preserved

## Hold Point

Persistent state is documented, secrets are separated, backups complete, and a restore test succeeds.

## Long-Hand Method

1. Enumerate state directories/databases/model stores.
2. Classify each as authoritative, rebuildable, disposable, migration-only, or sensitive.
3. Define backup destinations and retention.
4. Run a backup.
5. Restore into an isolated location.
6. Verify restored application/model/provenance state.
7. Record what is intentionally excluded.

## Script Method

`./workflows/91-data-state-backup/run.sh` (planned)

## Evidence To Preserve

- state inventory
- backup manifest
- backup result
- restore result
- retention policy
- excluded-state list

## Common Failures And Workarounds

- **Backup succeeds but restore fails:** Backup is invalid; fix and rerun both backup and restore.
- **Large models dominate backup:** Separate re-downloadable artifacts from authoritative local-only artifacts, preserving provenance.
- **Secrets included in ordinary archive:** Move to protected secret storage and encrypt/restrict any required secret backup.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/91-data-state-backup-fallback.md`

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
