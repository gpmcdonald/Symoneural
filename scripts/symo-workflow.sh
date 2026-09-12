#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WF="${1:?workflow id required}"; shift || true
MODE="${1:---preflight}"
case "$WF" in
  00a-current-system-reference)
    [[ "$MODE" == --execute ]] && exec "$ROOT/scripts/symo-current-system-capture.sh"
    echo "Preflight: safe capture available with --execute; no secrets are intentionally collected.";;
  00-host-toolchain-record)
    [[ "$MODE" == --execute ]] && exec "$ROOT/scripts/symo-host-toolchain-record.sh"
    echo "Preflight: host-toolchain capture available with --execute.";;
  00-workspace-bootstrap)
    exec "$ROOT/scripts/symo-init-workspace.sh" "$MODE";;
  01-stage0-toolchain|02-cpython-subgate|02a-stage1-self-rebuild|03-source-ingest)
    exec "$ROOT/scripts/symo-stage0-preflight.sh";;
  04-symoneural-api|06-frontend-shell|09-symoneural-cli)
    python3 -m unittest discover -s "$ROOT/development/tests" -v
    echo "Development contract tests passed. This is mock/scaffold evidence only.";;
  05-gpu-baseline)
    OUT="$ROOT/evidence/gpu-baseline/$(date -u +%Y%m%dT%H%M%SZ)"; mkdir -p "$OUT"
    if command -v nvidia-smi >/dev/null 2>&1; then nvidia-smi >"$OUT/nvidia-smi.txt" 2>&1 || true; nvidia-smi --query-gpu=name,driver_version,memory.total,pci.bus_id,compute_cap --format=csv,noheader >"$OUT/query.txt" 2>&1 || true; else echo "BLOCKED: nvidia-smi missing"; exit 2; fi
    echo "GPU reference evidence written to $OUT. CUDA/PyTorch execution tests remain required.";;
  90-security-readiness)
    python3 "$ROOT/scripts/symo-doc-audit.py"; echo "Security preflight only. Credential rotation is manual; no secret values should enter this package.";;
  92-testing-guard-validation)
    python3 -m unittest discover -s "$ROOT/development/tests" -v; echo "Mock contract positive/negative controls passed; production guards remain separate.";;
  95-commissioning)
    exec "$ROOT/scripts/symo-commission-preflight.sh";;
  99-master-orchestrator)
    exec "$ROOT/scripts/symo-master-orchestrator.sh" "$MODE";;
  *)
    python3 "$ROOT/scripts/symo-doc-audit.py"
    echo "Workflow $WF: preflight only in v6. Follow workflows/$WF/README.md for long-hand execution.";;
esac
