# Coder Fallback Prompt — Stage 3A — symoneural-llm

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/07-symoneural-llm/README.md`

## Objective

Bring up one verified local base model before quantization, LoRA, or training.

## Prerequisites

- Stage 0/1 verified
- Stage 2A API contract available
- Stage 2B GPU baseline passed
- model source/license process defined

## Required Hold Point

One untouched upstream model is licensed/hashed, loads, infers, streams, unloads, reloads, and reports GPU/VRAM state through the SyMoNeuRaL runtime boundary.

## Evidence That Must Be Preserved

- model source/license/checksum
- runtime/engine version
- load/unload logs
- streaming test
- VRAM measurements
- API integration test

## Known Failure Classes Already Considered

- **Model does not fit VRAM:** Choose a smaller known-good base model for bring-up. Do not jump directly to untracked quantization.
- **vLLM/llama.cpp behavior differs:** Treat them as separate runtime candidates and compare behind the same SyMoNeuRaL adapter contract.
- **Model license unclear:** Do not ingest the weights until the model license/use restrictions are recorded.
- **CUDA OOM persists after unload:** Verify process lifetime, allocator behavior, and runtime cleanup before blaming the driver.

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
07-symoneural-llm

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
