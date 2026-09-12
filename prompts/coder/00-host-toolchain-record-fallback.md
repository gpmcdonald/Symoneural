# Coder Fallback Prompt — Stage 0.0 — Host Toolchain Record

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/00-host-toolchain-record/README.md`

## Objective

Record the exact GCC/G++/binutils/glibc boundary that bootstraps the controlled build without bootstrapping a compiler.

## Prerequisites

- Debian build host available
- no toolchain mutation during capture

## Required Hold Point

Compiler/linker/libc versions, target triple, search paths, and Debian package identities are captured under a unique evidence directory.

## Evidence That Must Be Preserved

- tool versions
- target triple
- search paths
- Debian package versions
- evidence hashes

## Known Failure Classes Already Considered

- **Tool missing:** Restore/install the documented host bootstrap prerequisite before Stage 0.
- **Package source metadata unavailable:** Record installed package identity now and add source metadata when available.
- **Toolchain changes later:** Create a new Stage 0.0 identity and rerun Stage 1.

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
00-host-toolchain-record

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
