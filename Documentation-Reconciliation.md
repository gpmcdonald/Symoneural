# SyMoNeuRaL Documentation Reconciliation — 2026-09-12

## Purpose

This file records the material discussed after the previous documentation ZIP and reconciles it into the current package.

The goal is to prevent planning notes, corrected upstream information, conceptual hold points, and verified source facts from being lost or silently mixed together.

## Major Additions Since The Previous Package

The current package now captures:

- dependency-driven build order
- hard hold points and integration barriers
- Stage 0/1 secure supply-chain verification
- Stage 2 triple-track parallel development
- SyMoNeuRaL Core Bring-Up milestone
- model provenance rules
- training and LoRA provenance
- software-first GStreamer isolation before NVENC/NVDEC
- early-versus-late `symoneural-tune`
- delayed public/Cloudflare integration
- controlled CPython dependency sub-gate
- host bootstrap Python versus controlled CPython
- explicit rejection of uncontrolled `pip install latest`
- libedit preference over GNU Readline
- no default GDBM requirement
- direct C ABI and native Python-extension acceptance tests

## Important Reconciliations

### Ninja

Planning material mentioned Ninja 1.12.1.

Current selected baseline:

- Ninja 1.13.2
- Apache-2.0
- commit `3441b633c2fe2c494e958780ba0f4227b1327634`

### Autoconf

Planning material used 2.72.

Current upstream stable is 2.73.

The source record must be re-frozen against 2.73 before Stage 0 verification.

### Libtool

Planning material used 2.4.7.

Current stable upstream baseline is 2.5.4.

A 2.6.1 beta exists, but beta source is not the default foundation.

### pkgconf

Planning material used 2.3.0.

Upstream has advanced to the 3.0 series, including 3.0.5.

The exact SyMoNeuRaL selection must be deliberately frozen after compatibility and license verification.

### XZ Utils / liblzma

Planning material referred to 5.8.4.

The official stable upstream listed during reconciliation is 5.8.3.

5.8.4 must therefore not be recorded as a verified release.

The XZ repository is multi-license. SyMoNeuRaL must track the exact files and installed outputs rather than declaring the entire source tree Public Domain.

### OpenSSL

OpenSSL 3.5.8 is a valid current release in the 3.5 LTS branch.

The simulated commit SHA used in planning text is discarded.

OpenSSL does not pass its hold point until the canonical release artifact, signature/checksum, license checksum, build, and tests are actually verified.

### libffi

Current selected release:

- libffi 3.8.0
- MIT
- release archive SHA-256 `7da3e2d9a171eb0a038f592ecad3ff2bb2550f3496d87b3b29ad0cf4430c0db4`
- source commit `12ffd1f9dc56fcea79d2f742f424301ae668d663`
- annotated tag observed as unsigned

## Verification Semantics

A planning checklist with `[✓]` markers is not enough to mark a component verified.

For SyMoNeuRaL documentation, `Verified` means actual evidence exists for the applicable items:

- upstream identity
- license
- allowed modifications
- source checksum or commit
- BitBake fetch
- BitBake unpack
- recipe
- compile
- test
- resulting artifact
- version output
- integration test

Until that evidence is present, the correct state is `Selected`, `Candidate`, or `Verification Pending`.

## Documentation Files Updated

This reconciliation updates or expands:

- `System-Overview.md`
- `Hardware-Specification.md`
- `Software-Specification.md`
- `System-BOM.md`
- `Functional-Specification.md`
- `Build-Transparency.md`
- `Source-Dependencies.md`

It adds:

- `Build-Stages.md`
- `Documentation-Reconciliation.md`

## Runtime Registry And Automation Reconciliation

A later planning summary introduced a twelve-runtime status registry and a five-script automation blueprint.

This package incorporates those ideas while preserving the existing evidence rules.

### Added

- `Runtime-Registry.md`
- `Automation-Blueprint.md`

### Important Corrections

- Architecture definition is not recorded as `Frozen` or `Verified` without build/test evidence.
- `symoneural-live` is not classified as 100% permissive; GStreamer is a weak-copyleft boundary and FFmpeg licensing depends on the exact build/components.
- HLS.js does not authenticate or parse Xtream `player_api.php`; server-side provider/API handling remains separate from media playback.
- `symoneural-tune` does not freeze `TORCH_CUDA_ARCH_LIST = "10.0"` until the actual RTX 5070 Ti/PyTorch/CUDA target is verified.
- `symoneural-adaptive-fabric` keeps FreeToken as a candidate until exact source/license/revision verification is complete.
- the twelve runtime namespaces are SyMoNeuRaL-owned integration boundaries, not twelve single upstream repositories.
- the automation blueprint does not apply a blanket GPL/AGPL ban because SyMoNeuRaL deliberately allows reviewed copyleft/proprietary dependencies.
- source recipes may use exact Git commits or canonical release archives with SHA-256; Git is not mandatory for every third-party source.
- the `devtool` ingest script does not place every transitive dependency into a workspace.
- the automation does not hard-code a fixed component count.

## Workflow README Sanity Check

The documentation package now contains a workflow README structure.

The added workflow documentation covers:

- workspace bootstrap
- Stage 0 toolchain
- controlled CPython sub-gate
- source ingest
- Stage 2 API/GPU/frontend tracks
- LLM, RavenCalc, and CLI
- model acquisition/quantization
- training/LoRA
- Streamer, Remix, Live, and Crypto
- Studio
- Robotics/Simulation
- late Tune optimization
- Adaptive Fabric
- Web/public ingress
- master orchestration

Each workflow README contains both the long-hand method and the planned script method, plus common failure modes, workarounds, and a controlled deviation rule.

## Coder Fallback Addition

The workflow documentation now includes a fourth escalation path for every workflow.

Each workflow README contains an explicit `Coder Fallback Method` section and points to a matching prompt under:

`prompts/coder/`

The prompt instructs Coder to diagnose failures without bypassing hold points, floating dependencies, weakening provenance, or making destructive workspace changes.

Any proposed change to architecture, licensing, source identity, frozen interfaces, or acceptance criteria requires explicit human authorization.

## 2026-09-12 — v5 Review Reconciliation

Review source:

`reviews/DOC-PACKAGE-REVIEW-v4.md`

Added:

- `Current-System.md`
- `Security-Threat-Model.md`
- `Operations.md`
- `Data-State-Model.md`
- `Testing-Strategy.md`
- `Glossary.md`
- `System-Definition-of-Done.md`
- `Architecture-Decisions.md`

Accepted review changes:

- current running system is now explicit Stage -1 reference evidence
- existing measured behavior is preserved as regression reference
- GPU `sm_120/cu128` evidence is captured
- security, operations, data/state, testing, glossary, and whole-system definition-of-done documents are added
- negative-control testing becomes a formal requirement
- current `image` / `sigils` distinction is documented
- Stage effort gets a 3× escalation rule
- CMake "current stable" wording is changed to require fetch-time verification
- reconciliation moves to dated entries

Strategic suggestions considered but not silently adopted:

- replacing BitBake with Nix
- eliminating the controlled Stage 0 toolchain
- using the existing running system as the actual new Stage 1 implementation

Those conflict with the current first-principles/source-controlled rebuild decision and therefore require explicit authorization before changing.


## 2026-09-12 — v6 Development / Commissioning Reconciliation

Review summary: `reviews/v5-review-response-summary.md`.

Integrated in v6:

- cross-cutting workflows 90–94 wired into `Build-Stages.md` with trigger points
- Stage 12 commissioning
- Stage 0.0 Host Toolchain Record and ADR-006
- Stage 1 self-rebuild / host-contamination verification
- acceptance order distinguished from bootstrap provider
- numeric 2× / 3× effort thresholds
- explicit Garrett technical authorization boundary
- expected `sm_120 → 12.0` reference, with framework syntax still verified
- 25/27 lease negative control classified as not fully proven
- measurable initial monitoring/RPO/RTO/retention targets
- credential rotation moved to immediate P0 actions
- source locks now require verification method/date fields
- glossary completed around hold points/evidence/statuses
- script convention standardized
- image namespace review trigger added
- all workflow READMEs and Coder prompts normalized
- safe executable capture/preflight/demo scripts added
- Stage 2A contract/control-plane source scaffold added
- package manifest regenerated from the actual file tree

Not claimed:

Pending source hashes, recipes, controlled builds, credential remediation, backup success, or commissioning are not marked complete until the real host produces evidence.
