# Stage 5 — Training And LoRA

## Purpose

Produce reproducible adapters/fine-tunes only after base inference is proven.

## Prerequisites

- Stage 3A base model passed
- Stage 4 provenance chain established
- training dataset source/rights recorded
- training framework source/license verified

## Hold Point

Every adapter has base-model identity, dataset identity, training config, framework/runtime versions, checksum, evaluation result, and verified load/unload compatibility.

## Long-Hand Method

1. Freeze the base model identity/checksum.
2. Freeze the dataset identity and permitted use.
3. Select the training/LoRA framework and exact version.
4. Record hyperparameters and environment versions.
5. Train the adapter.
6. Checksum outputs.
7. Evaluate against the baseline and acceptance set.
8. Load/unload the adapter in the serving runtime.
9. Record compatibility and regressions.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/11-training-lora/run.sh
```

Unsloth remains conditional until the exact selected source areas and licenses are approved.

## Evidence To Preserve

- base model identity
- dataset manifest
- training config
- framework/runtime versions
- adapter checksum
- evaluation report
- load/unload test

## Common Failures And Workarounds

- **Dataset provenance incomplete:** Stop training and resolve source/rights first.
- **Adapter loads but output regresses:** Compare training config, dataset revision, and runtime version to the last accepted artifact.
- **Training OOM:** Reduce batch/context/model size or use a different accepted technique; keep the changed configuration recorded.
- **Framework mixes licenses:** Restrict to approved source areas or choose another framework.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/11-training-lora-fallback.md`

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
