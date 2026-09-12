# SyMoNeuRaL Source Dependencies

## Purpose

This document is the working source ledger for software that may be pulled into the SyMoNeuRaL build.

It records canonical upstream projects, license posture, allowed modification posture, and candidate BitBake `SRC_URI` values so recipes can be created and source can be brought into a `devtool` workspace.

A source entry is not automatically an approved SyMoNeuRaL dependency.

Before acceptance, the exact revision, license, license files, build requirements, and reason for inclusion must be verified and recorded in the System BOM.

Acquisition is not per-component. Every source listed here enters the build
through a `meta-symoneural` recipe, fetched by BitBake into
`~/ai-platform/downloads` on the reference machine. See `Acquisition-Policy.md`.

## Why Each Runtime Pulls What It Pulls

An upstream is a dependency of a runtime. It is never the runtime.

```text
llama.cpp
vLLM                    dependencies /
PyTorch      ────────►  capabilities   ────────►  symoneural-llm
                                                  (SyMoNeuRaL-owned)
```

not `llama.cpp = symoneural-llm`. The same principle applies to every row below:
the named upstreams are what the owned runtime is built *on*, not what it *is*.

| SyMoNeuRaL runtime | Primary upstream sources | Benefit to SyMoNeuRaL |
|---|---|---|
| `symoneural-cli` | MCP Python SDK; provider SDKs as individually approved | Standardized tool/model/API connectivity for the owned CLI without embedding proprietary vendor tooling |
| `symoneural-api` | FastAPI, Pydantic, HTTPX, MCP SDK, Starlette/ASGI server | The central request router, schema validation, streaming, tools/MCP, jobs/events, health and capability contracts |
| `symoneural-web` | Cloudflare `workerd`; selected Workers tooling later | A programmable public/edge ingress layer while the local platform stays independent of any one edge provider |
| `symoneural-llm` | PyTorch/libtorch, GGML, llama.cpp, vLLM, Hugging Face Hub, llm-compressor | Local GPU model loading, inference, streaming, quantization and multiple backends behind one owned adapter |
| `symoneural-ravencalc` | NumPy, SymPy | Deterministic numerical, symbolic, calculus and engineering computation, independent of probabilistic LLM output |
| `symoneural-crypto` | Stratum V2 specification/reference implementation; vendor SDKs later if approved | An owned generic mining protocol and control layer before any miner-specific dependency is introduced |
| `symoneural-streamer` | HLS.js; browser HTML5 Media/MSE APIs | Browser-native HLS/IPTV playback without making libVLC a core dependency |
| `symoneural-remix` | librespot plus selected permissive audio/DSP libraries | Audio acquisition, processing and service integration with generic DSP kept owned and separable |
| `symoneural-studio` | Next.js, React, XYFlow, shadcn/ui, Monaco, MCP, DeepSeek Harness candidate | The visual node/agent/workflow environment without GPL ComfyUI as the proprietary execution core |
| `symoneural-adaptive-fabric` | Owned routing plus evaluated permissive distributed components | Future multi-node routing, state coordination and failover, after single-node semantics are proven |
| `symoneural-live` | GStreamer core/plugins; selected codecs; NVENC/NVDEC later | Capture, processing, encoding and live routing on a software-first testable pipeline rather than an embedded OBS |
| `symoneural-tune` | NVIDIA open GPU kernel modules, NVIDIA Container Toolkit, NVML/CUDA user-space SDKs | GPU discovery, telemetry, containers and later measured tuning, while retaining a stock-driver baseline |

## Candidate Record Template

```md
## COMPONENT-NAME

### License Summary

SPDX License:

`TBD`

License Type:

`Permissive / Weak-Copyleft / Strong-Copyleft / Proprietary`

Commercial Use:

`TBD`

Modification Allowed:

`TBD`

Redistribution Allowed:

`TBD`

Source Disclosure Required:

`TBD`

Network Use Obligations:

`TBD`

Patent Terms:

`TBD`

SyMoNeuRaL License Decision:

`Pending / Approved / Restricted / Rejected`

### Allowed Modifications

Source Modification:

`Allowed / Restricted / Prohibited / Verify`

Private Modification:

`Allowed / Restricted / Prohibited / Verify`

Commercial Modification:

`Allowed / Restricted / Prohibited / Verify`

Patch And Rebuild:

`Allowed / Restricted / Prohibited / Verify`

Forking:

`Allowed / Restricted / Prohibited / Verify`

Static Linking:

`Allowed / Restricted / Prohibited / Verify`

Dynamic Linking:

`Allowed / Restricted / Prohibited / Verify`

Wrapper / Adapter Code:

`Allowed / Restricted / Prohibited / Verify`

Derivative Works:

`Allowed / Restricted / Prohibited / Verify`

Required Conditions:

`TBD`

SyMoNeuRaL Modification Decision:

`Unmodified / Configuration Only / Wrapper Only / Patch Allowed / Fork Allowed / Restricted`

### Purpose

Why SyMoNeuRaL needs this component.

### Upstream

Project:

`PROJECT-NAME`

Canonical source:

`UPSTREAM-URL`

Candidate BitBake source:

```bitbake
SRC_URI = "git://UPSTREAM-REPOSITORY;protocol=https;branch=BRANCH"
```

### Source Revision

Selected Version:

`TBD`

Selected Revision:

`TBD`

BitBake source revision:

```bitbake
SRCREV = "<EXACT-COMMIT>"
```

Source Status:

`Candidate / Verified / Pinned`

### License Details

Upstream License File:

`TBD`

Copyright Holder:

`TBD`

BitBake license declaration:

```bitbake
LICENSE = "TBD"
LIC_FILES_CHKSUM = "file://LICENSE;md5=<CHECKSUM>"
```

License Notes:

`TBD`

### Native Build System

Build System:

`CMake / Autotools / GNU Make / Meson / Ninja / Python / Node / Rust / Custom`

### Build Dependencies

`TBD`

### Runtime Dependencies

`TBD`

### SyMoNeuRaL Use

Describe exactly what SyMoNeuRaL uses from this project and why it is required.

### SyMoNeuRaL Changes

Planned Changes:

`TBD`

Patch Location:

`TBD`

Source Workspace:

`TBD`

### BitBake Recipe

Recipe:

`TBD`

Recipe Location:

`TBD`

### Hardware Requirements

CPU:

`TBD`

RAM:

`TBD`

GPU:

`TBD`

PCIe / Device Requirements:

`TBD`

### Used By

Applications:

`TBD`

Services:

`TBD`

Runtimes:

`TBD`

### Verification

Source Verified:

`No`

License Verified:

`No`

Allowed Modifications Verified:

`No`

Build Verified:

`No`

Runtime Verified:

`No`

SyMoNeuRaL Integration Verified:

`No`

### Status

`Candidate`
```

## Current Dependency Direction

### Preferred Permissive Foundations

Current preferred candidate families include:

- Next.js
- React
- Vercel Chatbot
- shadcn/ui
- XYFlow / React Flow
- Monaco Editor
- FastAPI
- MCP SDK
- HTTPX
- Pydantic
- PyTorch / libtorch
- GGML
- llama.cpp
- vLLM
- Hugging Face Hub
- TorchTune
- llm-compressor
- stable-diffusion.cpp
- NumPy
- SymPy
- librespot
- HLS.js
- permissive Stratum V2 reference components
- DeepSeek Harness, subject to selected-revision verification
- FreeToken candidate source
- NVIDIA Container Toolkit
- NVIDIA Open GPU Kernel Modules, with file/module-level license tracking

### Weak-Copyleft Candidates

- GStreamer
- selected GStreamer plugins
- libVLC if required

Each must have its exact selected component and license verified.

### Strong-Copyleft Restricted Candidates

- OBS Studio / libobs
- ComfyUI
- GPL-covered mining-control software
- AGPL-covered packages or subdirectories

These are not preferred foundations for SyMoNeuRaL-owned proprietary runtimes.

### Proprietary / Vendor-Controlled Dependencies

- CUDA Toolkit
- cuDNN
- NVML
- TensorRT
- other NVIDIA SDK components
- vendor-specific miner SDKs or APIs where source/license terms are restrictive

These must be tracked as separately licensed dependencies.

## Runtime-Specific Source Direction

### `symoneural-cli`

Preferred:

- SyMoNeuRaL-owned source
- permissive Anthropic SDKs or other provider SDKs
- MCP SDK

Restricted:

- Claude Code source itself if the selected source remains all-rights-reserved or otherwise non-permissive

### `symoneural-api`

Preferred:

- FastAPI
- MCP SDK
- HTTPX
- Pydantic
- Next.js
- React
- Vercel Chatbot lineage
- shadcn/ui

### `symoneural-web`

Preferred:

- Cloudflare `workerd`
- Workers SDK / Wrangler components where needed later

### `symoneural-llm`

Preferred:

- PyTorch / libtorch
- GGML
- llama.cpp
- vLLM
- Hugging Face Hub
- TorchTune
- llm-compressor
- stable-diffusion.cpp
- SyMoNeuRaL-owned C/C++ ABI layer

Conditional:

- Unsloth only after exact file-level license review because the repository may contain mixed-license areas

### `symoneural-ravencalc`

Preferred:

- NumPy
- SymPy

### `symoneural-crypto`

Preferred:

- SyMoNeuRaL-owned Stratum V2 implementation
- permissive Stratum V2 reference code/specification

Pending exact-source review:

- Braiins components
- MicroBT / WhatsMiner SDKs or APIs
- any Zeus-named mining source

### `symoneural-streamer`

Preferred:

- HLS.js
- browser HTML5 media APIs
- Media Source Extensions

Conditional:

- libVLC only where browser-native playback is insufficient

### `symoneural-remix`

Preferred:

- librespot where appropriate
- permissive audio/DSP components

Pending:

- any service-specific Spotify resource repository or separately licensed media component

### `symoneural-studio`

Preferred:

- SyMoNeuRaL-owned graph/runtime source
- XYFlow / React Flow
- DeepSeek Harness if selected revision is permissively licensed
- permissive AI/model runtimes

Restricted:

- ComfyUI source as the proprietary runtime foundation

### `symoneural-adaptive-fabric`

Preferred:

- FreeToken candidate source
- SyMoNeuRaL-owned routing/fabric logic

### `symoneural-live`

Preferred:

- SyMoNeuRaL-owned live runtime
- GStreamer
- selected codecs/plugins after individual review

Restricted:

- OBS Studio / libobs as embedded source foundation

### `symoneural-tune`

Preferred:

- SyMoNeuRaL-owned tuning/telemetry source
- NVIDIA Open GPU Kernel Modules
- NVIDIA Container Toolkit

Proprietary boundary:

- CUDA
- cuDNN
- NVML
- TensorRT
- other NVIDIA user-space SDK components

## Source Acceptance Rule

No candidate moves to approved status until:

1. canonical upstream is confirmed
2. exact license is confirmed
3. allowed modification posture is confirmed
4. exact source revision is pinned
5. BitBake recipe is created
6. `SRC_URI` and `SRCREV` are recorded
7. source is fetched into the controlled workspace
8. license checksum is recorded
9. build dependencies are identified
10. runtime dependencies are identified

## Stage 0 Build-Foundation Source Records

The following records capture the build-foundation selections and corrections discussed after the previous documentation package.

Values marked `Verification Pending` are not considered frozen merely because they appeared in planning text.

### CMake

License Summary:

- Classification: Permissive
- License: BSD-style / BSD-3-Clause-compatible project license
- Commercial use: Allowed
- Modification: Allowed
- Redistribution: Allowed with required notices

Source:

```text
Project: CMake
Canonical upstream: https://gitlab.kitware.com/cmake/cmake
Official GitHub mirror: https://github.com/Kitware/CMake
Selected release: 4.4.3
Selected commit from current record:
af7ecc8c294d153b0120813776e1fa11c5bfe4a1
License file: LICENSE.rst
```

Candidate Git recipe source:

```bitbake
SRC_URI = "git://gitlab.kitware.com/cmake/cmake.git;protocol=https;nobranch=1"
SRCREV = "af7ecc8c294d153b0120813776e1fa11c5bfe4a1"
PV = "4.4.3"
S = "${WORKDIR}/git"
```

Status:

`Selected — local fetch/build verification pending`

### Ninja

License Summary:

- Classification: Permissive
- SPDX: Apache-2.0
- Commercial use: Allowed
- Modification: Allowed
- Redistribution: Allowed under Apache-2.0 conditions
- Source disclosure: Not required

Source:

```text
Project: Ninja
Canonical upstream: https://github.com/ninja-build/ninja
Selected release: v1.13.2
Selected commit:
3441b633c2fe2c494e958780ba0f4227b1327634
License file: COPYING
```

Candidate Git recipe source:

```bitbake
SRC_URI = "git://github.com/ninja-build/ninja.git;protocol=https;nobranch=1"
SRCREV = "3441b633c2fe2c494e958780ba0f4227b1327634"
PV = "1.13.2"
S = "${WORKDIR}/git"
```

Status:

`Selected — local license checksum and build verification pending`

### GNU Make

Selected stable baseline:

`4.4.1`

Canonical upstream:

`https://ftp.gnu.org/gnu/make/`

Planning notes included commit:

`ddb6c507c9162dbfb1683be8356d773c3328e353`

That commit value remains `Verification Pending` until confirmed against canonical source history.

Status:

`Selected release — exact Git provenance record pending`

### GNU M4

Selected stable baseline:

`1.4.19`

Canonical upstream:

`https://ftp.gnu.org/gnu/m4/`

Planning notes included commit:

`610996841267814b732fb0bc2764cb058d83967d`

That commit value remains `Verification Pending`.

Status:

`Selected release — exact source record pending`

### GNU Autoconf

Earlier planning value:

`2.72`

Reconciled current stable:

`2.73`

Canonical upstream:

`https://ftp.gnu.org/gnu/autoconf/`

License classification:

`Strong-Copyleft Tool With Autoconf Exception`

Do not carry the earlier 2.72 commit pin forward without re-evaluating the current 2.73 source.

Status:

`Selection updated to 2.73 — exact source/checksum/license record pending`

### GNU Automake

Selected stable baseline:

`1.17`

Canonical upstream:

`https://ftp.gnu.org/gnu/automake/`

Planning notes included commit:

`6e12e752945d812b1d3ef6731bfad9c922cb7da4`

That commit value remains `Verification Pending`.

Status:

`Selected release — exact source record pending`

### GNU Libtool

Earlier planning value:

`2.4.7`

Reconciled stable baseline:

`2.5.4`

Canonical upstream:

`https://ftp.gnu.org/gnu/libtool/`

A later 2.6.1 beta exists and is not the default stable foundation.

Status:

`Selection updated to 2.5.4 — exact source/checksum/license mapping pending`

### pkgconf

Earlier planning value:

`2.3.0`

Current upstream releases observed:

`3.0.x`, including `3.0.5`

Canonical upstream:

`https://github.com/pkgconf/pkgconf`

The final SyMoNeuRaL selected release is still pending compatibility verification.

Status:

`Candidate — final 3.0.x freeze pending`

### OpenSSL

License Summary:

- Classification: Permissive
- SPDX: Apache-2.0

Selected series:

`3.5 LTS`

Selected current release discussed:

`3.5.8`

Canonical source:

`https://openssl-library.org/source/`

The simulated commit SHA used in planning text is explicitly rejected as a source pin.

Required before freeze:

- canonical archive
- upstream SHA-256
- upstream signature where used
- `LICENSE.txt` checksum
- build/test evidence

Status:

`Selected release — provenance verification pending`

### zlib

License Summary:

- Classification: Permissive
- SPDX: Zlib

Selected release:

`1.3.2`

Canonical project:

`https://zlib.net/`

Release SHA-256:

`bb329a0a2cd0274d05519d61c667c062e06990d72e125ee2dfa8de64f0119d16`

Candidate archive recipe:

```bitbake
SRC_URI = "https://zlib.net/zlib-${PV}.tar.gz"
SRC_URI[sha256sum] = "bb329a0a2cd0274d05519d61c667c062e06990d72e125ee2dfa8de64f0119d16"
PV = "1.3.2"
S = "${WORKDIR}/zlib-${PV}"
```

Status:

`Selected — local license checksum/build verification pending`

### bzip2 / libbzip2

License Summary:

- Classification: Permissive
- License: bzip2 BSD-style license
- SPDX expression must be verified for the selected recipe metadata

Selected release:

`1.0.8`

Canonical source:

`https://sourceware.org/bzip2/`

Release SHA-256:

`ab5a03176ee106d3f0fa90e381da478ddae405918153cca248e682cd0c4a2269`

Candidate archive recipe:

```bitbake
SRC_URI = "https://sourceware.org/pub/bzip2/bzip2-${PV}.tar.gz"
SRC_URI[sha256sum] = "ab5a03176ee106d3f0fa90e381da478ddae405918153cca248e682cd0c4a2269"
PV = "1.0.8"
S = "${WORKDIR}/bzip2-${PV}"
```

Status:

`Selected — local license checksum/build verification pending`

### XZ Utils / liblzma

Earlier planning value:

`5.8.4`

Reconciled official stable release:

`5.8.3`

Canonical project:

`https://tukaani.org/xz/`

Canonical Git:

`https://github.com/tukaani-project/xz`

License classification:

`Multi-License — exact file/package mapping required`

SyMoNeuRaL requirement:

`liblzma` for CPython `_lzma` and archive handling.

Do not use a blanket Public Domain recipe declaration for the entire XZ source tree without confirming the selected files and installed package contents.

Status:

`Selected stable series — exact artifact/checksum/license map pending`

### libffi

License Summary:

- Classification: Permissive
- SPDX: MIT

Canonical repository:

`https://github.com/libffi/libffi`

Selected release:

`3.8.0`

Release archive:

`libffi-3.8.0.tar.gz`

Release SHA-256:

`7da3e2d9a171eb0a038f592ecad3ff2bb2550f3496d87b3b29ad0cf4430c0db4`

Annotated tag object:

`c5da24920ba07a30a9e45e9dba27d7917cafb57a`

Underlying source commit:

`12ffd1f9dc56fcea79d2f742f424301ae668d663`

License file:

`LICENSE`

License MD5:

`5e9a8df556846bb3d1edec0d968a2311`

Observed tag verification status:

`Unsigned`

Preferred release-archive recipe:

```bitbake
LICENSE = "MIT"
LIC_FILES_CHKSUM = "file://LICENSE;md5=5e9a8df556846bb3d1edec0d968a2311"

SRC_URI = "https://github.com/libffi/libffi/releases/download/v${PV}/libffi-${PV}.tar.gz"
SRC_URI[sha256sum] = "7da3e2d9a171eb0a038f592ecad3ff2bb2550f3496d87b3b29ad0cf4430c0db4"

PV = "3.8.0"
S = "${WORKDIR}/libffi-${PV}"
```

Optional Git source identity:

```bitbake
SRC_URI = "git://github.com/libffi/libffi.git;protocol=https;nobranch=1"
SRCREV = "12ffd1f9dc56fcea79d2f742f424301ae668d663"
```

Status:

`Selected — build/integration verification pending`

### SQLite

Purpose:

- CPython `_sqlite3`
- embedded metadata/state
- lightweight local tooling

Version:

`TBD`

Status:

`Candidate`

### libedit

Purpose:

- permissive interactive editing/history
- preferred initial alternative to GNU Readline

Version:

`TBD`

Status:

`Candidate`

### ncurses

Purpose:

- terminal/TUI support

Version:

`TBD`

Status:

`Candidate`

### Expat

Purpose:

- CPython XML parsing

Version:

`TBD`

Status:

`Candidate`

### zstd

Purpose:

- optional modern compression support

Version:

`TBD`

Status:

`Optional Candidate`

### Controlled CPython

Version:

`TBD`

Blocked by:

- OpenSSL
- zlib
- bzip2
- liblzma
- libffi
- SQLite
- libedit
- ncurses
- Expat

Required capabilities are defined in `Software-Specification.md` and `Build-Stages.md`.

Status:

`Blocked`

### Meson

Version:

`TBD`

Blocked by:

`Controlled CPython`

Status:

`Blocked`

## Stage State Rule

None of the records above are `Verified` solely because they were discussed or marked with conceptual checkboxes.

The acceptance states are evidence-driven and defined in `Build-Transparency.md`.

## Runtime Namespace Provenance Rule

The twelve `symoneural-*` runtime names are SyMoNeuRaL integration namespaces.

They are not replacement names for upstream repositories.

Each runtime may contain:

- SyMoNeuRaL-owned code
- one or more third-party source dependencies
- model/weight dependencies
- proprietary SDK boundaries
- service/API dependencies

Every third-party source keeps its own source/license record.

The runtime registry is maintained in:

`Runtime-Registry.md`

### `devtool` Source Rule

Use exact source repositories or local owned source trees.

Do not use root-domain placeholders such as:

`https://github.com`

Accepted source state does not use floating `AUTOREV`.

A frontend `package-lock.json` is part of the owning source repository and is not added as an independent `devtool` project.

## Additional Architecture Documentation

- `Automation-Blueprint.md`

## Required Verification Metadata

Every source that reaches `Source Verified` or later records:

```text
Verified By:
Verified On:
Verification Method:
Canonical Source:
Selected Artifact / Commit:
Locally Calculated SHA-256:
Upstream Signature Status:
License File:
LIC_FILES_CHKSUM:
Evidence Path:
```

Preferred verification order:

1. canonical artifact + local digest + upstream signature where available
2. canonical release/API metadata + local digest
3. trusted packaging metadata as corroboration

A digest copied only from planning text is not enough to freeze a source.
