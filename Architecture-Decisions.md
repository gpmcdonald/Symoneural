# SyMoNeuRaL Architecture Decisions

## Purpose

This document records strategic choices that materially affect the build/rebuild path.

## ADR-001 — Current System Is A Reference, Not The New Build

Decision:

The existing running system is preserved as a reference implementation, migration/evidence source, and regression oracle.

The new system remains a first-principles rebuild.

Reason:

This captures expensive operational knowledge without silently inheriting uncontrolled build state.

## ADR-002 — Keep BitBake + devtool For Controlled Source/Build Orchestration

Decision:

Keep BitBake and `devtool` as the selected source/build orchestration foundation.

SyMoNeuRaL is not being built as a Yocto image/distribution.

Reasons:

BitBake provides one recipe model for:

- `SRC_URI`
- exact revision/archive selection
- license-file checksums
- dependency declarations
- patch application
- configure/compile/install tasks
- source-to-artifact build logs

`devtool` provides recipe-managed editable workspaces.

Git tracks owned code, recipes, patches, and modifications.

Alternatives such as Nix or a TSV/lockfile can provide strong reproducibility/provenance properties, but changing the build-control model is a strategic architecture decision and is not adopted implicitly from review feedback.

## ADR-003 — Keep Stage 0, But Make Its Purpose Explicit

Decision:

Stage 0 remains because the project intentionally wants controlled source/build tooling, not only reproducible application source.

However, Stage 0 is time-boxed and evidence-driven.

If a Stage 0 component consumes more than three times its planned effort:

1. stop
2. identify whether the requirement is source control, runtime capability, or unnecessary toolchain ownership
3. evaluate whether the component can remain a documented host-bootstrap dependency
4. do not weaken the accepted-build definition without explicit authorization

The current running system remains available as the behavioral reference while Stage 0 is completed.

## ADR-004 — Core Bring-Up Remains A Rebuild Milestone

Decision:

Do not redefine the existing running system as Stage 1 of the rebuild.

Instead:

- Stage -1 captures current-system evidence
- Stage 0/1 establishes the controlled foundation
- Stage 2/3 reaches the new Core Bring-Up
- Core Bring-Up is compared against the current-system reference metrics

This preserves the first-principles rebuild while using the existing system to avoid rediscovering known failures.

## ADR-005 — Image Runtime Namespace Remains Open

Current design:

Image generation is a capability consumed by applications.

Current-system evidence:

`image` and `sigils` operate as separate rows while sharing `symoneural-diffuse` and separate lease names.

Decision:

Do not create `symoneural-image` solely to mirror the current implementation.

Revisit the namespace when the image serving/control boundary is formally designed.

## ADR-006 — Provenance Boundary Stops At The Recorded Host Toolchain

### Decision

SyMoNeuRaL does not bootstrap GCC/binutils/glibc in the initial rebuild.

Stage 0.0 records the exact host compiler/linker/libc boundary:

- GCC / G++
- binutils (`ld`, `as`)
- glibc and development headers
- Debian package versions
- target triple
- compiler configuration/default search paths
- package/source identities available from the Debian host

### Reason

A full compiler bootstrap would materially increase effort and risk without being required by the current product scope.

The project controls build drivers and runtime sources while inheriting one fixed, recorded compiler boundary.

### Consequence

A compiler/linker/libc change creates a new build-environment identity and requires Stage 1 re-verification.

## ADR-007 — Readiness Gates Are Cross-Cutting

### Decision

Security, data/state, guard validation, and operations are recurring gates with explicit trigger points.

They are not deferred to the end merely because their workflow numbers are 90+.

Stage 12 aggregates their current evidence for commissioning.

## ADR-008 — Script Convention

### Decision

- `scripts/symo-*.sh` = orchestration / shared automation
- `workflows/<id>/run.sh` = one workflow

Top-level orchestrators call per-workflow scripts rather than duplicating workflow logic.
