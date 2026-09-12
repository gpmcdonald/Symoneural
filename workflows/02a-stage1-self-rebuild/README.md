# Stage 1 — Controlled Build Fabric Self-Rebuild

## Purpose

Rebuild the accepted Stage 0 set in isolation using controlled outputs where practical and detect unintended host contamination.

## Prerequisites

- Stage 0.0 recorded
- Stage 0.1–0.11 individually pass
- accepted source locks complete

## Hold Point

Second build uses the same selected sources/dependencies, produces the same selected versions/tests, and shows no unintended host dependency resolution.

## Long-Hand Method

1. Create an isolated second build directory.
2. Freeze the exact source-lock revision used by the first build.
3. Prefer controlled Stage 0 outputs in PATH/sysroot/tool lookup where applicable.
4. Rebuild the accepted Stage 0 set without deleting first-build evidence.
5. Capture compiler/linker/search-path traces.
6. Run the same component and integration tests.
7. Compare versions, dependency resolution, and artifacts.
8. Classify differences and reopen any contaminated hold point.

## Script Method

`./workflows/02a-stage1-self-rebuild/run.sh --preflight`

Automated full rebuild remains blocked until the Stage 0 recipe target manifest exists.

## Evidence To Preserve

- first/second build IDs
- source-lock revision
- tool-resolution traces
- version/test comparison
- artifact comparison

## Common Failures And Workarounds

- **Host library resolves:** Fix recipe/sysroot/search paths and repeat.
- **Artifacts differ but tests pass:** Determine whether timestamps/paths/build IDs explain it; do not claim byte reproducibility without proof.
- **Rebuild risks first evidence:** Use isolated build directories; never clean accepted evidence as a shortcut.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/02a-stage1-self-rebuild-fallback.md`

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
