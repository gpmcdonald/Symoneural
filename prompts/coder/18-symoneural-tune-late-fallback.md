# Coder Fallback Prompt — Stage 9 — Late symoneural-tune

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/18-symoneural-tune-late/README.md`

## Objective

Perform custom driver/kernel/GPU optimization only from measured workload evidence.

## Prerequisites

- Stage 2B untouched baseline preserved
- real stable workloads exist
- performance/telemetry evidence identifies a bottleneck

## Required Hold Point

Every modification has a measurable target, can be compared against the untouched baseline, and can be reverted without losing the known-good path.

## Evidence That Must Be Preserved

- baseline workload
- baseline metrics
- patch/revision
- correctness test
- performance comparison
- rollback path

## Known Failure Classes Already Considered

- **Optimization changes correctness:** Revert immediately; correctness hold points outrank performance.
- **Benefit is within noise:** Increase sample size/control variables; do not accept an unmeasurable optimization.
- **Vendor binary needs modification:** Do not modify beyond vendor-granted rights. Move the optimization to an allowed layer.
- **Driver patch destabilizes unrelated workloads:** Keep the stock baseline available and narrow/reject the patch.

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
18-symoneural-tune-late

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
