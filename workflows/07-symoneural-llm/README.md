# Stage 3A — symoneural-llm

## Purpose

Bring up one verified local base model before quantization, LoRA, or training.

## Prerequisites

- Stage 0/1 verified
- Stage 2A API contract available
- Stage 2B GPU baseline passed
- model source/license process defined

## Hold Point

One untouched upstream model is licensed/hashed, loads, infers, streams, unloads, reloads, and reports GPU/VRAM state through the SyMoNeuRaL runtime boundary.

## Long-Hand Method

1. Build/evaluate PyTorch/libtorch, GGML, llama.cpp, and vLLM as candidate foundations.
2. Create the SyMoNeuRaL-owned model adapter/runtime interface.
3. Select one upstream base model and record source/license/checksum.
4. Load it without quantization or LoRA.
5. Run deterministic smoke prompts and record outputs.
6. Stream tokens through the API contract.
7. Unload/reload and verify resource cleanup.
8. Record GPU/VRAM behavior.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/07-symoneural-llm/run.sh
```

The script must never download an unrecorded model or silently switch serving engines.

## Evidence To Preserve

- model source/license/checksum
- runtime/engine version
- load/unload logs
- streaming test
- VRAM measurements
- API integration test

## Common Failures And Workarounds

- **Model does not fit VRAM:** Choose a smaller known-good base model for bring-up. Do not jump directly to untracked quantization.
- **vLLM/llama.cpp behavior differs:** Treat them as separate runtime candidates and compare behind the same SyMoNeuRaL adapter contract.
- **Model license unclear:** Do not ingest the weights until the model license/use restrictions are recorded.
- **CUDA OOM persists after unload:** Verify process lifetime, allocator behavior, and runtime cleanup before blaming the driver.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/07-symoneural-llm-fallback.md`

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
