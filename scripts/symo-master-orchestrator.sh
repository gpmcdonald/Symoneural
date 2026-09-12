#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
MODE="${1:---preflight}"
case "$MODE" in
  --preflight)
    python3 "$ROOT/scripts/symo-doc-audit.py"
    "$ROOT/scripts/symo-stage0-preflight.sh"
    echo
    echo "Safe next steps:"
    echo "  ./workflows/00a-current-system-reference/run.sh --execute"
    echo "  ./workflows/00-host-toolchain-record/run.sh --execute"
    echo "  ./scripts/demo-contract-slice.sh"
    ;;
  --capture-reference) exec "$ROOT/workflows/00a-current-system-reference/run.sh" --execute;;
  --record-toolchain) exec "$ROOT/workflows/00-host-toolchain-record/run.sh" --execute;;
  --commission-preflight) exec "$ROOT/scripts/symo-commission-preflight.sh";;
  *) echo "Usage: $0 [--preflight|--capture-reference|--record-toolchain|--commission-preflight]" >&2; exit 2;;
esac
