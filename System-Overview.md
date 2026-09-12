# SyMoNeuRaL System Overview

## Purpose

This document defines the technical structure of SyMoNeuRaL and describes how the major parts of the system fit together.

`SyMoNeuRaL.md` defines what the product is.

This document defines how the system is structured.

## System Objective

SyMoNeuRaL brings applications, artificial intelligence, models, runtimes, tools, automation, simulation, emulation, robotics, hardware integration, and professional workflows together under one controlled system.

The system maintains clear boundaries between:

- user interfaces
- applications
- application services
- AI models
- model runtimes
- tools
- automation
- simulation
- emulation
- physical hardware
- external providers
- system state
- user state
- execution
- verification

## Design Goals

SyMoNeuRaL should be:

- understandable
- modular
- maintainable
- observable
- testable
- extensible
- source-buildable where practical
- reproducible
- traceable
- capable of using local and external resources
- capable of simulation and emulation before physical execution

## High-Level Architecture

Current architectural areas include:

- user interface
- applications
- application server
- platform services
- AI and model services
- runtime management
- tools and integrations
- automation
- simulation
- emulation
- robotics
- state and storage
- hardware interfaces
- verification and evidence
- networking
- security and permissions

## Application Server

SyMoNeuRaL uses an application server as a core platform component.

The application server provides shared server-side functionality for SyMoNeuRaL applications.

Its responsibilities include:

- receiving requests from SyMoNeuRaL user interfaces
- exposing application APIs
- coordinating application services
- connecting applications to models and runtimes
- connecting applications to tools and integrations
- managing application state
- coordinating storage access
- enforcing application permissions
- initiating controlled automation
- reporting status, errors, and results
- providing health and availability information

The exact application-server implementation, runtime, process structure, interfaces, ports, storage connections, and hardware requirements will be selected after its required functions and source-build constraints are defined.

## Frontend Architecture

The frontend is intended to use a permissive, source-tracked foundation.

Current candidate building blocks include:

- Next.js
- React
- Vercel Chatbot source as a functional AI workspace starting point
- shadcn/ui
- XYFlow / React Flow for node and workflow graphs
- Monaco Editor for code editing

SyMoNeuRaL-owned frontend code remains separate from upstream framework code and is tracked as its own source.

## Runtime Architecture

SyMoNeuRaL custom runtimes are intended to own the application-specific behavior while using upstream source only where it provides a clear technical benefit.

Current runtime directions include:

- `symoneural-cli` — SyMoNeuRaL-owned CLI using permissive AI SDKs rather than proprietary Claude Code source
- `symoneural-api` — application server and API layer using FastAPI and the Next.js frontend
- `symoneural-web` — web/edge integration using permissive Cloudflare components where required later
- `symoneural-llm` — local text inference using permissive runtimes such as llama.cpp and vLLM
- `symoneural-ravencalc` — technical mathematics using NumPy and SymPy
- `symoneural-crypto` — SyMoNeuRaL-owned mining/control logic with a preference for a native Stratum V2 implementation
- `symoneural-streamer` — browser-first playback using HLS.js and HTML5 media APIs where practical
- `symoneural-remix` — audio processing and service integration using permissive source where available
- `symoneural-studio` — SyMoNeuRaL-owned visual pipeline and agent workspace using permissive graph/UI components and permissive agent frameworks
- `symoneural-adaptive-fabric` — distributed routing/fabric functions built from permissive components where practical
- `symoneural-live` — SyMoNeuRaL-owned live media runtime using GStreamer rather than embedding OBS Studio
- `symoneural-tune` — SyMoNeuRaL-owned GPU/system control layer using NVIDIA open kernel modules, NVIDIA Container Toolkit, and separately licensed NVIDIA user-space SDKs

## License Boundary Strategy

SyMoNeuRaL classifies source dependencies as:

```text
PERMISSIVE
MIT / BSD / Apache
→ preferred foundation

WEAK-COPYLEFT
LGPL
→ allowed only with a documented linking/modification boundary

STRONG-COPYLEFT
GPL / AGPL
→ restricted; deliberate architecture and license decision required

PROPRIETARY
EULA / all-rights-reserved / vendor SDK
→ only rights explicitly granted by the vendor
```

The architecture prefers permissive dependencies for code that becomes part of SyMoNeuRaL-owned runtimes.

Weak-copyleft, strong-copyleft, and proprietary dependencies are treated as explicit boundaries rather than silently incorporated.

## Media Runtime Boundaries

### Live

The preferred direction for `symoneural-live` is:

```text
SyMoNeuRaL-owned live runtime
        ↓
GStreamer
        ↓
selected codecs / plugins
```

GStreamer is treated as a weak-copyleft boundary and each selected plugin or codec must be reviewed separately.

OBS Studio remains a reference or optional external integration rather than the preferred source foundation because its core is GPL-covered.

### Streamer

The preferred direction for `symoneural-streamer` is:

```text
Next.js / Browser
        ↓
HLS.js
        ↓
HTML5 Media / Media Source Extensions
```

This avoids making libVLC the default playback dependency for browser-focused workflows.

libVLC may still be evaluated for cases where browser-native decoding is insufficient.

### Crypto

The preferred direction for `symoneural-crypto` is a SyMoNeuRaL-owned Stratum V2 implementation using the open specification and permissive reference components where useful.

This is preferred over embedding GPL mining-control code into the proprietary SyMoNeuRaL core.

### GPU And Tune

The preferred `symoneural-tune` boundary is:

```text
SyMoNeuRaL-owned control layer
        ↓
NVIDIA Container Toolkit
        ↓
CUDA / NVIDIA user-space stack
        ↓
NVIDIA Open GPU Kernel Modules
        ↓
RTX 5070 Ti
```

The NVIDIA Container Toolkit improves runtime isolation and deployment control but does not replace the host NVIDIA driver or open kernel modules.

## AI Models And Providers

SyMoNeuRaL can use local AI models and external AI providers.

Applications request capabilities from SyMoNeuRaL rather than being permanently bound to one model or provider.

## Robotics And Simulation

SyMoNeuRaL includes configurable multi-axis robotics simulation supporting custom machine definitions, manufacturer configuration import, 3D visualization, kinematics, path planning, motion sequencing, collision checking, tooling, coordinate systems, program simulation, and validation before physical execution.

## Source And Build Architecture

SyMoNeuRaL uses BitBake and `devtool` as source and build orchestration tools.

SyMoNeuRaL is not being defined as a Yocto distribution or image.

BitBake recipes define where source comes from through `SRC_URI`, the exact revision through `SRCREV` or an equivalent pinned source reference, required patches, configuration, dependencies, and build tasks.

`devtool` is used to extract or prepare recipe-managed source into a development workspace so SyMoNeuRaL changes can be made against the actual upstream source.

The upstream project's native build system is then used as appropriate.

Primary build systems expected in the SyMoNeuRaL source environment include:

- CMake
- GNU Make
- Autoconf
- Automake
- Libtool
- Meson
- Ninja

Detailed rules are defined in:

`Build-Transparency.md`

Initial source repositories and candidate `SRC_URI` values are tracked in:

`Source-Dependencies.md`

## Related Documentation

- `SyMoNSaysLLC.md`
- `SyMoNeuRaL.md`
- `Hardware-Specification.md`
- `Software-Specification.md`
- `System-BOM.md`
- `Functional-Specification.md`
- `Build-Transparency.md`
- `Source-Dependencies.md`

## Progressive Build And Integration Staging

SyMoNeuRaL uses dependency barriers rather than a simple list of projects to build.

The authoritative staging sequence is defined in:

`Build-Stages.md`

The major integration structure is:

```text
Stage 0/1 — controlled source and build foundation
        ↓
Stage 2A — symoneural-api with mocks
Stage 2B — untouched GPU baseline
Stage 2C — frontend shell
        ↓
Stage 3/4 — symoneural-llm + one verified base model
        ↓
SyMoNeuRaL Core Bring-Up
        ↓
specialty runtimes
        ↓
Studio / Robotics
        ↓
late optimization / distributed fabric
        ↓
public web / edge ingress
```

Compilation independence does not imply operational readiness.

For example, `symoneural-web` may compile before `symoneural-api`, but public/edge integration is held until the local API, authentication, routing, and application stack are stable.

### First Vertical Slice

The first required end-to-end product path is:

```text
Next.js UI
      ↓
symoneural-api
      ↓
symoneural-llm
      ↓
one untouched local model
      ↓
streamed response back to the UI
```

This milestone is called the **SyMoNeuRaL Core Bring-Up**.

### Defensive Engineering Gates

Three gates are explicitly preserved:

1. A plain software GStreamer pipeline must work before NVENC/NVDEC acceleration is introduced.
2. `symoneural-tune` telemetry and observation may exist early, while custom driver/kernel optimization waits for measured runtime requirements.
3. Original model checksums, conversion configuration, training data identity, quantization artifacts, and LoRA artifacts remain traceable so regressions can be reproduced and compared.

## Runtime Registry

The twelve named SyMoNeuRaL runtime namespaces, their architectural stages, license boundaries, and hold points are defined in:

`Runtime-Registry.md`

The registry separates architecture definition from actual build/test evidence.

A runtime described in the architecture is not considered built or frozen until the applicable recipe, source, test, and integration evidence exists.

## Automation Architecture

The proposed environment/build automation is defined in:

`Automation-Blueprint.md`

The automation is divided into milestone-aware scripts so failures remain attributable to a specific source/build barrier rather than being hidden inside a monolithic installer.

## Current-System Reference

The running pre-rebuild SyMoNeuRaL system is explicitly documented as a reference implementation and evidence source in:

`Current-System.md`

The new system remains a first-principles rebuild.

Current measurements, defects, and operational behavior become regression references rather than silently inherited implementation choices.

Cross-cutting system documents:

- `Security-Threat-Model.md`
- `Operations.md`
- `Data-State-Model.md`
- `Testing-Strategy.md`
- `Glossary.md`
- `System-Definition-of-Done.md`
- `Architecture-Decisions.md`
