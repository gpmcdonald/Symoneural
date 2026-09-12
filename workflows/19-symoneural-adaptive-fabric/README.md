# Stage 10 — symoneural-adaptive-fabric

## Purpose

Introduce distributed routing/state/failover only after single-node semantics are stable.

## Prerequisites

- one-node API/routing/state stable
- multiple runtimes/jobs stable locally
- candidate fabric source/license record approved if used

## Hold Point

Multi-node routing and failover preserve the same observable semantics as the verified single-node system.

## Long-Hand Method

1. Freeze single-node routing/state behavior.
2. Define node identity and capability advertisement.
3. Define distributed routing rules.
4. Define state ownership/replication behavior.
5. Introduce two-node tests.
6. Test node loss/failover.
7. Test consistency/recovery.
8. Scale only after semantics remain stable.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/19-symoneural-adaptive-fabric/run.sh
```

## Evidence To Preserve

- single-node baseline
- routing/state specification
- two-node tests
- failover tests
- recovery/consistency tests

## Common Failures And Workarounds

- **Distributed state diverges:** Stop scaling and define consistency/ownership rules explicitly.
- **Routing changes application behavior:** Preserve the single-node API contract and fix the fabric adapter.
- **Candidate upstream source/license unclear:** Keep it as candidate and implement owned interfaces until the source decision is resolved.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/19-symoneural-adaptive-fabric-fallback.md`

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
