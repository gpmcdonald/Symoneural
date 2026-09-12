# Coder Fallback Prompt — Workspace Bootstrap

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/00-workspace-bootstrap/README.md`

## Objective

Create the controlled Debian/BitBake/devtool workspace without treating SyMoNeuRaL as a Yocto image or distribution.

## Prerequisites

- Debian Trixie host
- working network access for source acquisition
- enough local storage for downloads, workdirs, and build artifacts
- selected OpenEmbedded/Poky tooling revision recorded before acceptance

## Required Hold Point

`bitbake --version` and `devtool --help` work from the initialized environment, the workspace paths exist, and no runtime source has been modified.

## Evidence That Must Be Preserved

- host prerequisite check output
- tooling repository/revision
- `bitbake --version`
- `devtool --help`
- resolved workspace paths
- active layer list

## Known Failure Classes Already Considered

- **Host package missing:** Install the missing bootstrap package and rerun only the failed validation step.
- **Locale failure:** Generate/select a UTF-8 locale and reopen or re-source the environment.
- **Poky/OpenEmbedded clone moved upstream:** Use the recorded exact revision or canonical archive; do not switch to a floating branch.
- **Environment script changes directory unexpectedly:** Use the documented build directory explicitly and verify `TOPDIR` before continuing.
- **Layer not found:** Check `bblayers.conf`, the layer path, and `conf/layer.conf`; do not create duplicate layers as a workaround.
- **License policy blocks accepted build tools:** Do not apply a blanket GPL/AGPL ban. Review the specific component and recipe instead.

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
00-workspace-bootstrap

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
