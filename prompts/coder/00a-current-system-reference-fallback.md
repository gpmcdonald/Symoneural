# Coder Fallback Prompt — Stage -1 — Current-System Reference Capture

## When To Use

Use only after:

1. Long-Hand Method failed
2. Script Method failed
3. documented workarounds failed

## Workflow

`workflows/00a-current-system-reference/README.md`

## Objective

Capture the running system's evidence, measurements, known failures, and migration/reference artifacts before the rebuild reaches the same subsystems.

## Prerequisites

- applicable preceding hold points are satisfied or explicitly identified as unresolved
- required source/configuration identity is known
- prior evidence is preserved

## Required Hold Point

Current behavior, evidence, defects, state locations, security gaps, and migration/reference status are documented without treating current binaries as accepted rebuild artifacts.

## Evidence That Must Be Preserved

- service inventory
- binary hashes
- model manifest
- test results
- performance measurements
- known-defect list
- state/backup map

## Known Failure Classes Already Considered

- **Service inventory incomplete:** Use system/user service listings plus process/socket inspection; record unknowns rather than guessing.
- **Binary provenance unknown:** Hash and archive the binary as reference evidence, then mark source provenance unresolved.
- **Model metadata missing:** Record file identity/checksum and locate the source/license record before treating it as migratable.
- **Secret exposure discovered:** Do not copy the secret into evidence; rotate it and record only the remediation status.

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
00a-current-system-reference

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
