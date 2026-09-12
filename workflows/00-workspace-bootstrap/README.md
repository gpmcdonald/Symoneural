# Workspace Bootstrap

## Purpose

Create the controlled Debian/BitBake/devtool workspace without treating SyMoNeuRaL as a Yocto image or distribution.

## Prerequisites

- Debian Trixie host
- working network access for source acquisition
- enough local storage for downloads, workdirs, and build artifacts
- selected OpenEmbedded/Poky tooling revision recorded before acceptance

## Hold Point

`bitbake --version` and `devtool --help` work from the initialized environment, the workspace paths exist, and no runtime source has been modified.

## Long-Hand Method

1. Install only the documented host bootstrap packages.
2. Verify a UTF-8 locale.
3. Create the SyMoNeuRaL workspace, downloads, cache, metadata, and build directories.
4. Clone the selected OpenEmbedded/Poky tooling source at the approved revision.
5. Source `oe-init-build-env` and verify the build directory is created.
6. Create the SyMoNeuRaL metadata layer and add it to the active build configuration.
7. Set persistent download/cache paths and minimal required tooling configuration.
8. Run `bitbake --version` and `devtool --help`.
9. Record the tooling revision and environment evidence.

## Script Method

Implemented v6 wrapper; defaults to preflight:

```bash
./symo-init-workspace.sh --preflight
```

Mutation requires explicit `--execute` and is blocked while `POKY_URL` or `POKY_REV` are `PENDING`. The script does not delete unrelated work.

## Evidence To Preserve

- host prerequisite check output
- tooling repository/revision
- `bitbake --version`
- `devtool --help`
- resolved workspace paths
- active layer list

## Common Failures And Workarounds

- **Host package missing:** Install the missing bootstrap package and rerun only the failed validation step.
- **Locale failure:** Generate/select a UTF-8 locale and reopen or re-source the environment.
- **Poky/OpenEmbedded clone moved upstream:** Use the recorded exact revision or canonical archive; do not switch to a floating branch.
- **Environment script changes directory unexpectedly:** Use the documented build directory explicitly and verify `TOPDIR` before continuing.
- **Layer not found:** Check `bblayers.conf`, the layer path, and `conf/layer.conf`; do not create duplicate layers as a workaround.
- **License policy blocks accepted build tools:** Do not apply a blanket GPL/AGPL ban. Review the specific component and recipe instead.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/00-workspace-bootstrap-fallback.md`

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
