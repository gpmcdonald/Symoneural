# Stage 6C — symoneural-live

## Purpose

Validate a plain software GStreamer live-media pipeline before adding NVIDIA hardware acceleration.

## Prerequisites

- API contract stable
- GStreamer core/plugins selected and license-audited
- input/output media requirements defined

## Hold Point

Software-only capture/decode/process/encode/output pipeline is stable before NVENC/NVDEC is enabled; hardware acceleration then passes the same functional tests.

## Long-Hand Method

1. Build GStreamer core and only the selected plugin sets.
2. Create the simplest software-only test pipeline.
3. Add one pipeline element at a time until the required software path works.
4. Run stability, error, and long-duration tests.
5. Record plugin/codec licenses.
6. Only after software PASS, add NVENC/NVDEC elements.
7. Compare hardware path output/behavior to software baseline.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/14-symoneural-live/run.sh
```

## Evidence To Preserve

- software pipeline definition
- plugin/license manifest
- software stability test
- hardware-accelerated pipeline definition
- software vs hardware comparison
- failure logs

## Common Failures And Workarounds

- **Pipeline negotiation failure:** Inspect caps and element compatibility before touching CUDA/driver settings.
- **Missing plugin:** Add only the required plugin package and audit its license.
- **Hardware path fails while software path works:** Focus on NVIDIA plugin/CUDA/driver integration; preserve the software pipeline as the known-good control.
- **FFmpeg alternative needed:** Treat FFmpeg/Rust-FFmpeg as a separate audited boundary. `--disable-gpl` alone does not make the entire dependency permissive.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/14-symoneural-live-fallback.md`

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
