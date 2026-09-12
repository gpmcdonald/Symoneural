# Coder Fallback Prompt — Stage 6C — symoneural-live

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/14-symoneural-live/README.md`

## Objective

Validate a plain software GStreamer live-media pipeline before adding NVIDIA hardware acceleration.

## Prerequisites

- API contract stable
- GStreamer core/plugins selected and license-audited
- input/output media requirements defined

## Required Hold Point

Software-only capture/decode/process/encode/output pipeline is stable before NVENC/NVDEC is enabled; hardware acceleration then passes the same functional tests.

## Evidence That Must Be Preserved

- software pipeline definition
- plugin/license manifest
- software stability test
- hardware-accelerated pipeline definition
- software vs hardware comparison
- failure logs

## Known Failure Classes Already Considered

- **Pipeline negotiation failure:** Inspect caps and element compatibility before touching CUDA/driver settings.
- **Missing plugin:** Add only the required plugin package and audit its license.
- **Hardware path fails while software path works:** Focus on NVIDIA plugin/CUDA/driver integration; preserve the software pipeline as the known-good control.
- **FFmpeg alternative needed:** Treat FFmpeg/Rust-FFmpeg as a separate audited boundary. `--disable-gpl` alone does not make the entire dependency permissive.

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
14-symoneural-live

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
