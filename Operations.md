# SyMoNeuRaL Operations

## Purpose

This document defines how SyMoNeuRaL is run, observed, backed up, restored, and recovered after deployment.

Build completion is not operational readiness.

## Operational Objectives

The system should make it possible to determine:

- whether each service is running
- whether each service is healthy
- whether users can reach it
- whether models/runtimes are available
- whether the GPU is healthy
- whether storage is near capacity
- whether scheduled backups succeeded
- whether public ingress is reachable
- whether a critical service has been unavailable unexpectedly

## Service Operations

Each operational service should define:

- process owner
- startup method
- shutdown method
- restart policy
- health check
- readiness check
- log location
- dependency services
- resource expectations
- escalation path

## Monitoring

Minimum monitoring targets:

- application-server health
- frontend reachability
- model runtime readiness
- GPU/VRAM state
- disk capacity
- error rate
- request latency
- authentication failures
- public ingress availability when enabled
- backup success/failure

The review reports that the prior public system was unavailable for an extended period without reporting.

The rebuild must not rely on users noticing an outage.

## Backup And Restore

Operations must identify:

- what must be backed up
- backup frequency
- backup destination
- encryption requirements
- retention
- restore procedure
- restore test frequency

Backups are not considered valid until a restore test succeeds.

## Failure Recovery

Every critical service must have:

- restart procedure
- rollback path
- last-known-good configuration
- dependency verification
- post-recovery validation

## Public Ingress Failure

Public ingress must be removable without destroying local operation.

Target property:

```text
public ingress failure
      ↓
local UI/API/runtime still usable
```

## Operations Hold Point

The system is not unattended-ready until:

- monitoring exists
- alerts exist for critical failures
- backup succeeded
- restore has been tested
- restart/rollback procedures exist
- public ingress can be disabled independently
- service health can be inspected without guesswork

## Initial Commissioning Monitoring Defaults

These are starting targets and require technical approval during commissioning.

### Public Reachability

When public ingress is enabled:

- check interval: 5 minutes
- alert after: 3 consecutive failures
- recovery notification: required
- alert destination: must reach the operator away from the machine; a dashboard alone is insufficient

### Disk Capacity

- check interval: 15 minutes
- warning: 80% filesystem use
- critical: 90%

### Backup Status

- evaluate after every scheduled backup
- alert on backup failure
- alert when no successful backup exists within the accepted RPO window

### Core / GPU Runtime

When expected to run:

- application health: at least every 5 minutes
- GPU/runtime readiness: at least every 5 minutes

Commissioning cannot pass while the alert destination is `TBD`.
