# Stage 0.0 — Host Toolchain Record

## Purpose

Record the exact GCC/G++/binutils/glibc boundary that bootstraps the controlled build without bootstrapping a compiler.

## Prerequisites

- Debian build host available
- no toolchain mutation during capture

## Hold Point

Compiler/linker/libc versions, target triple, search paths, and Debian package identities are captured under a unique evidence directory.

## Long-Hand Method

1. Run the compiler/linker/libc version commands.
2. Record target triple and GCC configure information.
3. Record include/library search paths.
4. Record installed Debian versions for gcc, g++, binutils, libc6, and libc6-dev.
5. Preserve available Debian source/package metadata.
6. Hash the evidence files.

## Script Method

`./workflows/00-host-toolchain-record/run.sh --execute`

## Evidence To Preserve

- tool versions
- target triple
- search paths
- Debian package versions
- evidence hashes

## Common Failures And Workarounds

- **Tool missing:** Restore/install the documented host bootstrap prerequisite before Stage 0.
- **Package source metadata unavailable:** Record installed package identity now and add source metadata when available.
- **Toolchain changes later:** Create a new Stage 0.0 identity and rerun Stage 1.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/00-host-toolchain-record-fallback.md`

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

A deviation must record reason, affected hold point, alternative, license/security/provenance impact, equivalent-or-stronger verification, and required documentation updates. Architecture or hold-point changes require Garrett's approval.
