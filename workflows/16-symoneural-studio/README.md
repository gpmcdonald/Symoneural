# Stage 7 — symoneural-studio

## Purpose

Build the visual graph/agent workspace after the API, job, event, model, and tool contracts are stable enough to avoid repeated rewrites.

## Prerequisites

- frontend shell available
- API/MCP/jobs/events contracts stable
- LLM/image/tool runtimes available for real execution testing

## Hold Point

Graph editing can persist/restore a workflow, and graph execution successfully drives real SyMoNeuRaL services through stable contracts without embedding restricted upstream execution code.

## Long-Hand Method

1. Build graph editing first using XYFlow/React Flow.
2. Define SyMoNeuRaL-owned graph schema.
3. Implement save/load/version behavior.
4. Mock execution against Stage 2A contracts.
5. Integrate tools/models/jobs/events only after their contracts stabilize.
6. Evaluate DeepSeek Harness only through an approved source/license record.
7. Keep ComfyUI GPL source outside the proprietary core unless a deliberate GPL decision is made.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/16-symoneural-studio/run.sh
```

## Evidence To Preserve

- graph schema/version
- save/load tests
- mock execution tests
- real runtime integration tests
- plugin/source/license records

## Common Failures And Workarounds

- **Lower-level API changes:** Version the graph schema/adapters; do not hard-code transient service internals into node definitions.
- **Plugin dependency is GPL/AGPL:** Isolate/reject it according to the recorded license decision rather than silently bundling it.
- **Long-running graph loses state:** Use explicit job/event IDs and resumable persisted graph state.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/16-symoneural-studio-fallback.md`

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
