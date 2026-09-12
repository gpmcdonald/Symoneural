# SyMoNeuRaL Runtime Registry

## Purpose

This document is the authoritative architecture/status registry for the twelve named SyMoNeuRaL runtime namespaces.

It separates four concepts that must not be conflated:

1. **Architecture Defined** — the runtime purpose, dependency direction, and hold point are documented.
2. **Source Selected** — exact upstream candidates and license posture have been selected.
3. **Built / Tested** — actual source was fetched, compiled, and tested.
4. **Integration Verified** — the runtime passed its defined SyMoNeuRaL end-to-end hold point.

A runtime is not marked built, frozen, or verified merely because its architecture was discussed.

## Status Vocabulary

```text
Architecture Defined
Source Candidate
Source Selected
Verification Pending
Built
Tested
Integration Verified
Frozen
Restricted
Deferred
```

## Runtime Summary

| Runtime | Architecture Stage | Primary Direction | License Posture | Evidence Status |
|---|---:|---|---|---|
| `symoneural-tune` | 2B early / 9 late | NVIDIA telemetry first; custom tuning later | Mixed | Architecture Defined |
| `symoneural-api` | 2A | FastAPI + Pydantic + HTTPX + MCP + ASGI | Permissive source foundation | Architecture Defined |
| Frontend shell | 2C | Next.js + React + Vercel Chatbot lineage + shadcn/ui + XYFlow + Monaco | Permissive source foundation | Architecture Defined |
| `symoneural-llm` | 3A | PyTorch/libtorch + GGML + llama.cpp + vLLM + owned adapter | Mostly permissive source; proprietary GPU boundary; model licenses separate | Architecture Defined |
| `symoneural-ravencalc` | 3B | NumPy + SymPy + owned math interface | Permissive source foundation | Architecture Defined |
| `symoneural-cli` | 3C | Provider SDKs + MCP client + SyMoNeuRaL API client | Permissive SDK foundation; provider terms separate | Architecture Defined |
| `symoneural-streamer` | 6A | HLS.js + browser media APIs + owned server/control logic | Permissive browser foundation | Architecture Defined |
| `symoneural-remix` | 6B | librespot + owned DSP/audio orchestration | Permissive source candidate; service/content terms separate | Architecture Defined |
| `symoneural-live` | 6C | GStreamer first; hardware acceleration later | Weak-copyleft boundary; plugin/codec licenses vary | Architecture Defined |
| `symoneural-crypto` | 6D | Owned Stratum V2 implementation + permissive references | Permissive direction; vendor SDKs pending | Architecture Defined |
| `symoneural-studio` | 7 | Next.js/XYFlow/MCP/agent framework + owned graph runtime | Permissive direction; GPL ComfyUI source restricted | Architecture Defined |
| `symoneural-adaptive-fabric` | 10 | Owned routing/fabric logic + candidate permissive sources | Candidate; exact source/license must be frozen | Architecture Defined / Deferred |
| `symoneural-web` | 11 | Cloudflare `workerd` / Workers components where required | Permissive source foundation; service terms separate | Architecture Defined / Deferred |

The frontend shell is listed in the table because it is a major Stage 2 track, but it is not counted as a thirteenth runtime namespace.

---

## 1. `symoneural-tune`

### Purpose

GPU/system discovery, telemetry, runtime control, and later workload-specific tuning.

### What Has Been Defined

The runtime is split into two generations.

**Early Tune — Stage 2B**

- GPU discovery
- driver/version reporting
- CUDA capability reporting
- NVML observation
- baseline telemetry
- NVIDIA Container Toolkit visibility

**Late Tune — Stage 9**

- custom open-kernel-module patches
- custom instrumentation
- scheduler experiments
- workload-specific tuning
- custom CUDA/kernel optimization

The known-good NVIDIA driver baseline currently recorded for the reference machine is:

`615.71.09`

### License / Boundary Posture

This runtime is **not** a single permissive component.

It crosses:

- NVIDIA Open GPU Kernel Modules — open source with file/module-specific MIT/GPL handling
- NVIDIA Container Toolkit — permissive source foundation
- CUDA / cuDNN / NVML / TensorRT and related user-space components — proprietary NVIDIA terms

### Correction To Planning Notes

`TORCH_CUDA_ARCH_LIST = "10.0"` appeared in a later runtime summary, but it has not been verified as the accepted compile target in the controlled build evidence.

It must **not** be treated as frozen until the actual PyTorch/CUDA toolchain and RTX 5070 Ti target architecture are verified during GPU/runtime bring-up.

### Hold Point

Do not begin late custom driver/kernel work until stable SyMoNeuRaL workloads exist and measured evidence identifies a reason to modify the known-good baseline.

### Current Status

`Architecture Defined — GPU baseline verification pending`

---

## 2. `symoneural-llm`

### Purpose

Local language-model inference, model routing, serving, and model-runtime abstraction.

### What Has Been Defined

Candidate evaluation order:

```text
PyTorch / libtorch
      ↓
GGML
      ↓
llama.cpp
      ↓
vLLM
      ↓
SyMoNeuRaL-owned model adapter
      ↓
symoneural-llm
```

Not every candidate must remain in the final runtime.

Associated source/tool candidates include:

- Hugging Face Hub
- TorchTune
- llm-compressor
- stable-diffusion.cpp for separate diffusion/image serving evaluation
- custom C/C++ ABI interfaces
- pybind11 / Node-API where needed

### License / Boundary Posture

The core source candidates are mostly permissive, but the complete runtime must not be labeled “100% permissive” because:

- NVIDIA CUDA/user-space acceleration is proprietary
- model weights have independent licenses
- model datasets have independent terms
- transitive dependencies require their own audit

### Hard Hold Point

Before training, LoRA, or custom quantization:

- acquire one untouched upstream model
- record model source and license
- record checksum
- load it
- infer successfully
- stream tokens
- unload it
- reload it
- record GPU/VRAM behavior

### Current Status

`Architecture Defined — Stage 3A blocked by Stage 0/1, GPU baseline, and API contract`

---

## 3. `symoneural-ravencalc`

### Purpose

Symbolic, numerical, engineering, and calculus computation.

### What Has Been Defined

```text
NumPy
  ↓
SymPy
  ↓
SyMoNeuRaL-owned math interface
  ↓
symoneural-ravencalc
```

### License Posture

NumPy and SymPy are permissive source foundations.

Transitive dependencies remain subject to the normal source/license ledger.

### Hold Point

- deterministic automated math tests pass
- result/error schemas match the `symoneural-api` contract
- AI assistance, if added, does not replace deterministic math verification

### Current Status

`Architecture Defined — Stage 3B may proceed in parallel after Stage 0/1`

---

## 4. `symoneural-cli`

### Purpose

Command-line client for controlled access to SyMoNeuRaL capabilities.

### What Has Been Defined

```text
permissive provider SDKs
        ↓
MCP client
        ↓
SyMoNeuRaL API client
        ↓
symoneural-cli
```

The Anthropic SDK may be used as a permissive provider integration.

Claude Code source itself is not the foundation for this runtime.

### Structural Rule

The CLI must not grow independent direct integrations to every SyMoNeuRaL runtime.

It should consume the stable SyMoNeuRaL API/MCP contracts.

### Hold Point

- connect to local API
- authenticate using the selected local auth mechanism
- call capabilities
- stream output
- receive structured errors
- exercise MCP/tool interfaces

### Current Status

`Architecture Defined — Stage 3C blocked by stable API contract`

---

## 5. `symoneural-api`

### Purpose

Primary application-server and orchestration control plane.

### What Has Been Defined

Foundation:

- FastAPI
- Pydantic
- HTTPX
- MCP SDK
- selected ASGI server
- SyMoNeuRaL-owned orchestration logic

Transport lanes:

```text
HTTP / REST
    → administration, state, normal requests

SSE
    → one-way streamed token/progress event delivery

WebSocket
    → bidirectional realtime control/progress where required
```

Binary media transport should be selected deliberately rather than assuming every image/video payload belongs directly on a WebSocket.

### Stage 2A Mock Contract Gate

Initial mock endpoints/contracts must define:

- health
- status
- capabilities
- jobs
- errors
- events
- model/runtime status
- tool/MCP calls
- authentication context
- stream lifecycle

### Relationship To Frontend

Next.js is part of the Stage 2C frontend shell, not a requirement that FastAPI and Next.js compile into one process.

The API and frontend may share schemas/contracts while remaining independently built artifacts.

### Current Status

`Architecture Defined — Stage 2A master hold point`

---

## 6. `symoneural-streamer`

### Purpose

Playback/control of IPTV and other streaming media workflows.

### What Has Been Defined

Preferred browser playback path:

```text
SyMoNeuRaL API / credential handling
        ↓
provider metadata / authorized stream URL
        ↓
HLS.js when HLS playback is required
        ↓
HTML5 Media / Media Source Extensions
        ↓
browser playback
```

### Xtream Codes Boundary

`player_api.php` is an HTTP API endpoint used to authenticate/query provider metadata using user-supplied credentials.

HLS.js does **not** itself parse or authenticate `player_api.php`.

SyMoNeuRaL server-side logic should handle credential-sensitive provider/API requests and return only the application data or stream information required by the frontend.

Credentials are user-provided and must not be hard-coded into source.

### License Posture

HLS.js is the preferred permissive browser-side foundation.

libVLC remains an optional weak-copyleft integration only if browser-native media handling cannot satisfy a requirement.

### Current Status

`Architecture Defined — Stage 6A blocked by API and frontend contracts`

---

## 7. `symoneural-remix`

### Purpose

Audio processing, remixing, stream splitting, DSP, and selected service integration.

### What Has Been Defined

Candidate foundation:

- librespot where technically and legally appropriate
- permissive DSP/audio components
- SyMoNeuRaL-owned processing and orchestration

### License / Service Boundary

The librespot source license does not determine:

- Spotify service terms
- user account rights
- content rights
- codec rights
- licenses of separate Spotify-related resource repositories

Those are tracked independently.

### Current Status

`Architecture Defined — Stage 6B; exact audio framework interfaces pending`

---

## 8. `symoneural-live`

### Purpose

Live capture, processing, encoding, routing, and broadcast workflows.

### What Has Been Defined

Preferred path:

```text
GStreamer core
      ↓
plain software pipeline
      ↓
selected plugins / codecs
      ↓
local live pipeline
      ↓
NVENC / NVDEC
      ↓
symoneural-live
```

### Critical Software Isolation Barrier

A plain software GStreamer pipeline must pass before NVIDIA hardware acceleration is introduced.

This isolates:

- container/format problems
- GStreamer pipeline syntax
- plugin problems
- buffer/allocator problems
- CUDA problems
- NVENC/NVDEC problems
- driver problems

### License Correction

This runtime is **not 100% permissive**.

GStreamer is a weak-copyleft boundary and plugin/codecs may have different licenses.

FFmpeg/Rust-FFmpeg may be evaluated only as a conditional alternative or component. Disabling GPL features can reduce GPL exposure, but it does not turn FFmpeg itself into a universally permissive dependency. The exact FFmpeg configuration and linked components must be audited.

OBS Studio/libobs remains a restricted GPL source foundation and is not the preferred embedded core.

### Current Status

`Architecture Defined — Stage 6C; software-pipeline hold point`

---

## 9. `symoneural-crypto`

### Purpose

Mining protocol, telemetry, control, and later vendor/ASIC integration.

### What Has Been Defined

Preferred order:

```text
Stratum V2 specification / permissive reference
        ↓
SyMoNeuRaL-owned protocol implementation
        ↓
isolated test server / simulator
        ↓
real vendor/miner integration
```

### Structural Rule

Vendor-specific miner code should not define the generic protocol layer.

### License Posture

The preferred generic implementation is SyMoNeuRaL-owned and may use permissive Stratum V2 reference material/source.

Braiins, MicroBT, WhatsMiner, Zeus, and other vendor SDK/source components require exact per-source review.

### Hold Point

- protocol framing/parser tested
- connection lifecycle tested
- error/reconnect behavior tested
- simulator/test server passes
- only then begin real ASIC integration

### Current Status

`Architecture Defined — Stage 6D; vendor integration deferred`

---

## 10. `symoneural-studio`

### Purpose

Visual graph/pipeline environment, agent workspace, media workflow UI, and tool orchestration.

### What Has Been Defined

Candidate foundation:

- Next.js / React
- XYFlow / React Flow
- MCP
- DeepSeek Harness candidate integration
- Monaco where code editing is required
- SyMoNeuRaL-owned graph execution layer
- SyMoNeuRaL model/image/runtime services

### ComfyUI Boundary

ComfyUI source is not the preferred proprietary core because of GPL obligations.

A Comfy-like user experience may be implemented using permissive graph/UI foundations and SyMoNeuRaL-owned execution code.

### Hold Point

Graph editing/mock layouts may begin earlier.

Graph execution remains blocked until the lower-level:

- API
- job
- event
- model
- tool
- image/runtime

contracts are stable enough to avoid repeated rewrites.

### Current Status

`Architecture Defined — Stage 7 deferred integration`

---

## 11. `symoneural-adaptive-fabric`

### Purpose

Future distributed routing, state, memory/fabric, coordination, and failover.

### What Has Been Defined

The runtime is intentionally late.

Before multi-node behavior:

```text
one machine
one API
multiple runtimes
multiple jobs
stable local state
stable routing
        ↓
multi-node routing
distributed state / memory
failover
fabric behavior
```

### Source / License Posture

FreeToken has been discussed as a candidate source.

It must remain a **candidate** until the exact canonical source, selected revision, license, and intended code use are frozen in `Source-Dependencies.md`.

Do not record this runtime as completely Apache-2.0 solely from a planning summary.

### Current Status

`Architecture Defined — Stage 10 deferred; source verification pending`

---

## 12. `symoneural-web`

### Purpose

Future public/edge ingress and web/edge routing.

### What Has Been Defined

Candidate source direction:

- Cloudflare `workerd`
- selected Workers SDK / Wrangler components where needed
- SyMoNeuRaL-owned edge integration

Operational sequence:

```text
Local UI
   ↓
Local API
   ↓
Local authentication
   ↓
Local runtime routing
   ↓
Verified applications
   ↓
symoneural-web
   ↓
public / Cloudflare ingress
```

### Structural Rule

`symoneural-web` may compile before the local platform is complete, but it cannot be considered operationally verified until the local system is stable.

Public ingress work remains deferred.

### Current Status

`Architecture Defined — Stage 11 final integration gateway`

---

## Cross-Runtime Capability Notes

### Frontend Foundation

The Stage 2C frontend shell currently uses the direction:

- Next.js
- React
- Vercel Chatbot lineage
- shadcn/ui
- XYFlow
- Monaco Editor

The frontend remains a separately reproducible source/build artifact even when an application runtime owns its UI behavior.

### Model Acquisition / Quantization / Training

The model lifecycle remains:

```text
source + license
      ↓
original checksum
      ↓
verified original inference
      ↓
conversion / quantization
      ↓
derived checksum + verification
      ↓
training / LoRA
      ↓
adapter checksum + evaluation
```

### Image Generation

Image-generation engines and model weights are capabilities consumed by applications such as Image and Studio.

They do not currently constitute a thirteenth named runtime namespace.

Engine license and model-weight license remain separate records.

## Image Runtime Namespace Decision

Current-system evidence reports separate `image` and `sigils` operational rows sharing `symoneural-diffuse`, with separate governor lease names.

The rebuild currently retains image generation as a capability rather than automatically creating a thirteenth `symoneural-image` runtime.

This is an explicit open architecture decision documented in:

`Architecture-Decisions.md`

## Image Namespace Review Trigger

Current architecture keeps image generation as a capability rather than automatically creating a thirteenth `symoneural-image` runtime.

Revisit this decision when the first owned image-serving API/runtime boundary is defined.

Mandatory review no later than Stage 7 Studio integration.
