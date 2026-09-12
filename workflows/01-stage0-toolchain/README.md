# Stage 0.1–0.8 Build Toolchain

## Purpose

Build and verify CMake, Ninja, GNU Make, GNU M4, Autoconf, Automake, Libtool, and pkgconf in dependency order.

## Prerequisites

- Workspace Bootstrap hold point passed
- source/license records exist for each selected tool
- recipe or archive/Git source pins are available

## Hold Point

All representative build-system tests pass: CMake→Ninja, raw GNU Make, M4 expansion, Autoconf/Automake generation, Libtool shared/static library tests, and pkgconf resolution.

## Long-Hand Method

1. Fetch and unpack CMake from its pinned source and verify its license checksum.
2. Build CMake and run a minimal CMake project.
3. Fetch/build Ninja and verify CMake can generate a Ninja build consumed by the selected Ninja binary.
4. Fetch/build GNU Make and run a minimal Makefile project.
5. Fetch/build GNU M4 and verify nested macro expansion.
6. Fetch/build Autoconf and generate a working `configure` script from a minimal `configure.ac`.
7. Fetch/build Automake and generate a valid `Makefile.in` from `Makefile.am`.
8. Fetch/build Libtool and verify both shared and static library outputs plus a linked consumer.
9. Fetch/build pkgconf and verify `.pc` include/link flag resolution.
10. Preserve each component's version, source identity, license checksum, build log, and test output.

## Script Method

Implemented v6 preflight wrapper:

```bash
./symo-build-stage0-toolchain.sh --preflight
```

Full automated Stage 0 build execution remains blocked until the corresponding source locks and recipes are complete. The long-hand method remains authoritative.

## Evidence To Preserve

- source URI and digest/commit for each tool
- license checksum for each tool
- build logs
- version outputs
- representative test project artifacts
- PATH/tool-resolution evidence

## Common Failures And Workarounds

- **License checksum mismatch:** Stop. Reconfirm the selected release/source. Update the checksum only after verifying the upstream file is the expected license text.
- **Fetch failure:** Retry the same canonical source, use an approved upstream mirror only if documented, and never substitute an unrecorded version.
- **Autoconf/Automake mismatch:** Check that the controlled M4/Autoconf/Automake versions are the ones on PATH; do not silently fall back to host tools.
- **Libtool shared library failure:** Inspect linker flags, PIC settings, and libtool metadata. Keep static/shared tests separate.
- **pkgconf resolves host paths:** Fix sysroot/search-path configuration; host contamination is a hold-point failure, not a warning.
- **Version output differs:** Treat it as source/path contamination and stop until the selected binary is confirmed.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/01-stage0-toolchain-fallback.md`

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
