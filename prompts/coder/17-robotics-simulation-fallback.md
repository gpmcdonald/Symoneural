# Coder Fallback Prompt — Stage 8 — Robotics And Simulation

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/17-robotics-simulation/README.md`

## Objective

Build a generic configurable robot/machine simulator and require simulation success before physical execution.

## Prerequisites

- API/job/event foundation stable
- 3D/physics/kinematics source candidates selected
- machine configuration schema defined

## Required Hold Point

A generic configurable multi-axis machine can be loaded, visualized, moved, planned, collision-checked, and simulated; no physical command path is accepted before equivalent simulation passes.

## Evidence That Must Be Preserved

- machine schema/version
- kinematics tests
- 3D/motion tests
- collision tests
- simulated program execution logs
- manufacturer-config provenance

## Known Failure Classes Already Considered

- **IK has multiple/no solutions:** Expose solution constraints and failure state explicitly rather than choosing silently.
- **Simulation and real geometry differ:** Treat manufacturer/config calibration as versioned data and block physical execution until reconciled.
- **Collision model too coarse:** Increase geometry fidelity before physical use; do not bypass collision checks.
- **Hardware command requested before simulator PASS:** Reject the operation until equivalent simulation is verified.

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
17-robotics-simulation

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
