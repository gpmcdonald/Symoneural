# Coder Fallback Prompt — Stage 12 — Commissioning

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/95-commissioning/README.md`

## Objective

Commission the accepted build from local-only operation through the approved network exposure level with monitoring, recovery, and soak evidence.

## Prerequisites

- System Definition of Done candidate passes
- security/data/testing/operations gates current
- no unresolved P0 immediate action

## Required Hold Point

Accepted scope completes local commissioning, soak, recovery/rollback checks, required network exposure tests, and final regression with evidence.

## Evidence That Must Be Preserved

- candidate build identity
- commissioning level results
- soak record
- rollback/recovery result
- alert evidence
- final regression
- approval record

## Known Failure Classes Already Considered

- **Monitoring destination TBD:** Commissioning cannot pass for unattended/public operation.
- **Soak has correctness failure:** Fix/reverify and reset the affected soak clock.
- **Rollback cannot restore service:** Operations gate reopens.
- **Public ingress changes local behavior:** Disable ingress and fix the edge boundary.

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
95-commissioning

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
