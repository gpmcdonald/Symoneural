# Coder Fallback Prompt — Stage 4 — Model Acquisition And Quantization

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/10-model-acquisition-quantization/README.md`

## Objective

Create traceable original and derived model artifacts without losing the known-good upstream identity.

## Prerequisites

- Stage 3A untouched base-model inference passed
- model storage/provenance locations defined

## Required Hold Point

Every derived model can be traced to its exact original model, license, original checksum, conversion configuration, derived checksum, and validation result.

## Evidence That Must Be Preserved

- original model manifest/checksums
- license record
- baseline outputs
- conversion command/config
- derived checksums
- validation comparison

## Known Failure Classes Already Considered

- **Original model unavailable later:** Preserve the original artifact and metadata locally; do not rely on mutable remote availability.
- **Quantized output degrades:** Compare to the recorded original baseline and change one conversion parameter at a time.
- **Tool changes format defaults:** Pin the conversion tool/version and record explicit options rather than relying on defaults.
- **Model license forbids intended use:** Reject the model or change the intended deployment; tooling license does not override model license.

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
10-model-acquisition-quantization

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
