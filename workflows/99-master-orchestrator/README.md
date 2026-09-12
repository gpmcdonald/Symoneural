# Master Orchestration Workflow

## Purpose

Provide one controlled entry point that enforces workflow hold points without hiding individual stages.

## Prerequisites

- individual workflow methods documented
- helper scripts implemented and tested before master orchestration is enabled

## Hold Point

The orchestrator stops on the first failed required hold point, preserves logs, and never advances the system state beyond verified evidence.

## Long-Hand Method

1. Run workspace bootstrap.
2. Run Stage 0 toolchain build.
3. Run CPython sub-gate.
4. Run source ingest.
5. Stop and declare Stage 2 ready.
6. Run later workflows only when explicitly requested and their prerequisites are satisfied.
7. Preserve per-workflow logs/evidence.

## Script Method

Implemented v6 orchestrator; safe default is preflight:

```bash
./symo-master-orchestrator.sh --preflight
```

Additional safe modes include `--capture-reference`, `--record-toolchain`, and `--commission-preflight`. It does not automatically expose services, rotate credentials, or modify drivers.

## Evidence To Preserve

- orchestrator log
- per-workflow exit status
- evidence directory/index
- final readiness state

## Common Failures And Workarounds

- **A child script returns nonzero:** Stop immediately, show the failed workflow/log path, and rerun only after the hold point is resolved.
- **Rerun would overwrite a workspace:** Refuse destructive actions; reconcile existing state first.
- **User intentionally wants a deviation:** Record the deviation and invoke that workflow's deviation rule rather than adding hidden flags.
- **Component count changed:** Read the manifest/recipes dynamically; never rely on a hard-coded count.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/99-master-orchestrator-fallback.md`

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

A deviation is allowed only when the normal path cannot satisfy a defined technical requirement.

Before deviating:

1. record the reason
2. identify the affected source, recipe, interface, or hold point
3. record the proposed replacement or workaround
4. review license/provenance impact
5. run the same or stronger verification tests
6. update `Source-Dependencies.md`, `System-BOM.md`, and the applicable workflow README
7. do not silently weaken a hold point

Emergency local experiments may use temporary overrides, but temporary overrides do not become accepted SyMoNeuRaL build state until they are converted into tracked recipes/configuration.
