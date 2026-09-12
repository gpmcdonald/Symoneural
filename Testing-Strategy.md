# SyMoNeuRaL Testing Strategy

## Purpose

This document defines how SyMoNeuRaL proves that tests and guards detect the failures they claim to detect.

Passing tests alone are insufficient.

## Core Rule

> A guard is not proven until it has been observed failing against the defect it is designed to catch.

This creates two requirements:

1. positive control — expected-good state passes
2. negative control — intentionally bad state fails

## Test Layers

### Source / Provenance Tests

Validate:

- source revision
- archive checksum
- license checksum
- recipe/source mapping

Negative control examples:

- wrong checksum
- wrong revision
- missing license file

### Build Tests

Validate:

- compile
- link
- install
- dependency resolution

Negative control examples:

- host contamination
- missing dependency
- wrong ABI

### Runtime Tests

Validate:

- health
- request/response
- streaming
- unload/reload
- error handling

### Resource / Lease Tests

The current-system review reports lease testing with:

- 46 samples
- 0 two-holder
- 0 two-resident
- negative control red on 25 of 27

The rebuild should preserve the testing principle, even if the implementation changes.

### Security Tests

Include:

- invalid/expired auth
- unauthorized capability
- rate limiting
- secret redaction
- public/private route separation

### Physical / Simulation Tests

Physical commands require a successful equivalent simulation test first.

## Regression Tests From Current-System Findings

Stage -1 findings should become targeted regression tests when the affected subsystem is rebuilt.

Examples:

- RUNPATH selecting the wrong CUDA runtime
- dynamic backend loading configuration
- self-deadlocking GPU governor path
- process matching that kills its own wrapper
- model loader silently random-initializing most tensors
- missing package metadata being misinterpreted as missing provenance

## Test Evidence

For every critical guard retain:

- defect being guarded against
- positive control
- negative control
- expected result
- actual result
- test version/source
- date/build identity

## System Test Hold Point

A component cannot be called `Verified` when:

- only the happy path was tested
- the failure guard was never exercised
- the test cannot distinguish the target defect
- test evidence is not linked to the build/artifact

## Reference Suite

The current-system review reports `479` passing tests.

Stage -1 should capture the exact test suite revision and results so the rebuild can decide which tests become:

- direct regression tests
- migrated tests
- obsolete tests
- negative controls for known defects

## Negative-Control Acceptance Bar

A critical guard is proven only when:

- valid injected target defects are detected 100%, or
- every miss is root-caused and shown not to be an undetected target defect

The current reference lease result of 25/27 is therefore **reference evidence requiring investigation**, not a fully proven guard.
