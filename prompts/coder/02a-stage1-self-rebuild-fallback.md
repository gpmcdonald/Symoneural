# Coder Fallback Prompt — Stage 1 — Controlled Build Fabric Self-Rebuild

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/02a-stage1-self-rebuild/README.md`

## Objective

Rebuild the accepted Stage 0 set in isolation using controlled outputs where practical and detect unintended host contamination.

## Prerequisites

- Stage 0.0 recorded
- Stage 0.1–0.11 individually pass
- accepted source locks complete

## Required Hold Point

Second build uses the same selected sources/dependencies, produces the same selected versions/tests, and shows no unintended host dependency resolution.

## Evidence That Must Be Preserved

- first/second build IDs
- source-lock revision
- tool-resolution traces
- version/test comparison
- artifact comparison

## Known Failure Classes Already Considered

- **Host library resolves:** Fix recipe/sysroot/search paths and repeat.
- **Artifacts differ but tests pass:** Determine whether timestamps/paths/build IDs explain it; do not claim byte reproducibility without proof.
- **Rebuild risks first evidence:** Use isolated build directories; never clean accepted evidence as a shortcut.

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
02a-stage1-self-rebuild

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
