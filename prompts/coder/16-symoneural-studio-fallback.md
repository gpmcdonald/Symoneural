# Coder Fallback Prompt — Stage 7 — symoneural-studio

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/16-symoneural-studio/README.md`

## Objective

Build the visual graph/agent workspace after the API, job, event, model, and tool contracts are stable enough to avoid repeated rewrites.

## Prerequisites

- frontend shell available
- API/MCP/jobs/events contracts stable
- LLM/image/tool runtimes available for real execution testing

## Required Hold Point

Graph editing can persist/restore a workflow, and graph execution successfully drives real SyMoNeuRaL services through stable contracts without embedding restricted upstream execution code.

## Evidence That Must Be Preserved

- graph schema/version
- save/load tests
- mock execution tests
- real runtime integration tests
- plugin/source/license records

## Known Failure Classes Already Considered

- **Lower-level API changes:** Version the graph schema/adapters; do not hard-code transient service internals into node definitions.
- **Plugin dependency is GPL/AGPL:** Isolate/reject it according to the recorded license decision rather than silently bundling it.
- **Long-running graph loses state:** Use explicit job/event IDs and resumable persisted graph state.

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
16-symoneural-studio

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
