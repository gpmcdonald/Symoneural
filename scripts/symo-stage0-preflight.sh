#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
source "$ROOT/scripts/lib/symo-common.sh"
python3 "$ROOT/scripts/symo-doc-audit.py"
echo "Required Stage 0 rows still containing PENDING fields:"
awk -F '	' 'NR>1 && $1 ~ /^0\./ && ($6=="PENDING" || $7=="PENDING" || $9=="PENDING") {print " -",$1,$2,"version=" $3}' "$ROOT/config/source-locks.tsv"
echo "Stage 0 automated build execution remains blocked until recipes/source locks are complete."
