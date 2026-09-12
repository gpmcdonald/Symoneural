# Coder Fallback Prompt — System Definition Of Done

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/94-system-definition-of-done/README.md`

## Objective

Evaluate the whole rebuilt system against provenance, runtime, security, data, testing, operations, and hardware acceptance criteria.

## Prerequisites

- applicable preceding hold points are satisfied or explicitly identified as unresolved
- required source/configuration identity is known
- prior evidence is preserved

## Required Hold Point

All mandatory acceptance areas in `System-Definition-of-Done.md` are Verified; deferred optional runtimes are explicitly scoped out.

## Evidence That Must Be Preserved

- acceptance matrix
- core regression
- release identity
- deferred-scope list
- final sign-off

## Known Failure Classes Already Considered

- **One area is only Selected/Planned:** System is not Done; complete or explicitly remove the area from required scope.
- **Optional runtime blocks release:** Decide whether it is actually required; defer only with explicit scope statement.
- **Recovery cannot be demonstrated:** Operations acceptance fails regardless of functional success.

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
94-system-definition-of-done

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
