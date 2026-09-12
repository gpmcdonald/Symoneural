# Coder Fallback Prompt — Stage 6D — symoneural-crypto

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/15-symoneural-crypto/README.md`

## Objective

Implement generic Stratum V2 behavior before introducing vendor-specific ASIC control.

## Prerequisites

- API contract stable
- Stratum V2 specification/permissive reference identified
- test server/simulator available

## Required Hold Point

Protocol framing, connection lifecycle, errors, reconnects, and telemetry pass against an isolated simulator before real miner/vendor integration begins.

## Evidence That Must Be Preserved

- protocol test vectors
- simulator results
- error/reconnect tests
- API telemetry tests
- vendor adapter provenance when added

## Known Failure Classes Already Considered

- **Vendor protocol differs from generic assumptions:** Keep it in a vendor adapter rather than contaminating the generic Stratum V2 layer.
- **Simulator passes but hardware fails:** Capture the wire behavior and compare vendor implementation details before changing generic protocol logic.
- **Vendor SDK license unclear:** Do not ingest it until the exact source/SDK terms are recorded.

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
15-symoneural-crypto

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
