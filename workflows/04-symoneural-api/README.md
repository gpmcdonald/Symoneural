# Stage 2A — symoneural-api

## Purpose

Establish the server-side contract before downstream runtimes create incompatible interfaces.

## Prerequisites

- Stage 0/1 build foundation verified
- controlled Python environment available
- FastAPI/Pydantic/HTTPX/MCP sources selected and pinned

## Hold Point

Local mock server boots and the first stable health, status, capabilities, jobs, errors, events, auth-context, REST, SSE, WebSocket, and MCP/tool contracts are versioned.

## Long-Hand Method

1. Build/install the selected server dependencies through the controlled source path.
2. Create SyMoNeuRaL-owned API source.
3. Define Pydantic schemas before binding to real runtimes.
4. Implement mock health/status/capability endpoints.
5. Implement mock SSE lifecycle and event format.
6. Implement WebSocket only where bidirectional realtime behavior is actually required.
7. Define structured error responses and job/event IDs.
8. Define authentication context without public ingress.
9. Write contract tests.
10. Freeze/version the first accepted contract.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/04-symoneural-api/run.sh
```

No script currently exists in this documentation package. The long-hand method remains authoritative until an implementation script is created and verified.

## Evidence To Preserve

- API schema/version
- mock server startup log
- REST tests
- SSE stream test
- WebSocket test where used
- MCP/tool contract tests

## Common Failures And Workarounds

- **Frontend needs fields not in schema:** Change the contract deliberately, version it, and update contract tests before downstream code depends on it.
- **SSE disconnects:** Separate client disconnect handling from model/runtime errors; test reconnect semantics with mock events.
- **WebSocket used for everything:** Re-evaluate transport choice. Keep ordinary request/response on HTTP and one-way streaming on SSE when appropriate.
- **MCP tool shape diverges from API schema:** Create a shared schema boundary or explicit adapter; do not duplicate incompatible domain objects.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/04-symoneural-api-fallback.md`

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
