# Coder Fallback Prompt — Stage 0.1–0.8 Build Toolchain

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/01-stage0-toolchain/README.md`

## Objective

Build and verify CMake, Ninja, GNU Make, GNU M4, Autoconf, Automake, Libtool, and pkgconf in dependency order.

## Prerequisites

- Workspace Bootstrap hold point passed
- source/license records exist for each selected tool
- recipe or archive/Git source pins are available

## Required Hold Point

All representative build-system tests pass: CMake→Ninja, raw GNU Make, M4 expansion, Autoconf/Automake generation, Libtool shared/static library tests, and pkgconf resolution.

## Evidence That Must Be Preserved

- source URI and digest/commit for each tool
- license checksum for each tool
- build logs
- version outputs
- representative test project artifacts
- PATH/tool-resolution evidence

## Known Failure Classes Already Considered

- **License checksum mismatch:** Stop. Reconfirm the selected release/source. Update the checksum only after verifying the upstream file is the expected license text.
- **Fetch failure:** Retry the same canonical source, use an approved upstream mirror only if documented, and never substitute an unrecorded version.
- **Autoconf/Automake mismatch:** Check that the controlled M4/Autoconf/Automake versions are the ones on PATH; do not silently fall back to host tools.
- **Libtool shared library failure:** Inspect linker flags, PIC settings, and libtool metadata. Keep static/shared tests separate.
- **pkgconf resolves host paths:** Fix sysroot/search-path configuration; host contamination is a hold-point failure, not a warning.
- **Version output differs:** Treat it as source/path contamination and stop until the selected binary is confirmed.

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
01-stage0-toolchain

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
