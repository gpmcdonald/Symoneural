# Workspace Bootstrap

## Purpose

Create the one controlled tree on the reference machine, under which every
subsequent acquisition and build happens.

SyMoNeuRaL is not built as a Yocto image or distribution. BitBake and `devtool`
are used as the single controlled source acquisition and build orchestration
path. That path is mandatory, not one option among several — see
`Acquisition-Policy.md`.

The tree is:

```text
~/ai-platform/
├── poky/            pinned tooling, never edited
├── meta-symoneural/ the SyMoNeuRaL layer, mirrored from this repository
├── build/           BitBake build directory
├── downloads/       DL_DIR — the only place fetched artifacts exist
├── sstate-cache/    SSTATE_DIR
├── sources/         owned source, tracked in git
├── workspaces/      devtool workspaces
├── evidence/
└── logs/
```

`poky/` is at the top level. There is no `src/` level.

## Prerequisites

- the reference machine — this workflow is not valid on any other host
- Debian Trixie
- documented host bootstrap packages and a UTF-8 locale
- enough local storage for downloads, workdirs and build artifacts
- exact Poky URL and revision selected and recorded in `config/project.env`

Selecting the Poky revision is a source-policy decision under `Governance.md`.
A floating branch is not a pinned revision.

## Hold Point

`bitbake --version` and `devtool --help` work from the initialized environment,
every top-level directory exists, `meta-symoneural` appears in
`bitbake-layers show-layers`, `DL_DIR` and `SSTATE_DIR` resolve to the workspace
paths, and no runtime source has been modified.

## Long-Hand Method

1. Confirm you are on the reference machine.
2. Install only the documented host bootstrap packages.
3. Verify a UTF-8 locale.
4. Copy `config/project.env.example` to `config/project.env` and set the
   selected `POKY_URL` and `POKY_REV`.
5. Create the nine top-level directories.
6. Clone Poky to `~/ai-platform/poky` and check out the pinned revision
   detached.
7. Mirror `meta-symoneural` from this repository into the workspace.
8. Set `LAYERSERIES_COMPAT_symoneural` in the layer to the selected Poky release
   series. The layer will not parse until this is set.
9. Source `poky/oe-init-build-env build`.
10. Write `build/conf/site.conf` with `DL_DIR` and `SSTATE_DIR` pointing at the
    workspace, and add the layer to `bblayers.conf`.
11. Run `bitbake --version`, `devtool --help` and `bitbake-layers show-layers`.
12. Record the tooling revision and environment evidence.

## Script Method

Defaults to preflight:

```bash
./symo-init-workspace.sh --preflight
```

Preflight reports the resolved paths, the host bootstrap commands, the locale,
which directories already exist, and whether the Poky selection is still
`PENDING`.

```bash
./symo-init-workspace.sh --execute
```

Mutation requires explicit `--execute` and is blocked while `POKY_URL` or
`POKY_REV` are `PENDING`. It creates the tree, pins Poky, installs the layer,
and writes `site.conf` and `bblayers.conf`. It does not source the environment,
run BitBake, or delete unrelated work; the remaining steps are interactive and
it prints them.

## Evidence To Preserve

- host prerequisite and locale check output
- Poky URL, requested revision, and the revision actually checked out
- `bitbake --version`
- `devtool --help`
- `bitbake-layers show-layers`
- resolved `DL_DIR` and `SSTATE_DIR`
- resolved workspace paths

## Common Failures And Workarounds

- **Host package missing:** Install the missing bootstrap package and rerun only the failed validation step.
- **Locale failure:** Generate/select a UTF-8 locale and reopen or re-source the environment.
- **Poky/OpenEmbedded clone moved upstream:** Use the recorded exact revision or canonical archive; do not switch to a floating branch.
- **Layer will not parse, `LAYERSERIES_COMPAT` unset:** This is expected until the Poky series is selected. Set it; do not delete the check.
- **Environment script changes directory unexpectedly:** Use the documented build directory explicitly and verify `TOPDIR` before continuing.
- **Layer not found:** Check `bblayers.conf`, the layer path, and `conf/layer.conf`; do not create duplicate layers as a workaround.
- **`DL_DIR` resolves somewhere else:** Stop. Artifacts landing outside `~/ai-platform/downloads` mean acquisition is not controlled, which is the failure this workflow exists to prevent.
- **Tempting shortcut — clone the component directly:** Not a workaround. A source acquired outside BitBake is NON-AUTHORITATIVE permanently and is never promoted.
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

Coder is a diagnostic/escalation path, not a bypass path. Coder may write and
review recipes and read errors. Coder may not perform the acquisition or the
build; those happen on the reference machine and nowhere else.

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

Acquiring a source outside this tree is never a deviation that can be approved
after the fact. The source is re-acquired through its recipe on the reference
machine, and that acquisition is the evidence.
