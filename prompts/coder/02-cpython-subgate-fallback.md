# Coder Fallback Prompt — Stage 0.9–0.11 Controlled CPython Sub-Gate

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/02-cpython-subgate/README.md`

## Objective

Build CPython's native dependencies first, then the controlled CPython runtime, then Meson.

## Prerequisites

- Stage 0.1–0.8 Toolchain hold point passed
- selected native dependency records exist
- host Python is treated only as bootstrap tooling

## Required Hold Point

Controlled CPython imports all required native modules, passes TLS/ctypes/SQLite/native-extension tests, rebuilds reproducibly, and then successfully runs Meson.

## Evidence That Must Be Preserved

- dependency source/digests
- dependency license checksums
- CPython configure output
- module import results
- TLS test output
- ctypes test output
- SQLite test database/result
- native extension artifact/import result
- Meson integration output

## Known Failure Classes Already Considered

- **`_ssl` missing:** Check OpenSSL headers/libs and CPython configure detection. Verify no host OpenSSL was accidentally preferred.
- **`_ctypes` missing:** Check libffi headers, pkg-config metadata, architecture support, and linker paths.
- **`_lzma`/`bz2`/`zlib` missing:** Verify the corresponding controlled library was present during CPython configure and rebuild from a clean CPython workdir.
- **SQLite module builds but fails at runtime:** Check runtime library search paths and version mismatch between headers and loaded library.
- **Interactive shell has no line editing:** Verify libedit integration. Do not pull GNU Readline automatically.
- **Meson runs under host Python:** Correct shebang/PATH/interpreter selection and rerun the integration test.
- **Python package install reaches public indexes unexpectedly:** Stop and pin the package/artifact in the controlled dependency ledger.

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
02-cpython-subgate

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
