# Stage 6A — symoneural-streamer

## Purpose

Provide authorized browser-first IPTV/media playback while separating provider authentication from media playback.

## Prerequisites

- Stage 2A API contract stable
- Stage 2C frontend shell stable
- user credential handling policy defined

## Hold Point

User-supplied provider credentials are handled server-side where required, authorized stream metadata is returned safely, and supported HLS media plays through HLS.js/HTML5/MSE.

## Long-Hand Method

1. Define the provider/account configuration schema.
2. Implement server-side Xtream-compatible `player_api.php` calls using user-provided credentials.
3. Normalize provider errors separately from playback errors.
4. Return only the frontend data/authorized URLs required.
5. Use HLS.js for HLS playlist/media playback when browser-native HLS is insufficient.
6. Keep credentials out of frontend source/logs.
7. Test login failure, unavailable stream, malformed playlist, disconnect, and reconnect.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/12-symoneural-streamer/run.sh
```

## Evidence To Preserve

- provider API contract tests
- credential-redaction tests
- HLS playback test
- unsupported-format behavior
- reconnect/error tests

## Common Failures And Workarounds

- **Provider blocks browser CORS:** Keep provider API calls/server mediation on the backend rather than exposing credentials to browser workarounds.
- **Stream is not HLS:** Select a media path appropriate to the actual format; do not force HLS.js onto unsupported transport.
- **Credentials leak in logs:** Redact secrets and invalidate exposed credentials.
- **Browser codec unsupported:** Evaluate a server-side transcode/remux path or optional media engine; document the added license/runtime boundary.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/12-symoneural-streamer-fallback.md`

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
