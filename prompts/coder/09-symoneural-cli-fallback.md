# Coder Fallback Prompt — Stage 3C — symoneural-cli

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/09-symoneural-cli/README.md`

## Objective

Provide command-line access to SyMoNeuRaL through stable API/MCP contracts rather than direct runtime-specific integrations.

## Prerequisites

- Stage 2A API contract frozen enough for client use
- selected provider SDK/MCP sources recorded

## Required Hold Point

CLI authenticates locally, calls capabilities/tools, streams output, and handles structured errors without bypassing the SyMoNeuRaL API boundary.

## Evidence That Must Be Preserved

- CLI version/source
- API contract version
- streaming test
- tool/MCP test
- auth/error tests

## Known Failure Classes Already Considered

- **CLI wants direct runtime access:** Add the missing API/MCP capability instead of embedding a private runtime integration.
- **Provider SDK changes:** Keep provider-specific changes behind the adapter and preserve CLI command semantics.
- **Auth not yet finalized:** Use an explicit local development auth mode; do not invent public-token behavior before the auth design is frozen.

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
09-symoneural-cli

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
