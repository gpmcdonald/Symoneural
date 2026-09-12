# SyMoNeuRaL Hardware Specification

## Purpose

This document defines the hardware required to build, develop, test, and operate SyMoNeuRaL.

Hardware requirements are derived from actual SyMoNeuRaL software workloads rather than being defined independently.

## Current Reference Platform

### CPU

- Intel Core i9-10900KF
- 10 physical cores
- 20 threads
- x86_64 architecture
- Intel VT-x virtualization support

### System Memory

- 96 GB DDR4 RAM
- approximately 94 GiB usable by Linux
- configured at 2667 MT/s

### GPU

- NVIDIA GeForce RTX 5070 Ti
- GB203 GPU
- 16 GB VRAM class
- 16,303 MiB detected VRAM
- PCIe-connected

### Storage

- Crucial P310 NVMe SSD
- 2 TB nominal capacity
- PCIe / NVMe interface

### PCIe

Relevant PCIe-connected hardware currently includes:

- NVIDIA GeForce RTX 5070 Ti
- Crucial P310 NVMe SSD
- Killer E3000 2.5GbE controller
- Intel Wi-Fi 6E AX210 controller

## Application Server Requirements

The application server is a confirmed workload.

Its final CPU, memory, storage, networking, PCIe, and GPU requirements will be derived after the application-server software stack is selected and measured.

## AI And Model Requirements

Hardware requirements for local AI workloads will be defined after model and runtime selection.

## Simulation And Robotics Requirements

Hardware requirements for 3D rendering, robotics simulation, physics, digital twins, emulation, and direct hardware interfaces will be defined as those software components are selected.

## Live And Streaming Requirements

Hardware requirements for `symoneural-live` and `symoneural-streamer` will be derived from:

- GStreamer pipeline design
- selected codecs and plugins
- browser/media-server responsibilities
- NVENC/NVDEC usage
- number of concurrent streams
- target resolutions and frame rates
- latency requirements

## Driver And Hardware Interface Requirements

SyMoNeuRaL may require custom or modified drivers for hardware integration.

Hardware relevant to driver development should retain enough technical information to identify:

- manufacturer
- device model
- hardware revision
- bus type
- PCI vendor and device IDs where applicable
- PCI subsystem IDs where applicable
- PCI bus address
- current kernel driver
- available kernel modules
- firmware requirements
- interface requirements

## NVIDIA Runtime Boundary

The current direction is to treat NVIDIA hardware support as multiple layers:

- NVIDIA Open GPU Kernel Modules — source-visible kernel interface
- NVIDIA Container Toolkit — permissive runtime/container integration layer
- CUDA / cuDNN / NVML and related user-space SDKs — separately licensed vendor dependencies
- RTX 5070 Ti — physical target device

The NVIDIA Container Toolkit does not replace the required host driver or kernel modules.

## Requirement Status

Hardware requirements remain provisional until the corresponding software components and workloads are defined in:

- `Software-Specification.md`
- `System-BOM.md`
- `Functional-Specification.md`

## GPU Baseline And Custom Driver Timing

Custom NVIDIA driver work is deliberately separated from the initial GPU bring-up.

### Early GPU Baseline

The untouched working baseline must demonstrate:

- `nvidia-smi`
- RTX 5070 Ti visibility
- CUDA visibility
- compiled CUDA execution
- PyTorch CUDA execution
- expected VRAM allocation
- NVIDIA Container Toolkit access

### Late Driver Modification

Custom kernel patches, driver instrumentation, scheduler experiments, and workload-specific tuning are deferred until actual SyMoNeuRaL workloads demonstrate a measured requirement.

This prevents custom driver work from obscuring whether a failure belongs to:

- the application
- a runtime
- CUDA
- a media pipeline
- a user-space NVIDIA library
- the kernel driver
- the hardware

The stock/known-good GPU baseline remains the comparison point for all later `symoneural-tune` work.

## GPU Compile-Target Verification

Planning notes later proposed:

`TORCH_CUDA_ARCH_LIST = "10.0"`

This value is not treated as an accepted hardware/build fact in the current documentation.

The correct target list must be derived and verified against the selected PyTorch/CUDA toolchain and the actual RTX 5070 Ti capability during Stage 2B/3A bring-up.

Until verified, the GPU architecture compile flag remains:

`TBD — Verification Pending`

## Current-System GPU Evidence

The current-system review reports the actual RTX 5070 Ti environment running `sm_120` kernels under CUDA 12.8 (`cu128`).

This is now the hardware reference evidence.

The rebuild still verifies the exact compiler/framework architecture syntax against its selected CUDA/PyTorch toolchain during Stage 2B.

The earlier speculative `TORCH_CUDA_ARCH_LIST = "10.0"` value is not an accepted target.

## Expected RTX 5070 Ti Compute Capability

Current-system secondary evidence reports:

- architecture: `sm_120`
- CUDA runtime family observed: `cu128`

Expected compute capability family: `12.0`.

Stage -1 must capture direct command/log evidence.

Framework/build-system syntax remains version-specific and must be tested against the selected PyTorch/CUDA versions. The old speculative `10.0` value is rejected.
