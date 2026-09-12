# SyMoNeuRaL Security And Threat Model

## Purpose

This document defines the security boundaries, assets, threat assumptions, and minimum controls for SyMoNeuRaL.

Security is cross-cutting and is not deferred until `symoneural-web`.

## Assets

Protect at minimum:

- user credentials and tokens
- provider/API credentials
- model files and model licenses
- LoRA/adapters and training data
- source repositories
- recipes and provenance manifests
- signing/checksum evidence
- application state
- project/user data
- command/tool execution authority
- GPU/robot/miner/device control authority
- logs containing sensitive data

## Trust Boundaries

Primary boundaries include:

```text
browser / CLI
    ↓
symoneural-api
    ↓
runtime/tool adapters
    ↓
local processes / devices / providers
```

Additional boundaries:

- public ingress ↔ local API
- user request ↔ command/tool execution
- application ↔ secrets
- runtime ↔ proprietary vendor SDK
- simulation ↔ physical hardware
- model output ↔ action authorization
- container ↔ host GPU/device

## Current-System Risks Reported By Review

The v4 review reports:

- exposed credentials that had not been rotated
- a token in front of command execution without a rate limit
- a public site
- a period where the public system was unavailable without reporting

No secret values belong in this document.

These reports create mandatory Stage -1 remediation/evidence tasks:

- identify all exposed/possibly exposed credentials
- rotate them
- document secret storage
- document rate limiting / abuse protection
- document command-execution authorization
- confirm public routes
- confirm logging/redaction behavior

## Minimum Security Requirements

Before any public ingress:

- secrets are not embedded in source or client bundles
- credentials are rotated after exposure
- authentication is explicit
- authorization is distinct from authentication
- command/tool execution has least-privilege policy
- rate limiting / abuse controls exist where needed
- sensitive logs are redacted
- public routes are enumerated
- local-only/admin routes remain private
- TLS termination and certificate handling are defined
- dependency/source provenance is preserved
- backup data is protected
- simulation gates physical actions where required

## AI / Tool Threats

Model output is untrusted input to execution systems.

SyMoNeuRaL shall not treat model text as authority to:

- execute arbitrary shell commands
- alter recipes/provenance
- expose secrets
- change security policy
- operate physical hardware
- modify public ingress
- disable verification gates

Tool execution must be mediated by explicit capability/permission rules.

## Security Hold Point

Public ingress is blocked until:

- threat model reviewed
- credentials rotated/managed
- auth/authz tests pass
- rate-limit/abuse behavior tested
- public route inventory approved
- logging/redaction tests pass
- rollback/disable procedure exists

## Immediate Credential Remediation

Known/suspected exposed credentials are an immediate P0 operational issue, not a Stage -1 task.

See `IMMEDIATE-ACTIONS.md`.

Stage -1 records the completed rotation/remediation state and re-test evidence.

## Measurable Security Re-Checks

At minimum, repeat before every public release and whenever the relevant boundary changes:

- unauthorized authentication test
- authorization-denial test for restricted capability/tool execution
- rate-limit/abuse-control negative control
- secret-redaction test
- public-route inventory diff
