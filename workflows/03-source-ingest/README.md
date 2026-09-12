# Recipe And devtool Source Ingest

## Purpose

Create or update recipes for approved upstream sources and place only sources that need inspection/modification into `devtool` workspaces.

## Prerequisites

- Stage 0/1 build foundation verified
- canonical source and license records exist
- SyMoNeuRaL-owned runtime repositories are distinguishable from third-party dependencies

## Hold Point

Every ingested workspace maps back to an authoritative recipe/source record, and `devtool status` contains only intentionally managed workspaces.

## Long-Hand Method

1. Create/update the BitBake recipe for each accepted third-party source.
2. Use exact canonical repository URLs or canonical release archives.
3. Pin `SRCREV` or archive SHA-256; do not use accepted-state `AUTOREV`.
4. Run BitBake fetch/unpack before putting source under active modification.
5. Use `devtool modify`/`devtool add` only for source trees that need a workspace.
6. Keep frontend lockfiles inside the owning source tree rather than creating independent `devtool` projects.
7. Initialize SyMoNeuRaL-owned runtime source as owned repositories/recipes rather than renaming third-party projects.
8. Run `devtool status` and reconcile every entry against the source ledger.

## Script Method

Implemented v6 preflight wrapper:

```bash
./symo-devtool-ingest-sources.sh --preflight
```

The wrapper reports blockers; it does not add floating or unverified source workspaces.

## Evidence To Preserve

- recipe path
- `SRC_URI` and `SRCREV`/archive hash
- `LIC_FILES_CHKSUM`
- BitBake fetch/unpack output
- `devtool status`
- workspace path ↔ recipe mapping

## Common Failures And Workarounds

- **`devtool add` cannot infer recipe:** Create the recipe manually from the known source/build system rather than using a vague or incorrect URL.
- **Workspace already exists:** Inspect the existing workspace; do not delete it automatically. Reuse or explicitly reconcile it.
- **Wrong branch or detached source:** The exact commit/archive is authoritative. Branch membership is secondary when `nobranch=1` is used intentionally.
- **Transitive dependency missing from `devtool status`:** That is not automatically an error. Dependencies may remain recipe-managed unless direct modification is required.
- **Lockfile treated as source project:** Remove that false workspace and keep the lockfile in its owning application repository.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/03-source-ingest-fallback.md`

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
