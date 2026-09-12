#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
python3 "$ROOT/scripts/symo-doc-audit.py"
for f in Security-Threat-Model.md Operations.md Data-State-Model.md Testing-Strategy.md System-Definition-of-Done.md Commissioning.md; do [[ -f "$ROOT/$f" ]] || { echo "MISSING: $f"; exit 1; }; done
[[ -d "$ROOT/evidence/current-system" ]] || echo "BLOCKED: no Stage -1 evidence directory yet."
[[ -d "$ROOT/evidence/host-toolchain" ]] || echo "BLOCKED: no Stage 0.0 evidence directory yet."
echo "Commissioning preflight complete. This is not a commissioning PASS."
