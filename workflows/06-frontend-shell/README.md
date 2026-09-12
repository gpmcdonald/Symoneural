# Stage 2C — Frontend Shell

## Purpose

Create the reproducible Next.js/React UI shell against mock API contracts before real runtimes are attached.

## Prerequisites

- Stage 0/1 build foundation verified
- Stage 2A mock API contracts available
- frontend source/dependency licenses recorded

## Hold Point

Frontend builds reproducibly, renders the application shell, streams mock output, renders graph/code-editor surfaces, and handles API failures/disconnects.

## Long-Hand Method

1. Create/ingest the SyMoNeuRaL-owned frontend repository.
2. Pin Next.js/React and direct frontend dependencies through the lockfile/source record.
3. Start from the selected Vercel Chatbot lineage where useful.
4. Integrate shadcn/ui, XYFlow, and Monaco only as required.
5. Wire the UI to Stage 2A mock REST/SSE/WebSocket contracts.
6. Implement error/disconnect states.
7. Run a reproducible production build.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/06-frontend-shell/run.sh
```

The package lockfile stays inside the frontend source tree and is not an independent `devtool` target.

## Evidence To Preserve

- package lockfile
- selected Node/package-manager version
- production build output
- mock REST/SSE integration tests
- graph/editor smoke tests

## Common Failures And Workarounds

- **Node dependency resolution changes:** Treat the lockfile as authoritative, pin package manager/runtime versions, and investigate any lockfile regeneration.
- **Server/client rendering mismatch:** Reduce environment-dependent rendering and separate browser-only APIs from server components.
- **Graph library API changes:** Pin the exact dependency version before building SyMoNeuRaL graph abstractions.
- **Mock/API mismatch:** Update the shared contract intentionally; do not add frontend-only undocumented fields.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/06-frontend-shell-fallback.md`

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
