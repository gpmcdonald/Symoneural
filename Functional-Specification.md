# SyMoNeuRaL Functional Specification

## Purpose

This document defines what the completed SyMoNeuRaL system and its components must do after they are built.

It describes required runtime behavior, capabilities, boundaries, inputs, outputs, failure behavior, and verification requirements.

Build mechanics, source acquisition, recipes, licenses, patching, and compilation are intentionally defined elsewhere.

## System Functions

SyMoNeuRaL shall provide a controlled platform for:

- applications
- artificial intelligence
- models
- runtimes
- tools
- automation
- simulation
- emulation
- robotics
- hardware integration
- professional workflows

## Application Server

The application server shall:

- accept application requests
- identify the requesting application
- identify applicable user context
- route requests to the appropriate SyMoNeuRaL capability
- provide access to application services
- provide controlled access to AI models
- provide controlled access to runtimes
- provide controlled access to tools and integrations
- provide access to application state
- provide access to required storage
- enforce applicable permissions
- coordinate server-side workflows
- return results to the requesting application
- return useful error information when an operation fails
- expose health and availability information
- produce sufficient logging and evidence to diagnose important operations

## Frontend Functions

The frontend shall provide a consistent interface for SyMoNeuRaL applications.

The frontend shall support, as required by individual applications:

- streaming AI responses
- structured tool results
- code editing
- node and workflow graphs
- media playback
- media generation progress
- application navigation
- project/workspace state
- status and error reporting

## Runtime Functions

### `symoneural-cli`

Shall provide command-line access to approved SyMoNeuRaL capabilities, tools, models, and providers through SyMoNeuRaL-owned interfaces.

### `symoneural-api`

Shall expose the primary server-side application API and orchestration functions.

### `symoneural-web`

Shall provide web/edge connectivity when public ingress and edge services are introduced.

### `symoneural-llm`

Shall provide local model inference and routing for supported text and model workloads.

### `symoneural-ravencalc`

Shall provide symbolic and numerical mathematics functions for SyMoNeuRaL applications.

### `symoneural-crypto`

Shall provide mining-related protocol, control, telemetry, and vendor integration functions through SyMoNeuRaL-owned interfaces.

Where Stratum V2 is used, the preferred implementation shall be SyMoNeuRaL-owned or based on permissive reference components.

### `symoneural-streamer`

Shall provide media playback and streaming functions.

Browser-capable workflows should prefer HLS.js and browser-native media APIs where they meet the application requirement.

### `symoneural-remix`

Shall provide audio-processing, remixing, source integration, and DSP functions.

### `symoneural-studio`

Shall provide visual pipeline, agent, media, and workflow composition functions.

Its graph/pipeline engine shall be SyMoNeuRaL-owned or based on permissive building blocks rather than requiring GPL-covered ComfyUI source in the proprietary core.

### `symoneural-adaptive-fabric`

Shall provide routing, distribution, memory-fabric, or related coordination functions as its design is finalized.

### `symoneural-live`

Shall provide live capture, processing, encoding, routing, and broadcast functions.

The preferred implementation shall use a SyMoNeuRaL-owned runtime with GStreamer as a documented weak-copyleft boundary.

### `symoneural-tune`

Shall provide GPU/system telemetry, tuning, runtime control, and hardware integration through explicitly separated NVIDIA open-source and proprietary interfaces.

## AI Functions

SyMoNeuRaL shall support controlled access to local and external AI capabilities.

Applications shall not require permanent coupling to a single model or provider unless explicitly required.

## Robotics Functions

The robotics environment shall support configurable multi-axis robotic systems.

Required functions include:

- configurable number of axes
- configurable joint types
- machine geometry
- motion limits
- coordinate systems
- tooling
- end effectors
- manufacturer or machine configuration import
- 3D visualization
- direct joint control
- end-effector control
- forward kinematics
- inverse kinematics
- path planning
- motion sequencing
- collision checking
- workflow simulation
- validation before physical execution

## Simulation Functions

SyMoNeuRaL shall support simulation of defined systems before physical or production execution.

## Emulation Functions

SyMoNeuRaL shall support emulation where software must interact with a virtual representation of another system, interface, device, controller, or protocol.

## Automation Functions

Automation shall be controlled, observable, testable, and attributable to a defined request or workflow.

## Permission Functions

SyMoNeuRaL shall distinguish between the ability to recommend an action and the authority to execute that action.

## Verification Functions

Important operations shall distinguish between:

- requested
- attempted
- executed
- verified

Where verification is required, the system shall provide sufficient evidence to determine whether the intended result occurred.

## Failure Behavior

System components shall provide useful failure information rather than representing an attempted operation as successful.

## Related Documentation

- `System-Overview.md`
- `Hardware-Specification.md`
- `Software-Specification.md`
- `System-BOM.md`
- `Build-Transparency.md`
- `Source-Dependencies.md`

## Model Lifecycle And Provenance Functions

SyMoNeuRaL shall distinguish an original model artifact from any derived model artifact.

For each selected model, the system shall be capable of associating:

- upstream model identity
- model license
- original checksum
- original runtime compatibility
- conversion or quantization configuration
- derived model checksum
- training dataset identity where applicable
- training/LoRA configuration
- adapter checksum
- evaluation result

A quantized model or LoRA adapter shall not replace the retained identity of the original known-good model.

Training and LoRA work shall not be treated as accepted until the unmodified base model has already passed inference and streaming validation.

## Media Pipeline Isolation Function

For `symoneural-live`, a software-only GStreamer path shall be validated before NVIDIA NVENC/NVDEC acceleration is introduced.

This ensures that container, codec, GStreamer, buffer, CUDA, and driver failures can be isolated rather than being introduced simultaneously.

Related build staging:

`Build-Stages.md`

## Streaming Provider Credential Boundary

For Streamer workflows using an Xtream-compatible provider:

- the user supplies the provider endpoint and credentials
- credentials are not hard-coded in source
- the server-side application layer performs credential-sensitive HTTP/API calls where required
- HLS.js handles supported HLS playback after an authorized stream URL or playlist is available
- HLS.js is not itself the authentication/parser implementation for `player_api.php`
- errors from provider authentication, metadata lookup, playlist retrieval, and media playback remain distinguishable
