# SyMoNeuRaL Data And State Model

## Purpose

This document defines what state exists, where it belongs, what is disposable, and what must survive a rebuild.

## State Classes

### Source / Provenance State

Examples:

- owned source repositories
- BitBake recipes
- patches
- source manifests
- license records
- build configuration

Retention:

`Permanent / version controlled`

### Rebuildable Build State

Examples:

- temporary work directories
- object files
- intermediate build trees
- selected caches

Retention:

`Disposable if source/provenance is complete`

### Models And Derived Artifacts

Examples:

- original model weights
- quantized models
- LoRA adapters
- generated engine files

Retention:

- original model identity/checksum must remain
- derived artifact lineage must remain
- large artifacts may be re-downloadable only when upstream availability/license permits

### Application/User State

Examples:

- chat history
- projects
- user preferences
- tool state
- Studio graphs
- application databases

Retention:

`Persistent according to application requirements`

### Secrets

Examples:

- API tokens
- provider credentials
- service credentials

Retention:

`Persistent but never stored in source`

### Logs / Evidence

Examples:

- verification logs
- build logs
- operational logs
- benchmark results
- test evidence

Retention:

`Policy-defined; verification evidence retained with the associated build/release`

## Current-System Evidence To Capture

The v4 review reports approximately:

- 49 GB of model weights
- an existing Drive/offload location
- current serving adapters/models

Stage -1 must identify exact locations and classify each artifact as:

- authoritative
- migration input
- rebuildable
- disposable
- sensitive

## Rebuild Survival Matrix

Every stateful component must answer:

| Question | Required answer |
|---|---|
| Does it survive source rebuild? | Yes / No |
| Does it survive host reinstall? | Yes / No |
| Is it backed up? | Yes / No |
| Is restore tested? | Yes / No |
| Can it be regenerated? | Yes / No |
| Does it contain secrets? | Yes / No |
| Does it contain user data? | Yes / No |

## Data Hold Point

Before unattended operation:

- persistent state locations documented
- disposable state identified
- secrets separated
- backup scope defined
- restore tested
- model provenance survives rebuild

## Initial Commissioning Recovery Targets

Initial single-host proposal; confirm during commissioning.

### Authoritative Application / Project State

- initial RPO: 24 hours
- initial RTO: 4 hours
- restore test: at least monthly

### Source / Recipes / Patches / Provenance

Accepted changes are committed/preserved before they become authoritative.

### Models / Derived Artifacts

- re-downloadable, licensed, checksummed artifacts may use provenance-backed recovery
- unique trained adapters and non-reproducible derived artifacts require backup if they cannot be recreated within the accepted RTO

### Initial Retention Proposal

- 7 daily recovery points
- 4 weekly recovery points
- 3 monthly recovery points

The backup tool and destination must be named before Operations Readiness passes.
