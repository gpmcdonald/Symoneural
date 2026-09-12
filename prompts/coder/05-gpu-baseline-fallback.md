# Coder Fallback Prompt — Stage 2B — GPU Baseline

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/05-gpu-baseline/README.md`

## Objective

Establish a known-good RTX 5070 Ti/NVIDIA baseline before any custom driver instrumentation or tuning.

## Prerequisites

- Stage 0/1 build foundation verified
- known working NVIDIA driver baseline recorded as 615.71.09
- CUDA/NVIDIA user-space licensing accepted where required

## Required Hold Point

`nvidia-smi`, CUDA execution, PyTorch CUDA execution, VRAM observation, and NVIDIA Container Toolkit access all pass without custom driver patches.

## Evidence That Must Be Preserved

- driver/kernel/GPU identity
- `nvidia-smi` output
- CUDA test artifact/result
- PyTorch CUDA result
- VRAM baseline
- container GPU test
- verified architecture compile target

## Known Failure Classes Already Considered

- **CUDA test fails while `nvidia-smi` works:** Separate driver visibility from toolkit/compiler compatibility. Verify CUDA toolkit/driver compatibility and build flags.
- **PyTorch cannot see CUDA:** Check how PyTorch was built, CUDA runtime linkage, and architecture support before changing the kernel driver.
- **Container cannot see GPU:** Check NVIDIA Container Toolkit/runtime configuration independently of native CUDA.
- **Performance is poor:** Record it as baseline evidence first. Do not start custom kernel patches until workload-level evidence exists.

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
05-gpu-baseline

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
