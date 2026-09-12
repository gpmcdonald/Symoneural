# Stage 6D — symoneural-crypto

## Purpose

Implement generic Stratum V2 behavior before introducing vendor-specific ASIC control.

## Prerequisites

- API contract stable
- Stratum V2 specification/permissive reference identified
- test server/simulator available

## Hold Point

Protocol framing, connection lifecycle, errors, reconnects, and telemetry pass against an isolated simulator before real miner/vendor integration begins.

## Long-Hand Method

1. Define SyMoNeuRaL-owned protocol data structures.
2. Implement the generic TCP/session framing/parser.
3. Build an isolated simulator/test server.
4. Test valid and invalid messages.
5. Test disconnect/reconnect and timeout behavior.
6. Expose normalized telemetry/control through the API.
7. Only then add vendor-specific miner adapters.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/15-symoneural-crypto/run.sh
```

## Evidence To Preserve

- protocol test vectors
- simulator results
- error/reconnect tests
- API telemetry tests
- vendor adapter provenance when added

## Common Failures And Workarounds

- **Vendor protocol differs from generic assumptions:** Keep it in a vendor adapter rather than contaminating the generic Stratum V2 layer.
- **Simulator passes but hardware fails:** Capture the wire behavior and compare vendor implementation details before changing generic protocol logic.
- **Vendor SDK license unclear:** Do not ingest it until the exact source/SDK terms are recorded.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/15-symoneural-crypto-fallback.md`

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
