# Stage 4 — Model Acquisition And Quantization

## Purpose

Create traceable original and derived model artifacts without losing the known-good upstream identity.

## Prerequisites

- Stage 3A untouched base-model inference passed
- model storage/provenance locations defined

## Hold Point

Every derived model can be traced to its exact original model, license, original checksum, conversion configuration, derived checksum, and validation result.

## Long-Hand Method

1. Retain the original downloaded model unchanged.
2. Record source, revision, files, license, and checksums.
3. Run baseline inference before transformation.
4. Select a quantization/conversion tool with pinned source/version.
5. Record every conversion option.
6. Generate the derived artifact.
7. Checksum the derived artifact.
8. Run comparison/acceptance tests.
9. Keep original and derived artifacts separately addressable.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/10-model-acquisition-quantization/run.sh
```

## Evidence To Preserve

- original model manifest/checksums
- license record
- baseline outputs
- conversion command/config
- derived checksums
- validation comparison

## Common Failures And Workarounds

- **Original model unavailable later:** Preserve the original artifact and metadata locally; do not rely on mutable remote availability.
- **Quantized output degrades:** Compare to the recorded original baseline and change one conversion parameter at a time.
- **Tool changes format defaults:** Pin the conversion tool/version and record explicit options rather than relying on defaults.
- **Model license forbids intended use:** Reject the model or change the intended deployment; tooling license does not override model license.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/10-model-acquisition-quantization-fallback.md`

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
