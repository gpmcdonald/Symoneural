# SyMoNeuRaL Software Specification

## Purpose

This document defines the software components required to build and operate SyMoNeuRaL.

It records the software selected for the system, including applications, services, runtimes, frameworks, libraries, models, tools, dependencies, and source-build tooling.

## Build Orchestration

SyMoNeuRaL uses:

- BitBake
- `devtool`
- Git

BitBake provides recipe-driven source fetching, patching, dependency handling, task execution, and build orchestration.

`devtool` is used to place recipe-managed source into a development workspace for inspection and modification.

Git tracks SyMoNeuRaL-owned source, recipes, patches, configuration, and modifications.

SyMoNeuRaL is not being defined as a Yocto distribution or image.

## Native Build Systems

The source environment supports upstream-native build systems including:

- CMake
- GNU Make
- Autoconf
- Automake
- Libtool
- GNU M4
- Ninja
- Meson
- pkgconf / pkg-config

## Compiler And Base Build Toolchain

The bootstrap host requires a working C/C++ build toolchain.

On Debian-family development hosts, `build-essential` may provide the initial compiler, linker, headers, and Make environment.

The underlying toolchain components that matter to SyMoNeuRaL include:

- GCC
- G++
- GNU Make
- binutils
- libc development headers
- linker and assembler tools

## Application Server

SyMoNeuRaL requires an application server.

The application server provides shared server-side functionality for SyMoNeuRaL applications.

Current candidate foundation:

- FastAPI for server-side API/orchestration behavior
- MCP Python SDK for MCP server/tool integration
- HTTPX for outbound async HTTP
- Pydantic for data validation and structured API models
- Starlette / ASGI stack as required by FastAPI
- Uvicorn or another selected ASGI server after evaluation

## Frontend

Current frontend candidate foundation:

- Next.js
- React
- Vercel Chatbot source as a functional starting point
- shadcn/ui
- XYFlow / React Flow
- Monaco Editor

The frontend source will be tracked as SyMoNeuRaL-owned code with upstream lineage documented.

## Runtime Candidates

### `symoneural-cli`

Preferred foundation:

- SyMoNeuRaL-owned source
- Anthropic SDKs or other permissive provider SDKs
- MCP client/tool integration

Claude Code itself is not treated as the source foundation because its source is not being classified as permissive.

### `symoneural-api`

Preferred foundation:

- FastAPI
- MCP SDK
- HTTPX
- Pydantic
- Next.js / React frontend integration

### `symoneural-web`

Preferred foundation:

- Cloudflare `workerd`
- Wrangler / Workers SDK components where needed later
- SyMoNeuRaL-owned edge integration code

### `symoneural-llm`

Preferred foundation:

- PyTorch / libtorch
- llama.cpp
- vLLM
- GGML
- Hugging Face Hub client
- TorchTune
- optional Unsloth components only after file-level license review
- llm-compressor
- stable-diffusion.cpp for diffusion runtime evaluation
- custom SyMoNeuRaL C/C++ ABI layer

### `symoneural-ravencalc`

Preferred foundation:

- NumPy
- SymPy
- SyMoNeuRaL-owned calculation/orchestration logic

### `symoneural-crypto`

Preferred foundation:

- SyMoNeuRaL-owned Stratum V2 implementation
- permissive Stratum V2 reference code/specification where useful
- vendor-specific miner APIs only after individual license review

Braiins, MicroBT, WhatsMiner, Zeus, and similar sources are not given blanket approval. Each exact repository or SDK must be reviewed separately.

### `symoneural-streamer`

Preferred foundation:

- HLS.js
- HTML5 media APIs
- Media Source Extensions
- SyMoNeuRaL-owned streaming/control logic

libVLC remains an optional weak-copyleft integration for cases where browser-native playback is insufficient.

### `symoneural-remix`

Preferred foundation:

- librespot where appropriate
- permissive audio-processing components
- SyMoNeuRaL-owned DSP and orchestration code

Any Spotify-related resource repository or service-specific component must be reviewed independently from librespot.

### `symoneural-studio`

Preferred foundation:

- SyMoNeuRaL-owned graph/pipeline runtime
- DeepSeek Harness if its selected revision remains permissively licensed
- XYFlow / React Flow for node editing
- permissive AI/model runtimes
- custom graph execution logic

ComfyUI source is not the preferred foundation because of GPL-3.0 obligations.

### `symoneural-adaptive-fabric`

Preferred foundation:

- permissive distributed/fabric components
- FreeToken candidate source
- SyMoNeuRaL-owned routing and memory-fabric logic

### `symoneural-live`

Preferred foundation:

- SyMoNeuRaL-owned live media runtime
- GStreamer
- selected codec/plugin set after license review
- NVIDIA hardware acceleration interfaces where permitted

OBS Studio source is not the preferred foundation because of GPL obligations.

### `symoneural-tune`

Preferred foundation:

- SyMoNeuRaL-owned control/telemetry source
- NVIDIA Open GPU Kernel Modules
- NVIDIA Container Toolkit
- separately licensed CUDA / cuDNN / NVML interfaces

## AI Models

Each selected model will be recorded with:

- name
- upstream source
- version
- revision
- model format
- model license
- training/use restrictions if any
- runtime
- hardware requirements

Model licenses are separate from the licenses of Hugging Face Hub, PyTorch, vLLM, or other tooling.

## Development Workflow

A source-managed dependency should normally move through:

```text
candidate source
  ↓
license review
  ↓
recipe
  ↓
SRC_URI
  ↓
pinned source revision
  ↓
devtool workspace
  ↓
tracked source changes
  ↓
patch / recipe update
  ↓
native configure and build system
  ↓
BitBake build
  ↓
verification
```

## Related Documentation

- `System-Overview.md`
- `Hardware-Specification.md`
- `System-BOM.md`
- `Functional-Specification.md`
- `Build-Transparency.md`
- `Source-Dependencies.md`

## Controlled Build Foundation Sequence

The build foundation is frozen in dependency order.

```text
CMake
Ninja
GNU Make
GNU M4
Autoconf
Automake
Libtool
pkgconf
OpenSSL
zlib
bzip2
XZ / liblzma
libffi
SQLite
libedit
ncurses
Expat
optional zstd
Controlled CPython
Meson
```

Detailed hold points are defined in:

`Build-Stages.md`

### Current Reconciled Foundation Baselines

| Component | Reconciled Baseline | Status |
|---|---:|---|
| CMake | 4.4.3 | Selected |
| Ninja | 1.13.2 | Selected |
| GNU Make | 4.4.1 | Selected / verify exact source record |
| GNU M4 | 1.4.19 | Selected / verify exact source record |
| Autoconf | 2.73 | Updated from earlier 2.72 planning value |
| Automake | 1.17 | Selected |
| Libtool | 2.5.4 | Updated from earlier 2.4.7 planning value |
| pkgconf | 3.0.x series; latest observed 3.0.5 | Final freeze pending |
| OpenSSL | 3.5.8 LTS | Selected / source checksum verification pending |
| zlib | 1.3.2 | Selected |
| bzip2 | 1.0.8 | Selected |
| XZ / liblzma | 5.8.3 | Corrected from unverified 5.8.4 planning value |
| libffi | 3.8.0 | Selected |
| SQLite | TBD | Candidate |
| libedit | TBD | Candidate |
| ncurses | TBD | Candidate |
| Expat | TBD | Candidate |
| zstd | TBD | Optional candidate |
| CPython | TBD | Selection follows dependency freeze |
| Meson | TBD | Selection follows controlled CPython |

## Controlled CPython Profile

SyMoNeuRaL distinguishes the Python interpreter used to bootstrap BitBake/devtool from the later controlled CPython runtime.

Required controlled CPython capabilities include:

- TLS and certificate verification
- hashing
- zlib/gzip
- bzip2
- LZMA/XZ
- `ctypes`
- SQLite
- sockets
- asyncio
- multiprocessing
- virtual environments
- XML parsing

The initial controlled runtime does not require:

- Tk/tkinter
- IDLE
- GNU Readline
- GDBM
- GUI development libraries

libedit is preferred for initial interactive line editing/history so GNU Readline does not introduce an unnecessary GPL dependency.

Python packaging tools such as `pip`, `setuptools`, and `wheel` are tracked separately and pinned. They do not bypass the source-provenance system.

## Runtime Namespace Source Model

A SyMoNeuRaL runtime namespace is owned integration code, not automatically a synonym for one upstream repository.

For example:

```text
symoneural-llm
    ├── SyMoNeuRaL-owned runtime code
    ├── PyTorch recipe/source
    ├── llama.cpp recipe/source
    ├── vLLM recipe/source
    └── GGML recipe/source
```

Each third-party source is tracked independently.

`devtool` is used for source trees being inspected or modified; it is not required for every transitive dependency.

The full runtime registry is defined in:

`Runtime-Registry.md`

The proposed build/environment automation is defined in:

`Automation-Blueprint.md`
