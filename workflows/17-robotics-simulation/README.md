# Stage 8 — Robotics And Simulation

## Purpose

Build a generic configurable robot/machine simulator and require simulation success before physical execution.

## Prerequisites

- API/job/event foundation stable
- 3D/physics/kinematics source candidates selected
- machine configuration schema defined

## Hold Point

A generic configurable multi-axis machine can be loaded, visualized, moved, planned, collision-checked, and simulated; no physical command path is accepted before equivalent simulation passes.

## Long-Hand Method

1. Define generic machine/axis/joint/coordinate/tooling schema.
2. Implement forward kinematics.
3. Implement inverse kinematics.
4. Implement 3D visualization.
5. Implement motion/path planning.
6. Implement collision/interference checks.
7. Implement simulated controller/program execution.
8. Load manufacturer-specific configuration as data, not hard-coded architecture.
9. Only then create physical hardware adapters.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/17-robotics-simulation/run.sh
```

## Evidence To Preserve

- machine schema/version
- kinematics tests
- 3D/motion tests
- collision tests
- simulated program execution logs
- manufacturer-config provenance

## Common Failures And Workarounds

- **IK has multiple/no solutions:** Expose solution constraints and failure state explicitly rather than choosing silently.
- **Simulation and real geometry differ:** Treat manufacturer/config calibration as versioned data and block physical execution until reconciled.
- **Collision model too coarse:** Increase geometry fidelity before physical use; do not bypass collision checks.
- **Hardware command requested before simulator PASS:** Reject the operation until equivalent simulation is verified.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/17-robotics-simulation-fallback.md`

Procedure:

1. Stop the workflow at the failed hold point.
2. Preserve the exact command, exit code, stdout/stderr, logs, source/config identity, and environment details.
3. Open the fallback prompt.
4. Fill in its Failure Report Template with actual evidence.
5. Send the completed prompt to Coder.
6. Apply only the smallest reviewed corrective change.
7. Re-run the failed step and all downstream verification required by this README.
8. If Coder recommends changing architecture, licensing, security policy, source provenance, a frozen interface, or hold-point criteria, stop for Garrett's technical approval.

Coder is a diagnostic/escalation path, not a bypass path.

## Deviation Rule

A deviation is allowed only when the normal path cannot satisfy a defined technical requirement.

Before deviating:

1. record the reason
2. identify the affected source, recipe, interface, or hold point
3. record the proposed replacement or workaround
4. review license/provenance impact
5. run the same or stronger verification tests
6. update `Source-Dependencies.md`, `System-BOM.md`, and the applicable workflow README
7. do not silently weaken a hold point

Emergency local experiments may use temporary overrides, but temporary overrides do not become accepted SyMoNeuRaL build state until they are converted into tracked recipes/configuration.
