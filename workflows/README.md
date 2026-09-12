# SyMoNeuRaL Workflow Index

## Required Structure

Every workflow contains prerequisites, hold point, long-hand method, script method, evidence, failure/workarounds, Coder fallback, deviation rule, and `run.sh`.

## Four Execution Paths

```text
Long-Hand → Script → Workarounds → Coder → re-run hold point
```

## Ordered Workflows

- [`00a-current-system-reference`](00a-current-system-reference/README.md) — Stage -1 — Current-System Reference Capture
- [`00-host-toolchain-record`](00-host-toolchain-record/README.md) — Stage 0.0 — Host Toolchain Record
- [`00-workspace-bootstrap`](00-workspace-bootstrap/README.md) — Workspace Bootstrap
- [`01-stage0-toolchain`](01-stage0-toolchain/README.md) — Stage 0.1–0.8 Build Toolchain
- [`02-cpython-subgate`](02-cpython-subgate/README.md) — Stage 0.9–0.11 Controlled CPython Sub-Gate
- [`02a-stage1-self-rebuild`](02a-stage1-self-rebuild/README.md) — Stage 1 — Controlled Build Fabric Self-Rebuild
- [`03-source-ingest`](03-source-ingest/README.md) — Recipe And devtool Source Ingest
- [`04-symoneural-api`](04-symoneural-api/README.md) — Stage 2A — symoneural-api
- [`05-gpu-baseline`](05-gpu-baseline/README.md) — Stage 2B — GPU Baseline
- [`06-frontend-shell`](06-frontend-shell/README.md) — Stage 2C — Frontend Shell
- [`07-symoneural-llm`](07-symoneural-llm/README.md) — Stage 3A — symoneural-llm
- [`08-symoneural-ravencalc`](08-symoneural-ravencalc/README.md) — Stage 3B — symoneural-ravencalc
- [`09-symoneural-cli`](09-symoneural-cli/README.md) — Stage 3C — symoneural-cli
- [`10-model-acquisition-quantization`](10-model-acquisition-quantization/README.md) — Stage 4 — Model Acquisition And Quantization
- [`11-training-lora`](11-training-lora/README.md) — Stage 5 — Training And LoRA
- [`12-symoneural-streamer`](12-symoneural-streamer/README.md) — Stage 6A — symoneural-streamer
- [`13-symoneural-remix`](13-symoneural-remix/README.md) — Stage 6B — symoneural-remix
- [`14-symoneural-live`](14-symoneural-live/README.md) — Stage 6C — symoneural-live
- [`15-symoneural-crypto`](15-symoneural-crypto/README.md) — Stage 6D — symoneural-crypto
- [`16-symoneural-studio`](16-symoneural-studio/README.md) — Stage 7 — symoneural-studio
- [`17-robotics-simulation`](17-robotics-simulation/README.md) — Stage 8 — Robotics And Simulation
- [`18-symoneural-tune-late`](18-symoneural-tune-late/README.md) — Stage 9 — Late symoneural-tune
- [`19-symoneural-adaptive-fabric`](19-symoneural-adaptive-fabric/README.md) — Stage 10 — symoneural-adaptive-fabric
- [`20-symoneural-web`](20-symoneural-web/README.md) — Stage 11 — symoneural-web
- [`90-security-readiness`](90-security-readiness/README.md) — Security Readiness
- [`91-data-state-backup`](91-data-state-backup/README.md) — Data / State / Backup Readiness
- [`92-testing-guard-validation`](92-testing-guard-validation/README.md) — Testing Guard Validation
- [`93-operations-readiness`](93-operations-readiness/README.md) — Operations Readiness
- [`94-system-definition-of-done`](94-system-definition-of-done/README.md) — System Definition Of Done
- [`95-commissioning`](95-commissioning/README.md) — Stage 12 — Commissioning
- [`99-master-orchestrator`](99-master-orchestrator/README.md) — Master Orchestration Workflow

## Cross-Cutting Gates

Workflows 90–94 are recurring gates. Their triggers are defined in `../Build-Stages.md`. Workflow 95 is commissioning.

## Coder Prompts

`../prompts/coder/README.md`
