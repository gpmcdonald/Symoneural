# Coder Fallback Prompt — Stage 3B — symoneural-ravencalc

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/08-symoneural-ravencalc/README.md`

## Objective

Build deterministic symbolic/numerical mathematics independently of LLM inference.

## Prerequisites

- Stage 0/1 verified
- controlled Python available
- NumPy/SymPy source/license records selected
- API result/error contract available

## Required Hold Point

Representative symbolic/numerical/calculus tests pass deterministically and results serialize through the API schema.

## Evidence That Must Be Preserved

- NumPy/SymPy versions
- math regression results
- precision policy
- API serialization tests

## Known Failure Classes Already Considered

- **Different symbolic forms compare unequal:** Normalize expressions or compare mathematical equivalence, not only string formatting.
- **Floating-point drift:** Use explicit tolerances/precision and record the numeric backend.
- **LLM explanation contradicts math result:** The deterministic math result remains authoritative; treat AI output as commentary.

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
08-symoneural-ravencalc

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
