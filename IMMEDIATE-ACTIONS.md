# SyMoNeuRaL Immediate Actions

## Purpose

These actions address risk that exists now and therefore sit outside the staged rebuild queue.

## P0 — Credential Rotation

The v4/v5 review chain reports credentials that may have been exposed.

If any credential is exposed or its exposure status is uncertain, rotate it before public-network work continues.

Do **not** place secret values in this package.

Record only:

- service / credential name
- rotation timestamp
- operator
- affected integrations re-tested
- result

Evidence path:

`evidence/security/credential-rotation/`

## P0 — Public Command / Tool Execution Boundary

If a remotely reachable token can authorize commands or tools:

- disable public reachability or restrict it to local/private access until reviewed
- separate authentication from authorization
- add rate-limit / abuse protection before public exposure
- run unauthorized negative controls

## P1 — Preserve Current-System Evidence Before Destructive Change

Before deleting/replacing engines, models, unit files, state, or current service configuration:

1. run the Stage -1 capture workflow
2. hash reference artifacts where practical
3. record state locations
4. preserve current test/performance evidence

## Safe Order

```text
Immediate credential / exposure remediation
        ↓
Stage -1 evidence capture
        ↓
Stage 0.0 host toolchain record
        ↓
Stage 0 / Stage 1 controlled build work
```
