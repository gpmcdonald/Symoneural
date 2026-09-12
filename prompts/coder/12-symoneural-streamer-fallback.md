# Coder Fallback Prompt — Stage 6A — symoneural-streamer

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/12-symoneural-streamer/README.md`

## Objective

Provide authorized browser-first IPTV/media playback while separating provider authentication from media playback.

## Prerequisites

- Stage 2A API contract stable
- Stage 2C frontend shell stable
- user credential handling policy defined

## Required Hold Point

User-supplied provider credentials are handled server-side where required, authorized stream metadata is returned safely, and supported HLS media plays through HLS.js/HTML5/MSE.

## Evidence That Must Be Preserved

- provider API contract tests
- credential-redaction tests
- HLS playback test
- unsupported-format behavior
- reconnect/error tests

## Known Failure Classes Already Considered

- **Provider blocks browser CORS:** Keep provider API calls/server mediation on the backend rather than exposing credentials to browser workarounds.
- **Stream is not HLS:** Select a media path appropriate to the actual format; do not force HLS.js onto unsupported transport.
- **Credentials leak in logs:** Redact secrets and invalidate exposed credentials.
- **Browser codec unsupported:** Evaluate a server-side transcode/remux path or optional media engine; document the added license/runtime boundary.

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
12-symoneural-streamer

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
