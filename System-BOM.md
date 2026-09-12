# SyMoNeuRaL System BOM

## Purpose

This document defines the components required to build and operate SyMoNeuRaL.

The BOM is used to determine:

- what applications exist
- what runs on the server
- what services are required
- what runtimes are required
- what models are required
- what libraries and dependencies are required
- what build systems are required
- what storage is required
- what hardware resources are required
- what external services are required
- what source and licensing applies to each component

## License Classification

Every dependency is classified as one of:

| Classification | Typical Licenses | SyMoNeuRaL Policy |
|---|---|---|
| Permissive | MIT, BSD, Apache | Preferred foundation |
| Weak-Copyleft | LGPL | Allowed only with documented linking/modification boundary |
| Strong-Copyleft | GPL, AGPL | Restricted; deliberate architecture/license decision required |
| Proprietary | EULA, all-rights-reserved, vendor SDK | Only rights explicitly granted by vendor |

## Core Server Components

| Component | Purpose | Runtime | Native Build System | License Class | Status |
|---|---|---|---|---|---|
| Application Server | Hosts and coordinates server-side SyMoNeuRaL application functionality | TBD | TBD | TBD | Required |
| Frontend | User-facing web applications and workspaces | Next.js / React | Node-based | Permissive candidates | Required |

## Runtime BOM

| Runtime | Preferred Upstream Foundations | License Direction | Current Decision |
|---|---|---|---|
| `symoneural-cli` | Anthropic SDKs, MCP SDK, SyMoNeuRaL source | Permissive | Use SDKs, not Claude Code source |
| `symoneural-api` | FastAPI, MCP SDK, HTTPX, Pydantic, Next.js | Permissive | Preferred |
| `symoneural-web` | workerd / Workers SDK components | Permissive | Candidate |
| `symoneural-llm` | PyTorch, GGML, llama.cpp, vLLM, HF Hub, TorchTune | Mostly permissive | Preferred, audit transitive deps |
| `symoneural-ravencalc` | NumPy, SymPy | Permissive | Preferred |
| `symoneural-crypto` | Own Stratum V2 implementation + permissive reference code | Permissive | Preferred over GPL miner cores |
| `symoneural-streamer` | HLS.js + HTML5 media APIs | Permissive | Preferred over libVLC |
| `symoneural-remix` | librespot + SyMoNeuRaL DSP | Permissive candidate | Review service/resource terms |
| `symoneural-studio` | DeepSeek Harness, XYFlow, SyMoNeuRaL graph runtime | Permissive direction | Preferred over ComfyUI source |
| `symoneural-adaptive-fabric` | FreeToken candidate + SyMoNeuRaL source | Permissive candidate | Evaluate |
| `symoneural-live` | GStreamer + SyMoNeuRaL runtime | Weak-copyleft boundary | Preferred over OBS |
| `symoneural-tune` | NVIDIA open modules + Container Toolkit + vendor SDK boundary | Mixed | Keep boundaries explicit |

## Build Foundation

Initial build-foundation components include:

| Component | Role | Build System / Type | Source Status |
|---|---|---|---|
| BitBake | Recipe and task orchestration | Python | Track source |
| devtool | Recipe-managed development workspace | OpenEmbedded tooling | Track source |
| Git | Source control | Native | Required |
| CMake | Configure and generate builds | CMake/bootstrap | Required |
| GNU Make | Build execution | Native | Required |
| Autoconf | Configure generation | Autotools | Required when upstream uses it |
| Automake | Makefile generation | Autotools | Required when upstream uses it |
| Libtool | Portable library build support | Autotools | Required when upstream uses it |
| GNU M4 | Macro processor | Autotools support | Required for Autoconf |
| Ninja | Build executor | Native | Required for selected CMake/Meson builds |
| Meson | Build configuration | Python | Required when upstream uses it |
| pkgconf | Compiler/linker metadata | Meson/native | Required |
| C/C++ toolchain | Compiler, assembler, linker | Bootstrap toolchain | Required |

## Component Record

Every significant software component should record:

| Field | Description |
|---|---|
| Component | Software or system component |
| Purpose | Why SyMoNeuRaL requires it |
| License Summary | Visible legal posture |
| Allowed Modifications | What SyMoNeuRaL may legally do |
| Upstream | Canonical upstream project |
| Source | Canonical source location |
| SRC_URI | BitBake fetch URI |
| Version | Selected version |
| Revision | Exact commit, tag, or source revision |
| License | SPDX or exact upstream license |
| Copyright | Upstream copyright information |
| Recipe | BitBake recipe |
| Native Build System | CMake, Autotools, Meson, Make, etc. |
| Build Dependencies | Required build-time dependencies |
| Runtime Dependencies | Required runtime dependencies |
| Modified | Whether SyMoNeuRaL modifies the source |
| Patch Location | Location of SyMoNeuRaL changes |
| Hardware | Hardware requirements |
| Used By | Applications or services using the component |
| Status | Candidate, approved, fetched, building, verified |

## Hardware Requirements

Hardware requirements are derived from the completed BOM.

See:

`Hardware-Specification.md`

## Build Tracking

Source, license, recipe, modification, and build tracking requirements are defined in:

`Build-Transparency.md`

## Progressive Build Foundation BOM

The following build-foundation BOM is now staged rather than treated as a flat package list.

| Stage | Component | Role | Current Baseline | Hold Status |
|---|---|---|---|---|
| 0.1 | CMake | Configure/generate modern C/C++ builds | 4.4.3 | Verification pending |
| 0.2 | Ninja | Fast build executor | 1.13.2 | Verification pending |
| 0.3 | GNU Make | General build executor | 4.4.1 | Verification pending |
| 0.4 | GNU M4 | Macro processor | 1.4.19 | Verification pending |
| 0.5 | Autoconf | Generate `configure` scripts | 2.73 | Verification pending |
| 0.6 | Automake | Generate `Makefile.in` | 1.17 | Verification pending |
| 0.7 | Libtool | Shared/static library portability | 2.5.4 | Verification pending |
| 0.8 | pkgconf | Header/linker metadata resolution | final 3.0.x selection pending | Candidate |
| 0.9A | OpenSSL | TLS/crypto | 3.5.8 LTS | Source verification pending |
| 0.9B | zlib | gzip/DEFLATE support | 1.3.2 | Verification pending |
| 0.9C | bzip2 | bzip2 support | 1.0.8 | Verification pending |
| 0.9D | liblzma | LZMA/XZ support | XZ Utils 5.8.3 | File-level license verification pending |
| 0.9E | libffi | Foreign function calls / `_ctypes` | 3.8.0 | Verification pending |
| 0.9F | SQLite | `_sqlite3` and embedded state | TBD | Candidate |
| 0.9G | ncurses | Interactive line editing/history | TBD | Candidate |
| 0.9H | libedit | terminal/TUI support | TBD | Candidate |
| 0.9I | Expat | XML parser | TBD | Candidate |
| 0.9J | zstd | optional compression | TBD | Optional |
| 0.10 | CPython | Controlled Python runtime | TBD | Blocked by 0.9A–0.9I |
| 0.11 | Meson | Python-driven build configuration | TBD | Blocked by CPython |

No conceptual planning checklist changes these statuses to `Verified`. Verification requires actual build evidence.

## Runtime Build Priority BOM

| Priority | Runtime / Track | Barrier |
|---|---|---|
| 1 | `symoneural-api` mock foundation | Stage 0/1 verified |
| 1 | GPU baseline | Stage 0/1 verified |
| 1 | frontend shell | Stage 0/1 verified |
| 2 | `symoneural-llm` | GPU baseline + API contract |
| 2 | `symoneural-ravencalc` | API/Python foundation |
| 2 | `symoneural-cli` | API contract |
| 3 | base model acquisition / quantization | stable inference |
| 4 | LoRA/training | stable base-model inference |
| 5 | Streamer / Remix / Live / Crypto | stable API contracts |
| 6 | Studio | stable UI/API/jobs/events/runtime contracts |
| 7 | Robotics / Simulation | stable simulation contracts |
| 8 | late Tune optimization | measured runtime evidence |
| 9 | Adaptive Fabric | stable single-node semantics |
| 10 | Web / public edge ingress | stable local system |

Related build staging:

`Build-Stages.md`

## Runtime Namespace Registry

The runtime BOM is maintained in detail in:

`Runtime-Registry.md`

The key current architecture states are:

| Runtime | Stage | Evidence Status |
|---|---:|---|
| `symoneural-tune` | 2B / 9 | Architecture Defined |
| `symoneural-api` | 2A | Architecture Defined |
| `symoneural-llm` | 3A | Architecture Defined |
| `symoneural-ravencalc` | 3B | Architecture Defined |
| `symoneural-cli` | 3C | Architecture Defined |
| `symoneural-streamer` | 6A | Architecture Defined |
| `symoneural-remix` | 6B | Architecture Defined |
| `symoneural-live` | 6C | Architecture Defined |
| `symoneural-crypto` | 6D | Architecture Defined |
| `symoneural-studio` | 7 | Architecture Defined / Deferred |
| `symoneural-adaptive-fabric` | 10 | Architecture Defined / Deferred |
| `symoneural-web` | 11 | Architecture Defined / Deferred |

This table deliberately does not use `Frozen` or `Verified` until actual evidence exists.

## Additional Architecture Documentation

- `Automation-Blueprint.md`
