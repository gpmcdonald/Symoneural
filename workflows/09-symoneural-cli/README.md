# Stage 3C — symoneural-cli

## Purpose

Provide command-line access to SyMoNeuRaL through stable API/MCP contracts rather than direct runtime-specific integrations.

## Prerequisites

- Stage 2A API contract frozen enough for client use
- selected provider SDK/MCP sources recorded

## Hold Point

CLI authenticates locally, calls capabilities/tools, streams output, and handles structured errors without bypassing the SyMoNeuRaL API boundary.

## Long-Hand Method

1. Create the SyMoNeuRaL-owned CLI repository.
2. Implement the SyMoNeuRaL API client.
3. Implement MCP/tool client behavior where required.
4. Integrate provider SDKs only behind SyMoNeuRaL-owned adapters.
5. Add streaming and error handling.
6. Test local auth and capability discovery.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/09-symoneural-cli/run.sh
```

## Evidence To Preserve

- CLI version/source
- API contract version
- streaming test
- tool/MCP test
- auth/error tests

## Common Failures And Workarounds

- **CLI wants direct runtime access:** Add the missing API/MCP capability instead of embedding a private runtime integration.
- **Provider SDK changes:** Keep provider-specific changes behind the adapter and preserve CLI command semantics.
- **Auth not yet finalized:** Use an explicit local development auth mode; do not invent public-token behavior before the auth design is frozen.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/09-symoneural-cli-fallback.md`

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
