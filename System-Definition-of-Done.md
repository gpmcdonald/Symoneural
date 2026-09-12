# SyMoNeuRaL System Definition Of Done

## Purpose

This document defines what must be true before the rebuilt SyMoNeuRaL system is considered operationally complete enough for unattended use.

Individual stage hold points are necessary but not sufficient.

## Core Product Acceptance

The system must provide a verified end-to-end path:

```text
user interface
    ↓
symoneural-api
    ↓
selected runtime
    ↓
result / stream
    ↓
user interface
```

At minimum, the Core Bring-Up path must be stable with one local model.

## Build / Provenance Acceptance

- accepted sources are pinned
- licenses are recorded
- modifications are tracked
- recipes/build configuration reproduce accepted artifacts
- critical artifacts have identity/checksum
- no component is marked Verified based only on planning

## Runtime Acceptance

- health/readiness checks exist
- start/stop/restart behavior is defined
- errors are observable
- critical runtime unload/reload behavior is tested
- resource ownership/lease behavior is tested where applicable

## Security Acceptance

- secrets are managed
- known exposed credentials are rotated
- auth/authz behavior is tested
- public routes are explicitly defined
- command/tool execution is permissioned
- rate limiting/abuse controls exist where required
- logs do not expose secrets

## Data Acceptance

- persistent state locations are documented
- backups exist
- restore has been tested
- disposable/rebuildable state is distinguished from authoritative state

## Testing Acceptance

- critical guards have positive and negative controls
- known current-system defects have regression tests where applicable
- system-level smoke/regression suite passes

## Operations Acceptance

- monitoring exists
- critical alerts exist
- restart/rollback procedures exist
- public ingress can be disabled independently
- last-known-good configuration is identified

## Hardware / Physical Acceptance

- GPU baseline is reproducible
- later tuning can be compared to baseline
- physical robot/device actions require applicable simulation validation

## Definition Of Done

SyMoNeuRaL is ready for unattended operation when all mandatory acceptance areas above are `Verified` and the system can be recovered from a documented failure without reconstructing institutional knowledge from chat history.

## Not Required For Initial Done

The first unattended-ready system does not require every planned runtime to be complete.

Incomplete optional runtimes may remain `Deferred` if:

- they are not required by the accepted product scope
- their absence does not weaken security, recovery, provenance, or core functionality

## Relationship To Commissioning

Passing this document is the pre-commission acceptance gate.

It does not itself mark the system Commissioned.

Final execution:

`workflows/95-commissioning/README.md`
