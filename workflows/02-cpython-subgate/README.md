# Stage 0.9–0.11 Controlled CPython Sub-Gate

## Purpose

Build CPython's native dependencies first, then the controlled CPython runtime, then Meson.

## Prerequisites

- Stage 0.1–0.8 Toolchain hold point passed
- selected native dependency records exist
- host Python is treated only as bootstrap tooling

## Hold Point

Controlled CPython imports all required native modules, passes TLS/ctypes/SQLite/native-extension tests, rebuilds reproducibly, and then successfully runs Meson.

## Long-Hand Method

1. Build OpenSSL and verify TLS/crypto behavior.
2. Build zlib, bzip2, and XZ/liblzma and run round-trip compression tests.
3. Build libffi and run a direct `ffi_prep_cif()` / `ffi_call()` test.
4. Build SQLite and verify transactional create/write/read/reopen behavior.
5. Build libedit, ncurses, and Expat from approved source records.
6. Build optional zstd only if a defined SyMoNeuRaL requirement needs it.
7. Build controlled CPython against the controlled dependency set.
8. Run the required import matrix: `ssl`, `hashlib`, `zlib`, `bz2`, `lzma`, `ctypes`, `sqlite3`, `asyncio`, `socket`, `multiprocessing`, `venv`, and XML parsing.
9. Perform a real TLS handshake/certificate verification.
10. Load and call a controlled C library using `ctypes`.
11. Build and import a native Python extension against the controlled headers.
12. Build Meson under the controlled CPython and verify Meson→pkgconf→Ninja→compiler integration.

## Script Method

Implemented v6 preflight wrapper:

```bash
./symo-build-cpython-subgate.sh --preflight
```

It refuses to claim the CPython sub-gate passed while source locks/recipes are incomplete. Host OpenSSL/libffi/SQLite fallbacks do not satisfy the hold point.

## Evidence To Preserve

- dependency source/digests
- dependency license checksums
- CPython configure output
- module import results
- TLS test output
- ctypes test output
- SQLite test database/result
- native extension artifact/import result
- Meson integration output

## Common Failures And Workarounds

- **`_ssl` missing:** Check OpenSSL headers/libs and CPython configure detection. Verify no host OpenSSL was accidentally preferred.
- **`_ctypes` missing:** Check libffi headers, pkg-config metadata, architecture support, and linker paths.
- **`_lzma`/`bz2`/`zlib` missing:** Verify the corresponding controlled library was present during CPython configure and rebuild from a clean CPython workdir.
- **SQLite module builds but fails at runtime:** Check runtime library search paths and version mismatch between headers and loaded library.
- **Interactive shell has no line editing:** Verify libedit integration. Do not pull GNU Readline automatically.
- **Meson runs under host Python:** Correct shebang/PATH/interpreter selection and rerun the integration test.
- **Python package install reaches public indexes unexpectedly:** Stop and pin the package/artifact in the controlled dependency ledger.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/02-cpython-subgate-fallback.md`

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
