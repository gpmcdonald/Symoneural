# Stage 2B — GPU Baseline

## Purpose

Establish a known-good RTX 5070 Ti/NVIDIA baseline before any custom driver instrumentation or tuning.

## Prerequisites

- Stage 0/1 build foundation verified
- known working NVIDIA driver baseline recorded as 615.71.09
- CUDA/NVIDIA user-space licensing accepted where required

## Hold Point

`nvidia-smi`, CUDA execution, PyTorch CUDA execution, VRAM observation, and NVIDIA Container Toolkit access all pass without custom driver patches.

## Long-Hand Method

1. Record current kernel, driver, GPU PCI identity, and NVIDIA user-space versions.
2. Verify `nvidia-smi` and GPU visibility.
3. Compile/run a minimal CUDA test.
4. Build/test PyTorch CUDA visibility using the selected source/runtime path.
5. Measure baseline VRAM allocation and a simple workload.
6. Verify NVIDIA Container Toolkit can expose the GPU.
7. Record the actual architecture target supported by the selected CUDA/PyTorch stack.
8. Do not patch the driver unless a defined baseline requirement cannot be satisfied.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/05-gpu-baseline/run.sh
```

The previously discussed `TORCH_CUDA_ARCH_LIST="10.0"` is not accepted until this workflow verifies the actual toolchain target.

## Evidence To Preserve

- driver/kernel/GPU identity
- `nvidia-smi` output
- CUDA test artifact/result
- PyTorch CUDA result
- VRAM baseline
- container GPU test
- verified architecture compile target

## Common Failures And Workarounds

- **CUDA test fails while `nvidia-smi` works:** Separate driver visibility from toolkit/compiler compatibility. Verify CUDA toolkit/driver compatibility and build flags.
- **PyTorch cannot see CUDA:** Check how PyTorch was built, CUDA runtime linkage, and architecture support before changing the kernel driver.
- **Container cannot see GPU:** Check NVIDIA Container Toolkit/runtime configuration independently of native CUDA.
- **Performance is poor:** Record it as baseline evidence first. Do not start custom kernel patches until workload-level evidence exists.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/05-gpu-baseline-fallback.md`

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
