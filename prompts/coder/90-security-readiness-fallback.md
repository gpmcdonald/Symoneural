# Coder Fallback Prompt — Security Readiness

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/90-security-readiness/README.md`

## Objective

Verify authentication, authorization, secret handling, rate limiting, public-route boundaries, and command/tool execution controls before public ingress.

## Prerequisites

- applicable preceding hold points are satisfied or explicitly identified as unresolved
- required source/configuration identity is known
- prior evidence is preserved

## Required Hold Point

Known exposed credentials are rotated, security controls are tested, public routes are enumerated, and public ingress can be enabled without weakening local protections.

## Evidence That Must Be Preserved

- secret-rotation record without values
- route inventory
- auth/authz tests
- rate-limit negative control
- log-redaction test
- ingress disable test

## Known Failure Classes Already Considered

- **Secret appears in logs:** Stop exposure, redact logging path, rotate the secret, and retest.
- **Auth passes but authorization fails open:** Block the capability and fix the permission boundary before any public exposure.
- **Rate-limit test does not trigger:** Treat as failed guard and correct the test/control configuration.
- **Public route inventory incomplete:** Keep ingress disabled until route ownership is explicit.

## Non-Negotiable Constraints

- Do not bypass or weaken the hold point.
- Do not use `AUTOREV`, `latest`, floating branches, or unrecorded mirrors for accepted state.
- Do not substitute host dependencies where controlled dependencies are required.
- Do not expose secrets.
- Do not use destructive Git/workspace cleanup.
- Do not mark anything Built/Tested/Integration Verified/Frozen without evidence.
- Prefer the smallest reversible change.
- Stop for Garrett's technical approval if architecture, licensing posture, security policy, canonical source, frozen interfaces, or acceptance criteria must change.

## Required Coder Response

1. **Failure Classification**
2. **Most Likely Root Cause**
3. **Evidence Needed If Root Cause Is Not Yet Proven**
4. **Minimal Corrective Change**
5. **Exact Files/Commands To Change Or Run**
6. **Why The Change Does Not Weaken The Hold Point**
7. **Re-Verification Procedure**
8. **Documentation/Recipe/Evidence Updates Required**
9. **Stop Condition Requiring Human Authorization**

## Failure Report Template

```text
WORKFLOW:
90-security-readiness

FAILED STEP:

COMMAND:

EXIT CODE:

STDOUT/STDERR:

SOURCE / RECIPE / SERVICE / CONFIG IDENTITY:

ENVIRONMENT:

WHAT WAS ALREADY TRIED:

SECURITY / DATA / LICENSE IMPACT:

OTHER EVIDENCE:
```
