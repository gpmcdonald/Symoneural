#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
source "$ROOT/scripts/lib/symo-common.sh"
MODE="${1:---preflight}"
CFG="$ROOT/config/project.env"
[[ -f "$CFG" ]] && source "$CFG"
SYMO_WORKSPACE="${SYMO_WORKSPACE:-$HOME/ai-platform}"
POKY_URL="${POKY_URL:-PENDING}"
POKY_REV="${POKY_REV:-PENDING}"
case "$MODE" in
  --preflight)
    for c in git python3 tar patch make; do command -v "$c" >/dev/null 2>&1 || echo "MISSING: $c"; done
    echo "Workspace: $SYMO_WORKSPACE"
    echo "Poky URL: $POKY_URL"
    echo "Poky revision: $POKY_REV"
    [[ "$POKY_URL" != PENDING && "$POKY_REV" != PENDING ]] || echo "BLOCKED: select exact Poky URL/revision before clone."
    ;;
  --execute)
    [[ "$POKY_URL" != PENDING && "$POKY_REV" != PENDING ]] || die "POKY_URL/POKY_REV are PENDING. Copy config/project.env.example to config/project.env and set verified values first."
    mkdir -p "$SYMO_WORKSPACE"/{downloads,sstate-cache,src,build}
    if [[ ! -d "$SYMO_WORKSPACE/src/poky/.git" ]]; then git clone --no-checkout "$POKY_URL" "$SYMO_WORKSPACE/src/poky"; fi
    git -C "$SYMO_WORKSPACE/src/poky" fetch --all --tags
    git -C "$SYMO_WORKSPACE/src/poky" checkout --detach "$POKY_REV"
    echo "Workspace source checkout complete. Follow workflows/00-workspace-bootstrap/README.md for environment/layer configuration."
    ;;
  *) die "Usage: $0 [--preflight|--execute]";;
esac
