# Stage 6B — symoneural-remix

## Purpose

Build controlled audio/DSP workflows using permissive sources where practical.

## Prerequisites

- API contract stable
- audio source/codec requirements defined
- service-specific rights/terms reviewed where applicable

## Hold Point

Selected audio sources decode/process correctly through SyMoNeuRaL-owned DSP/orchestration interfaces and service/content licensing remains separately tracked.

## Long-Hand Method

1. Select the minimum audio source/runtime components required.
2. Build librespot only if the intended use and service terms permit it.
3. Define SyMoNeuRaL-owned audio frame/buffer interfaces.
4. Implement deterministic DSP tests.
5. Separate service integration from generic DSP.
6. Record codec/library licenses.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/13-symoneural-remix/run.sh
```

## Evidence To Preserve

- audio dependency versions/licenses
- DSP regression tests
- buffer/latency measurements
- service adapter tests where used

## Common Failures And Workarounds

- **Service API/client behavior changes:** Keep service-specific code behind an adapter and preserve generic DSP interfaces.
- **Codec unavailable:** Choose an approved codec implementation or an external conversion boundary; record its license.
- **Audio drift/dropouts:** Test buffer sizes, clocks, resampling, and backpressure independently of service/network behavior.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/13-symoneural-remix-fallback.md`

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
