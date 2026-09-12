#!/usr/bin/env bash
set -euo pipefail
SYMO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
die(){ echo "ERROR: $*" >&2; exit 1; }
note(){ echo "==> $*"; }
require_cmd(){ command -v "$1" >/dev/null 2>&1 || die "Required command not found: $1"; }
timestamp_utc(){ date -u +"%Y%m%dT%H%M%SZ"; }
new_evidence_dir(){ local w="$1"; local d="$SYMO_ROOT/evidence/$w/$(timestamp_utc)"; mkdir -p "$d"; printf '%s
' "$d"; }
