# Stage 11 — symoneural-web

## Purpose

Add public/edge ingress only after the local platform is stable and authenticated.

## Prerequisites

- local UI stable
- local API stable
- local authentication stable
- runtime routing stable
- applications verified locally

## Hold Point

Public ingress reaches only intended authenticated interfaces, preserves local behavior, and can be disabled without affecting the local system.

## Long-Hand Method

1. Keep the local system fully functional without public ingress.
2. Build/evaluate approved workerd/Workers components.
3. Define ingress routes and authentication boundaries.
4. Expose only required endpoints.
5. Test local-only behavior with edge disabled.
6. Test edge ingress, auth failures, timeouts, and disconnects.
7. Add public observability/security controls only after local correctness remains intact.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/20-symoneural-web/run.sh
```

Cloudflare/public ingress remains deferred; this README documents the future controlled path rather than authorizing immediate public exposure.

## Evidence To Preserve

- edge source/version
- route manifest
- auth tests
- local-with-edge-disabled test
- public ingress integration tests
- rollback/disable procedure

## Common Failures And Workarounds

- **Local app depends on edge service:** Move essential logic back behind the local API so public ingress remains optional.
- **Authentication differs between local and public paths:** Use a defined adapter/policy layer and test both explicitly.
- **Edge runtime constraint breaks API semantics:** Do not rewrite the core API around edge limitations; adapt at the edge boundary.
- **Public exposure creates a security issue:** Disable ingress and preserve local operation while the issue is resolved.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/20-symoneural-web-fallback.md`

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

A deviation is allowed only when the normal path cannot satisfy a defined technical requirement.

Before deviating:

1. record the reason
2. identify the affected source, recipe, interface, or hold point
3. record the proposed replacement or workaround
4. review license/provenance impact
5. run the same or stronger verification tests
6. update `Source-Dependencies.md`, `System-BOM.md`, and the applicable workflow README
7. do not silently weaken a hold point

Emergency local experiments may use temporary overrides, but temporary overrides do not become accepted SyMoNeuRaL build state until they are converted into tracked recipes/configuration.
