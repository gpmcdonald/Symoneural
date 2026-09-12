# SyMoNeuRaL Build Transparency

## Purpose

This document defines how SyMoNeuRaL software sources, licenses, modifications, recipes, dependencies, and resulting builds are tracked.

The objective is to make it possible to determine:

- what software was used
- where the software came from
- which version or revision was used
- what license applies
- what SyMoNeuRaL changed
- why it was changed
- how it was configured
- how it was compiled
- what dependencies were involved
- which source and build configuration produced a resulting artifact

## Build Model

SyMoNeuRaL uses BitBake recipes and `devtool` to control source acquisition and development.

SyMoNeuRaL is not being defined as a Yocto distribution or image.

BitBake is used as the recipe and task engine.

`devtool` is used to work directly with recipe-managed source.

Upstream source is fetched through recipe-defined `SRC_URI` values and pinned to a controlled revision through `SRCREV`, a release archive checksum, or another exact source reference.

After source is available in the development workspace, SyMoNeuRaL changes are made against that source and tracked in Git.

The source is then configured and built with the upstream project's appropriate native build system, such as CMake, GNU Make, Autotools, Meson, or Ninja.

## Source Build Policy

SyMoNeuRaL is built from tracked source wherever practical.

Third-party software incorporated into the system must have its source, version, revision, license, build configuration, dependencies, and SyMoNeuRaL modifications tracked.

Undocumented modifications to installed software are not considered part of the controlled SyMoNeuRaL build.

## License-First Acceptance

A dependency should not become an accepted SyMoNeuRaL component until:

```text
source identified
    ↓
license verified
    ↓
allowed modifications verified
    ↓
license decision recorded
    ↓
exact revision pinned
    ↓
recipe created
    ↓
devtool work begins
```

## License Classifications

SyMoNeuRaL uses four high-level classifications:

### Permissive

Examples:

- MIT
- BSD
- Apache

Policy:

Preferred foundation for SyMoNeuRaL-owned runtimes.

### Weak-Copyleft

Example:

- LGPL

Policy:

Allowed only when a documented linking/modification boundary is understood and accepted.

### Strong-Copyleft

Examples:

- GPL
- AGPL

Policy:

Restricted. Requires a deliberate architecture and licensing decision before becoming part of a SyMoNeuRaL runtime.

### Proprietary

Examples:

- vendor EULAs
- all-rights-reserved source
- proprietary SDKs

Policy:

Only rights explicitly granted by the vendor may be exercised.

## Allowed Modifications Record

Each dependency record should explicitly state:

- source modification allowed
- private modification allowed
- commercial modification allowed
- patch and rebuild allowed
- forking allowed
- static linking allowed or restricted
- dynamic linking allowed or restricted
- wrapper / adapter code allowed
- derivative works allowed or restricted
- redistribution requirements
- source-disclosure requirements
- attribution requirements
- patent terms
- trademark restrictions
- network-use obligations

## Build Foundation

Expected build tooling includes:

- BitBake
- `devtool`
- Git
- CMake
- GNU Make
- GCC and G++
- binutils
- Autoconf
- Automake
- Libtool
- GNU M4
- Ninja
- Meson
- pkgconf or compatible `pkg-config`
- Python 3
- Perl
- patch and diff tools
- archive and compression utilities

On a Debian-family bootstrap host, `build-essential` may provide the initial compiler, linker, headers, and Make environment.

`build-essential` is a distribution package group and is not treated as an upstream source project in the source ledger.

## Recipe Requirements

Each source-managed dependency should have a recipe that records, as applicable:

- component name
- purpose
- canonical upstream project
- `SRC_URI`
- exact `SRCREV`, tag, or release archive
- source checksums
- license identifier
- license-file checksum
- native build system
- build dependencies
- runtime dependencies
- configuration options
- patches
- install behavior
- output artifacts

## Controlled Development Flow

```text
Select upstream component
        ↓
record canonical source
        ↓
verify license
        ↓
verify allowed modifications
        ↓
approve or reject
        ↓
create / update BitBake recipe
        ↓
set SRC_URI
        ↓
pin SRCREV or exact release source
        ↓
BitBake fetch / unpack / patch
        ↓
devtool workspace
        ↓
modify source for SyMoNeuRaL
        ↓
Git commit
        ↓
capture patches / recipe changes
        ↓
configure with native build system
        ↓
CMake / Autotools / Meson / Make / Ninja
        ↓
BitBake compile / install tasks
        ↓
test
        ↓
verify
        ↓
record resulting artifact
```

## Frontend Dependency Tracking

Node/JavaScript dependencies are tracked through the SyMoNeuRaL frontend source and its lockfile.

A package lockfile is not treated as a standalone upstream source repository.

The frontend recipe must preserve enough dependency information to reproduce the selected dependency graph.

Direct dependencies that materially affect licensing, architecture, or runtime behavior should also be listed individually in the System BOM and Source Dependencies ledger.

## Copyleft Boundary Rule

SyMoNeuRaL does not assume that process separation, IPC, REST, WebSockets, dynamic linking, or wrapper code automatically removes license obligations.

Where a weak- or strong-copyleft component is used, the boundary must be reviewed and documented based on the actual license and integration method.

## Proprietary SDK Boundary

Proprietary SDKs such as NVIDIA CUDA, cuDNN, NVML, or other vendor components are tracked separately from open-source dependencies.

Their allowed use, modification, redistribution, and packaging are governed by the applicable vendor terms.

## Build Reproducibility

The build environment should retain sufficient information to reproduce a SyMoNeuRaL software artifact.

This includes:

- source revision
- recipe
- `SRC_URI`
- patches
- configuration
- dependency versions
- native build-system options
- compiler options
- toolchain information
- resulting package or artifact

## System BOM Integration

`System-BOM.md` records the components used by SyMoNeuRaL.

`Source-Dependencies.md` records candidate and accepted upstream source locations.

`Build-Transparency.md` defines how those components are sourced, licensed, modified, built, and tracked.

## Functional Separation

Build transparency describes how SyMoNeuRaL is produced.

It does not define the runtime behavior of the finished system.

Runtime behavior is defined in:

`Functional-Specification.md`

## Progressive Staging And Hold Points

Build transparency includes dependency barriers and stage state.

The authoritative build/staging document is:

`Build-Stages.md`

A component state may be:

```text
Candidate
Selected
Source Verified
License Verified
Allowed Modifications Verified
Recipe Created
Fetched
Unpacked
Workspace Ready
Built
Tested
Integration Verified
Frozen
```

A planning document showing a checkmark does not advance the state by itself.

Actual evidence must exist.

## Source Pinning: Git Versus Release Archives

SyMoNeuRaL may use either:

### Git Pin

```bitbake
SRC_URI = "git://UPSTREAM;protocol=https;nobranch=1"
SRCREV = "<EXACT-COMMIT>"
```

Use when the exact source commit is the desired authority.

### Release Archive Pin

```bitbake
SRC_URI = "https://UPSTREAM/project-${PV}.tar.gz"
SRC_URI[sha256sum] = "<UPSTREAM-VERIFIED-SHA256>"
```

Use when upstream publishes a canonical immutable release archive with a strong checksum/signature.

Neither method is inherently more reproducible than the other when correctly pinned.

## Host Bootstrap Versus Controlled Runtime

The initial Debian host may provide enough Python and build tooling to run BitBake and `devtool`.

Those bootstrap tools do not automatically become accepted SyMoNeuRaL runtime dependencies.

The controlled toolchain is source-pinned and verified independently.

## Controlled CPython Dependency Gate

Before controlled CPython is accepted, its native dependencies are individually tracked.

Initial required dependency set:

- OpenSSL
- zlib
- bzip2
- XZ / liblzma
- libffi
- SQLite
- libedit
- ncurses
- Expat

Optional initial dependency:

- zstd

GNU Readline and GDBM are not initial requirements.

## Python Package Provenance

`pip`, `setuptools`, `wheel`, and later Python libraries are tracked dependencies.

A production build must not depend on floating package acquisition.

Uncontrolled commands such as:

```text
pip install latest-package
```

do not satisfy SyMoNeuRaL provenance requirements.

## Model Provenance Lock

Model-derived artifacts are treated like build outputs.

For quantization, conversion, fine-tuning, and LoRA, retain:

- original source/model identity
- original checksum
- model license
- conversion/training configuration
- dataset identity
- runtime versions
- resulting checksum
- evaluation result

This permits regression analysis if model output changes after transformation.

## Defensive Isolation Gates

### Media

Software GStreamer pipelines are validated before NVENC/NVDEC integration.

### GPU Tuning

Telemetry may exist early.

Custom kernel/driver optimization is deferred until measured workload evidence exists.

### Public Ingress

Cloudflare/public edge integration is deferred until the local application/API/authentication/routing stack is stable.

## Automation Evidence Rule

Automation may execute the source/build process, but it does not change the evidence standard.

A helper script may only advance a component to `Built`, `Tested`, or `Integration Verified` when it emits or preserves evidence for the applicable source, recipe, build, test, and artifact identity.

The planned helper-script structure is documented in:

`Automation-Blueprint.md`

### No Blanket License Ban

The controlled build environment does not use a blanket incompatible-license rule as a substitute for component review.

SyMoNeuRaL intentionally permits deliberate use of permissive, weak-copyleft, strong-copyleft, and proprietary components when the architecture and obligations have been reviewed.

License acceptance is recorded component-by-component.

### Runtime Versus Dependency Source

Owned runtime namespaces and third-party upstream projects are separate provenance records.

A `devtool` workspace entry is never used as proof that an entire runtime dependency graph has been audited.

## Additional Architecture Documentation

- `Runtime-Registry.md`

## Workflow README Evidence Requirement

Each major workflow has a dedicated README under `workflows/`.

The README is part of the build-control record.

For every workflow, it must document:

- manual procedure
- automation procedure
- hold point
- evidence
- failure handling
- deviation handling

A workaround that bypasses a failed test is not an accepted workaround.

A workaround is acceptable only when it restores equivalent or stronger verification and is recorded as a deviation where appropriate.

## Coder Escalation Evidence

If a workflow reaches the Coder fallback path, preserve:

- failing command
- exit code
- stdout/stderr
- build/test log
- source identity
- recipe identity
- environment
- workarounds already attempted
- Coder diagnosis
- proposed change
- applied patch/configuration change
- re-verification evidence

The Coder prompt itself becomes part of the diagnostic record when it materially changes the controlled build path.

## Why BitBake And devtool

The build-control choice is intentional.

BitBake is used because SyMoNeuRaL wants one authoritative recipe model that records:

- source URI
- exact revision/archive
- license-file checksum
- build/runtime dependencies
- patches
- configure/compile/install behavior
- source-to-artifact task evidence

`devtool` provides editable workspaces tied back to those recipes.

The project is not using BitBake because it needs a Yocto image.

Alternative approaches such as Nix or a lockfile/TSV can provide strong reproducibility properties, but replacing the selected build-control model requires an explicit architecture decision rather than an implicit tooling change.

See:

`Architecture-Decisions.md`
