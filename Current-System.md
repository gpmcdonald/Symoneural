# SyMoNeuRaL Current System

## Purpose

This document records the currently running SyMoNeuRaL system as a **reference implementation and evidence source** for the rebuild.

The rebuild remains a first-principles implementation. The current system is not silently promoted into the new controlled build.

Its purpose is to preserve measurements, known-good behavior, known defects, operational lessons, and hardware-specific evidence so the rebuild does not have to rediscover them as new failures.

## Relationship To The Rebuild

The current system is:

- a reference implementation
- a migration/evidence source
- a regression oracle where behavior is still desired
- not the authoritative source/build system for the new implementation
- not proof that a new component has passed its own source/build hold point

The rebuild may replace current components one at a time, but should compare replacement behavior against the evidence captured here.

## Reference Hardware

Current reference machine:

- Alienware Aurora R11 / Intel Z490 / Comet Lake platform
- Intel Core i9-10900KF
- 10 cores / 20 threads
- 96 GB DDR4
- NVIDIA GeForce RTX 5070 Ti
- approximately 16 GB VRAM
- current known-good NVIDIA driver baseline: `615.71.09`
- Crucial P310 2 TB NVMe
- 2.5 GbE and Intel AX210-class Wi-Fi

## Reported Current-System Measurements

The v4 package review reports the following measured behavior from the existing system.

These values are treated as **reference evidence to capture and re-link to primary logs during Stage -1**, not as proof that the rebuild already passes them.

| Area | Reported measured result |
|---|---|
| Chat | HTTP 200 in 9.15 s; 8,326 MiB resident; LoRA applied |
| Image | HTTP 200 in 14.1 s; 512×512; FLUX.1-schnell |
| GPU lease | 46 samples; 0 two-holder; 0 two-resident |
| Lease negative control | red on 25 of 27 samples |
| Engines | four forked/rebuilding; `symoneural-listen` reported SHA-256-identical |
| Training | 7B adapter measured at 8.39 GiB and serving |
| Larger model | 27B measured fitting with 1.17 GiB spare |
| Test suite | 479 passing |
| GPU target | `sm_120`, CUDA 12.8 (`cu128`) reported on the RTX 5070 Ti |

## GPU Architecture Evidence

The existing system reportedly demonstrates `sm_120` under CUDA 12.8 on the actual RTX 5070 Ti.

That resolves the **hardware capability reference** more strongly than the earlier speculative `TORCH_CUDA_ARCH_LIST = "10.0"` note.

For the rebuild:

- `sm_120/cu128` is the reference evidence
- the exact PyTorch/CMake environment variable syntax remains verified against the selected rebuild toolchain
- a toolchain-specific architecture flag is not considered frozen until Stage 2B reproduces it

## Known Current-System Findings To Preserve

The review identifies specific findings that should be captured before the rebuild reaches the same areas:

- `symoneural-diffuse` RUNPATH pinning CUDA 13.3
- `GGML_BACKEND_DL` needing to remain disabled in the current configuration
- `gpu-governor.sh with image` self-deadlocking
- `pkill -f` matching the wrapper's own command line
- `AutoModelForCausalLM` random-initializing 852 of 853 tensors on the 27B path
- Debian packaging stripping `RECORD`, making absence of that manifest insufficient provenance evidence

These findings are not generalized into new-build truths automatically.

They become **rebuild hypotheses / regression tests** when the corresponding component is reached.

## Image / Sigils Current-System Distinction

The current system reportedly has separate operational rows:

- `image`
- `sigils`

Both may share `symoneural-diffuse`, while using separate governor lease names:

- `image`
- `sigil`

The new architecture currently treats image generation as a capability rather than a thirteenth runtime namespace.

This remains an explicit architecture decision to revisit when the image runtime/application boundary is designed.

## Stage -1 Evidence Capture

Before Stage 0 is considered fully underway, preserve or link:

- current service inventory
- engine binaries and hashes
- engine build recipes / clean rebuild evidence
- model files and checksums
- model licenses/provenance records
- system/unit files
- API contracts
- test suite results
- GPU lease/governor behavior
- current performance measurements
- current known defects
- current state/storage locations
- current backup/offload locations
- current public exposure/authentication configuration
- current operational monitoring gaps

## Stage -1 Hold Point

Stage -1 passes when the rebuild documentation can answer:

1. What currently works?
2. What currently fails?
3. What evidence proves each statement?
4. Which behavior should the rebuild preserve?
5. Which behavior is intentionally replaced?
6. Which current artifacts are required only as reference/migration inputs?
7. Which current security/operations issues must not be carried forward?

## Lease Negative-Control Qualification

Secondary review evidence reports 27 negative-control attempts with 25 detections and 2 misses.

This is **not** treated as proof of a complete guard.

Stage -1 must root-cause the two misses as one of:

- invalid/flaky injection fixture
- target outside the documented observation window, requiring an explicit requirement decision
- genuine detection hole

No equivalent rebuild guard is accepted with unexplained misses.
