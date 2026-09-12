# SyMoNeuRaL Automation Blueprint

## Purpose

Automation reproduces documented workflows. It does not replace the workflow README or weaken its hold point.

## Script Conventions

### Orchestration / Shared Scripts

```text
scripts/symo-*.sh
```

### One Workflow

```text
workflows/<workflow-id>/run.sh
```

Top-level orchestration calls per-workflow scripts rather than duplicating workflow logic.

## Four Paths

```text
Long-Hand Method
      ↓ failure
Script Method
      ↓ failure
Documented Workarounds
      ↓ failure
Coder Fallback
      ↓
re-run original hold point
```

## Implemented Safe Scripts

- `scripts/symo-doc-audit.py`
- `scripts/symo-current-system-capture.sh`
- `scripts/symo-host-toolchain-record.sh`
- `scripts/symo-workflow.sh`
- `scripts/symo-master-orchestrator.sh`
- `scripts/symo-commission-preflight.sh`
- `scripts/demo-contract-slice.sh`

These scripts are deliberately conservative:

- no destructive Git cleanup
- no automatic public exposure
- no automatic credential rotation
- no automatic driver/kernel modification
- no floating source versions
- no fake advancement past `PENDING` locks

## Build Scripts

The original five-script plan remains as wrappers/intent:

1. workspace bootstrap
2. Stage 0 toolchain
3. CPython sub-gate
4. source ingest
5. master orchestrator

In v6, unverified build mutations remain blocked until source locks and recipes are complete.

## Cross-Cutting Gates

Automation knows workflows 90–95, but trigger timing is controlled by `Build-Stages.md`.

## Evidence Convention

```text
evidence/<workflow>/<UTC timestamp>/
```

Evidence is append-oriented.

## Machine-Readable Controls

- `config/source-locks.tsv`
- `config/effort-budget.tsv`
- `config/state-inventory.tsv`
