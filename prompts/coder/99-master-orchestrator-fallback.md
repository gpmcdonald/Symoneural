# Coder Fallback Prompt — Master Orchestration Workflow

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/99-master-orchestrator/README.md`

## Objective

Provide one controlled entry point that enforces workflow hold points without hiding individual stages.

## Prerequisites

- individual workflow methods documented
- helper scripts implemented and tested before master orchestration is enabled

## Required Hold Point

The orchestrator stops on the first failed required hold point, preserves logs, and never advances the system state beyond verified evidence.

## Evidence That Must Be Preserved

- orchestrator log
- per-workflow exit status
- evidence directory/index
- final readiness state

## Known Failure Classes Already Considered

- **A child script returns nonzero:** Stop immediately, show the failed workflow/log path, and rerun only after the hold point is resolved.
- **Rerun would overwrite a workspace:** Refuse destructive actions; reconcile existing state first.
- **User intentionally wants a deviation:** Record the deviation and invoke that workflow's deviation rule rather than adding hidden flags.
- **Component count changed:** Read the manifest/recipes dynamically; never rely on a hard-coded count.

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
99-master-orchestrator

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
