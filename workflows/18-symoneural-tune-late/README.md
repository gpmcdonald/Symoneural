# Stage 9 — Late symoneural-tune

## Purpose

Perform custom driver/kernel/GPU optimization only from measured workload evidence.

## Prerequisites

- Stage 2B untouched baseline preserved
- real stable workloads exist
- performance/telemetry evidence identifies a bottleneck

## Hold Point

Every modification has a measurable target, can be compared against the untouched baseline, and can be reverted without losing the known-good path.

## Long-Hand Method

1. Capture a reproducible workload and baseline metrics.
2. Form a specific hypothesis.
3. Modify only the smallest required open source/kernel/tuning layer.
4. Record exact patch and source revision.
5. Rerun correctness tests before performance tests.
6. Compare performance and stability to baseline.
7. Reject changes that do not provide repeatable benefit.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/18-symoneural-tune-late/run.sh
```

## Evidence To Preserve

- baseline workload
- baseline metrics
- patch/revision
- correctness test
- performance comparison
- rollback path

## Common Failures And Workarounds

- **Optimization changes correctness:** Revert immediately; correctness hold points outrank performance.
- **Benefit is within noise:** Increase sample size/control variables; do not accept an unmeasurable optimization.
- **Vendor binary needs modification:** Do not modify beyond vendor-granted rights. Move the optimization to an allowed layer.
- **Driver patch destabilizes unrelated workloads:** Keep the stock baseline available and narrow/reject the patch.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/18-symoneural-tune-late-fallback.md`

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
