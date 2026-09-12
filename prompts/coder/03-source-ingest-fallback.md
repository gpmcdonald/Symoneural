# Coder Fallback Prompt — Recipe And devtool Source Ingest

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/03-source-ingest/README.md`

## Objective

Create or update recipes for approved upstream sources and place only sources that need inspection/modification into `devtool` workspaces.

## Prerequisites

- Stage 0/1 build foundation verified
- canonical source and license records exist
- SyMoNeuRaL-owned runtime repositories are distinguishable from third-party dependencies

## Required Hold Point

Every ingested workspace maps back to an authoritative recipe/source record, and `devtool status` contains only intentionally managed workspaces.

## Evidence That Must Be Preserved

- recipe path
- `SRC_URI` and `SRCREV`/archive hash
- `LIC_FILES_CHKSUM`
- BitBake fetch/unpack output
- `devtool status`
- workspace path ↔ recipe mapping

## Known Failure Classes Already Considered

- **`devtool add` cannot infer recipe:** Create the recipe manually from the known source/build system rather than using a vague or incorrect URL.
- **Workspace already exists:** Inspect the existing workspace; do not delete it automatically. Reuse or explicitly reconcile it.
- **Wrong branch or detached source:** The exact commit/archive is authoritative. Branch membership is secondary when `nobranch=1` is used intentionally.
- **Transitive dependency missing from `devtool status`:** That is not automatically an error. Dependencies may remain recipe-managed unless direct modification is required.
- **Lockfile treated as source project:** Remove that false workspace and keep the lockfile in its owning application repository.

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
03-source-ingest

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
