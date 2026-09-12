# Coder Fallback Prompt — Stage 2C — Frontend Shell

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/06-frontend-shell/README.md`

## Objective

Create the reproducible Next.js/React UI shell against mock API contracts before real runtimes are attached.

## Prerequisites

- Stage 0/1 build foundation verified
- Stage 2A mock API contracts available
- frontend source/dependency licenses recorded

## Required Hold Point

Frontend builds reproducibly, renders the application shell, streams mock output, renders graph/code-editor surfaces, and handles API failures/disconnects.

## Evidence That Must Be Preserved

- package lockfile
- selected Node/package-manager version
- production build output
- mock REST/SSE integration tests
- graph/editor smoke tests

## Known Failure Classes Already Considered

- **Node dependency resolution changes:** Treat the lockfile as authoritative, pin package manager/runtime versions, and investigate any lockfile regeneration.
- **Server/client rendering mismatch:** Reduce environment-dependent rendering and separate browser-only APIs from server components.
- **Graph library API changes:** Pin the exact dependency version before building SyMoNeuRaL graph abstractions.
- **Mock/API mismatch:** Update the shared contract intentionally; do not add frontend-only undocumented fields.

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
06-frontend-shell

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
