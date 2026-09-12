# Coder Fallback Prompt — Stage 6B — symoneural-remix

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/13-symoneural-remix/README.md`

## Objective

Build controlled audio/DSP workflows using permissive sources where practical.

## Prerequisites

- API contract stable
- audio source/codec requirements defined
- service-specific rights/terms reviewed where applicable

## Required Hold Point

Selected audio sources decode/process correctly through SyMoNeuRaL-owned DSP/orchestration interfaces and service/content licensing remains separately tracked.

## Evidence That Must Be Preserved

- audio dependency versions/licenses
- DSP regression tests
- buffer/latency measurements
- service adapter tests where used

## Known Failure Classes Already Considered

- **Service API/client behavior changes:** Keep service-specific code behind an adapter and preserve generic DSP interfaces.
- **Codec unavailable:** Choose an approved codec implementation or an external conversion boundary; record its license.
- **Audio drift/dropouts:** Test buffer sizes, clocks, resampling, and backpressure independently of service/network behavior.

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
13-symoneural-remix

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
