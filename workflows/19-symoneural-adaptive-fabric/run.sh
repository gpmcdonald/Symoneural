#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
exec "$ROOT/scripts/symo-workflow.sh" "19-symoneural-adaptive-fabric" "$@"
