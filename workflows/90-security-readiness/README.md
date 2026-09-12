# Security Readiness

## Purpose

Verify authentication, authorization, secret handling, rate limiting, public-route boundaries, and command/tool execution controls before public ingress.

## Prerequisites

- applicable preceding hold points are satisfied or explicitly identified as unresolved
- required source/configuration identity is known
- prior evidence is preserved

## Hold Point

Known exposed credentials are rotated, security controls are tested, public routes are enumerated, and public ingress can be enabled without weakening local protections.

## Long-Hand Method

1. Inventory secrets and where they are stored.
2. Rotate any credential reported or suspected exposed.
3. Enumerate public, authenticated, admin, and local-only routes.
4. Define authentication and authorization separately.
5. Define tool/command execution permissions.
6. Implement and test rate limiting/abuse controls where required.
7. Verify log redaction.
8. Run invalid/expired/unauthorized negative-control tests.
9. Verify public ingress can be disabled independently.

## Script Method

`./workflows/90-security-readiness/run.sh` (planned)

## Evidence To Preserve

- secret-rotation record without values
- route inventory
- auth/authz tests
- rate-limit negative control
- log-redaction test
- ingress disable test

## Common Failures And Workarounds

- **Secret appears in logs:** Stop exposure, redact logging path, rotate the secret, and retest.
- **Auth passes but authorization fails open:** Block the capability and fix the permission boundary before any public exposure.
- **Rate-limit test does not trigger:** Treat as failed guard and correct the test/control configuration.
- **Public route inventory incomplete:** Keep ingress disabled until route ownership is explicit.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/90-security-readiness-fallback.md`

Procedure:

1. Stop the workflow at the failed hold point.
2. Preserve the exact command, exit code, stdout/stderr, logs, source/config identity, and environment details.
3. Open the fallback prompt.
4. Fill in its Failure Report Template with actual evidence.
5. Send the completed prompt to Coder.
6. Apply only the smallest reviewed corrective change.
7. Re-run the failed step and all downstream verification required by this README.
8. If Coder recommends changing architecture, licensing, security policy, source provenance, a frozen interface, or hold-point criteria, stop for Garrett's technical approval.

Coder is a diagnostic/escalation path, not a bypass path.

## Deviation Rule

A deviation must be documented before the resulting state is accepted.

The deviation record must include:

- reason
- affected hold point
- source/security/operations impact
- alternative method
- equivalent or stronger verification
- required documentation updates

Do not silently weaken the hold point.
