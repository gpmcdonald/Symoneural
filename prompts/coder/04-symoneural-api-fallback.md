# Coder Fallback Prompt — Stage 2A — symoneural-api

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/04-symoneural-api/README.md`

## Objective

Establish the server-side contract before downstream runtimes create incompatible interfaces.

## Prerequisites

- Stage 0/1 build foundation verified
- controlled Python environment available
- FastAPI/Pydantic/HTTPX/MCP sources selected and pinned

## Required Hold Point

Local mock server boots and the first stable health, status, capabilities, jobs, errors, events, auth-context, REST, SSE, WebSocket, and MCP/tool contracts are versioned.

## Evidence That Must Be Preserved

- API schema/version
- mock server startup log
- REST tests
- SSE stream test
- WebSocket test where used
- MCP/tool contract tests

## Known Failure Classes Already Considered

- **Frontend needs fields not in schema:** Change the contract deliberately, version it, and update contract tests before downstream code depends on it.
- **SSE disconnects:** Separate client disconnect handling from model/runtime errors; test reconnect semantics with mock events.
- **WebSocket used for everything:** Re-evaluate transport choice. Keep ordinary request/response on HTTP and one-way streaming on SSE when appropriate.
- **MCP tool shape diverges from API schema:** Create a shared schema boundary or explicit adapter; do not duplicate incompatible domain objects.

## Non-Negotiable Constraints

- Do not bypass or weaken the hold point.
- Do not use `AUTOREV`, `latest`, floating branches, or unrecorded mirrors for accepted state.
- Do not substitute host dependencies where controlled dependencies are required.
- Do not expose secrets.
- Do not use destructive Git/workspace cleanup.
- Do not mark anything Built/Tested/Integration Verified/Frozen without evidence.
- Prefer the smallest reversible change.
- Stop for Garrett's technical approval if architecture, licensing posture, security policy, canonical source, frozen interfaces, or acceptance criteria must change.

## Required Coder Response

1. **Failure Classification**
2. **Most Likely Root Cause**
3. **Evidence Needed If Root Cause Is Not Yet Proven**
4. **Minimal Corrective Change**
5. **Exact Files/Commands To Change Or Run**
6. **Why The Change Does Not Weaken The Hold Point**
7. **Re-Verification Procedure**
8. **Documentation/Recipe/Evidence Updates Required**
9. **Stop Condition Requiring Human Authorization**

## Failure Report Template

```text
WORKFLOW:
04-symoneural-api

FAILED STEP:

COMMAND:

EXIT CODE:

STDOUT/STDERR:

SOURCE / RECIPE / SERVICE / CONFIG IDENTITY:

ENVIRONMENT:

WHAT WAS ALREADY TRIED:

SECURITY / DATA / LICENSE IMPACT:

OTHER EVIDENCE:
```
