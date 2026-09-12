# SyMoNeuRaL Commissioning

## Purpose

Commissioning turns a Verified build into an approved operating system for a defined scope.

A successful build is not the same as operational readiness.

## Preconditions

Mandatory before commissioning:

- required Stage 0/1 foundation Verified
- required runtime/application scope Verified
- Security Readiness current
- Data/State/Backup Readiness current
- Testing Guard Validation current
- Operations Readiness current
- System Definition of Done candidate passes
- no unresolved P0 immediate action

## Commissioning Levels

### Level 0 — Offline / Local Process

- no public ingress
- bind to loopback where practical
- verify start/stop/restart
- verify health/readiness
- verify model/runtime load/unload where applicable
- verify logs and rollback

### Level 1 — Local Host UI / API

- local browser/client path
- appropriate local auth mode
- Core Bring-Up regression
- current backup/restore evidence

### Level 2 — Trusted Private Network

Only if required:

- bind only intended interfaces
- firewall/routing reviewed
- auth/authz enabled
- unauthorized negative controls pass
- monitoring alerts reach the operator away from the machine

### Level 3 — Public Ingress

Only if accepted scope requires it:

- credentials rotated
- public route inventory approved
- TLS/auth/authz current
- rate-limit/abuse controls verified
- secret-redaction tests pass
- external reachability monitor active
- ingress disable / rollback path tested
- local operation remains usable with ingress disabled

## Soak

Initial commissioning target:

- local/core services: 24 hours minimum
- public ingress, if enabled: additional 24 hours after public activation

Record:

- crashes/restarts
- request errors
- latency
- GPU/VRAM behavior
- disk growth
- authentication failures
- backup result
- monitoring/alert behavior

A correctness-critical change resets the affected soak clock.

## Final Commissioning Record

```text
Build ID:
Source-lock revision:
Host-toolchain identity:
Runtime/application scope:
Model scope:
Security evidence:
Backup/restore evidence:
Testing evidence:
Operations evidence:
Soak start/end:
Known accepted limitations:
Technical approval:
Date:
```
