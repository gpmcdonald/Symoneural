# Coder Fallback Prompt — Stage 10 — symoneural-adaptive-fabric

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/19-symoneural-adaptive-fabric/README.md`

## Objective

Introduce distributed routing/state/failover only after single-node semantics are stable.

## Prerequisites

- one-node API/routing/state stable
- multiple runtimes/jobs stable locally
- candidate fabric source/license record approved if used

## Required Hold Point

Multi-node routing and failover preserve the same observable semantics as the verified single-node system.

## Evidence That Must Be Preserved

- single-node baseline
- routing/state specification
- two-node tests
- failover tests
- recovery/consistency tests

## Known Failure Classes Already Considered

- **Distributed state diverges:** Stop scaling and define consistency/ownership rules explicitly.
- **Routing changes application behavior:** Preserve the single-node API contract and fix the fabric adapter.
- **Candidate upstream source/license unclear:** Keep it as candidate and implement owned interfaces until the source decision is resolved.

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
19-symoneural-adaptive-fabric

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
