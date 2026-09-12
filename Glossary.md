# SyMoNeuRaL Glossary

## Purpose

This document provides stable meanings for project-specific terminology.

## Terms

### Application

A user-facing product/work area such as Chat, Image, Project, Coder, Studio, RavenCalc, Miner, Streamer, Live, DispatchOS, or Robotics And Simulation.

### Runtime

A controlled execution subsystem that provides capabilities to one or more applications.

Examples include `symoneural-llm`, `symoneural-api`, and `symoneural-live`.

### Surface

A user-visible or externally callable interface through which SyMoNeuRaL capability is exposed.

### Capability

A function SyMoNeuRaL can invoke, such as language inference, image generation, math, media playback, or tool execution.

A capability is not automatically a separate runtime.

### Lease

A controlled ownership grant for a constrained resource, especially GPU residency/execution.

### Holder

The process/runtime currently owning a lease.

### Drain Floor

The defined resource/occupancy state below which a handoff or new allocation is allowed.

Exact thresholds belong to the relevant runtime/governor specification.

### Rack Row

An operational grouping used by the current system to distinguish application/runtime resource lanes.

### Delegated

An operation whose execution authority has been explicitly handed to another controlled component rather than merely recommended.

### `sigils`

Current-system application/row naming associated with one image-generation path.

### `sigil`

Current-system governor lease name reported for the `sigils` row.

`sigils` and `sigil` are not interchangeable in current-system evidence.

### Frozen

A state reached only after the required source/build/test/integration evidence exists.

Planning selection alone is not Frozen.

### Selected

A deliberate version/component choice that still requires source/build verification.

### Reference Implementation

The currently running SyMoNeuRaL system used as an evidence source and regression oracle for the rebuild.

It is not automatically the new build's source of truth.


### Hold Point

A mandatory verification barrier. Dependent work may be prepared, but acceptance/integration cannot pass until the barrier is satisfied.

### Hard Hold

A hold that blocks dependent integration, physical execution, or public exposure.

### Soft Hold

A hold that allows parallel preparation but blocks final integration/freeze.

### Sub-Gate

A dependency-level hold inside a larger stage, such as the CPython native-library matrix.

### Core Bring-Up

The first rebuilt vertical slice: UI → `symoneural-api` → `symoneural-llm` → one local model → streamed result to UI.

### Evidence

A retained artifact supporting a verification claim: logs, hashes, command output, tests, build records, manifests, or resulting artifacts.

### Positive Control

A known-good condition used to prove a guard accepts correct behavior.

### Negative Control

A deliberately invalid condition used to prove a guard detects the intended defect.

### Deviation

An explicit reviewed departure from the normal workflow that preserves equivalent or stronger verification.

### Candidate

Under consideration; no acceptance implied.

### Source Verified

Canonical source identity and immutable revision/artifact have been verified and evidenced.

### License Verified

The applicable license for the selected source has been verified and evidenced.

### Allowed Modifications Verified

The intended modifications/integration have been reviewed against the selected license.

### Built

The selected source was produced/compiled under the recorded build environment. Tests are not implied.

### Tested

Required component-level tests passed against the recorded artifact/build identity.

### Integration Verified

The component passed its SyMoNeuRaL integration hold point.

### Restricted

Use is deliberately constrained because of license, proprietary, security, safety, or architecture rules.

### Deferred

Work intentionally postponed until prerequisites or product need justify it.

### Commissioned

The accepted build passed Stage 12 for its approved operating scope.
