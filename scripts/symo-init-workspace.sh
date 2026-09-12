#!/usr/bin/env bash
# Create the one controlled tree on the reference machine.
#
# This script is the only sanctioned way to lay out ~/ai-platform. It creates
# every top-level directory, pins Poky, installs meta-symoneural from this
# repository, and writes the BitBake conf that makes downloads/ and
# sstate-cache/ the sole acquisition target.
#
# See Acquisition-Policy.md. Fetching and building are BitBake's job on the
# reference machine, not this script's and not a container's.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
source "$ROOT/scripts/lib/symo-common.sh"
MODE="${1:---preflight}"
CFG="$ROOT/config/project.env"
[[ -f "$CFG" ]] && source "$CFG"

SYMO_WORKSPACE="${SYMO_WORKSPACE:-$HOME/ai-platform}"
SYMO_POKY="${SYMO_POKY:-$SYMO_WORKSPACE/poky}"
SYMO_LAYER_NAME="${SYMO_LAYER_NAME:-meta-symoneural}"
SYMO_LAYER="${SYMO_LAYER:-$SYMO_WORKSPACE/$SYMO_LAYER_NAME}"
SYMO_BUILD="${SYMO_BUILD:-$SYMO_WORKSPACE/build}"
SYMO_DOWNLOADS="${SYMO_DOWNLOADS:-$SYMO_WORKSPACE/downloads}"
SYMO_SSTATE="${SYMO_SSTATE:-$SYMO_WORKSPACE/sstate-cache}"
POKY_URL="${POKY_URL:-PENDING}"
POKY_REV="${POKY_REV:-PENDING}"

TOPLEVEL=(poky meta-symoneural build downloads sstate-cache sources workspaces evidence logs)

case "$MODE" in
  --preflight)
    echo "Workspace:      $SYMO_WORKSPACE"
    echo "Poky:           $SYMO_POKY"
    echo "Layer:          $SYMO_LAYER"
    echo "DL_DIR:         $SYMO_DOWNLOADS"
    echo "SSTATE_DIR:     $SYMO_SSTATE"
    echo "Poky URL:       $POKY_URL"
    echo "Poky revision:  $POKY_REV"
    echo
    echo "Host bootstrap commands:"
    for c in git python3 tar patch make gawk diffstat chrpath cpio zstd lz4; do
      if command -v "$c" >/dev/null 2>&1; then echo "  ok      $c"; else echo "  MISSING $c"; fi
    done
    echo
    if [[ "$(locale charmap 2>/dev/null || true)" == "UTF-8" ]]; then
      echo "  ok      UTF-8 locale"
    else
      echo "  MISSING UTF-8 locale (BitBake requires one)"
    fi
    echo
    for d in "${TOPLEVEL[@]}"; do
      if [[ -e "$SYMO_WORKSPACE/$d" ]]; then echo "  exists  $SYMO_WORKSPACE/$d"; else echo "  absent  $SYMO_WORKSPACE/$d"; fi
    done
    echo
    if [[ "$POKY_URL" == PENDING || "$POKY_REV" == PENDING ]]; then
      echo "BLOCKED: select the exact Poky URL and revision before clone."
      echo "         Copy config/project.env.example to config/project.env and set"
      echo "         verified values. A floating branch is not a pinned revision."
      echo "         Selecting the revision is a source-policy decision (Governance.md)."
    else
      echo "Ready. Run with --execute to create the tree."
    fi
    ;;

  --execute)
    [[ "$POKY_URL" != PENDING && "$POKY_REV" != PENDING ]] || \
      die "POKY_URL/POKY_REV are PENDING. Copy config/project.env.example to config/project.env and set verified values first."

    note "Creating controlled tree at $SYMO_WORKSPACE"
    for d in "${TOPLEVEL[@]}"; do mkdir -p "$SYMO_WORKSPACE/$d"; done

    note "Pinning Poky at $POKY_REV"
    if [[ ! -d "$SYMO_POKY/.git" ]]; then
      git clone --no-checkout "$POKY_URL" "$SYMO_POKY"
    fi
    git -C "$SYMO_POKY" fetch --all --tags
    git -C "$SYMO_POKY" checkout --detach "$POKY_REV"

    note "Installing $SYMO_LAYER_NAME from the repository"
    # The layer is version-controlled in this repository and mirrored into the
    # workspace. The repository copy is the source of truth; edits belong there.
    mkdir -p "$SYMO_LAYER"
    tar -C "$ROOT/meta-symoneural" -cf - . | tar -C "$SYMO_LAYER" -xf -

    note "Writing BitBake configuration"
    mkdir -p "$SYMO_BUILD/conf"
    cat >"$SYMO_BUILD/conf/site.conf" <<EOF
# Written by symo-init-workspace.sh. BitBake owns acquisition: every fetched
# artifact lands in DL_DIR and nowhere else. See Acquisition-Policy.md.
DL_DIR = "$SYMO_DOWNLOADS"
SSTATE_DIR = "$SYMO_SSTATE"
EOF

    if [[ ! -f "$SYMO_BUILD/conf/bblayers.conf" ]]; then
      cat >"$SYMO_BUILD/conf/bblayers.conf" <<EOF
POKY_BBLAYERS_CONF_VERSION = "2"
BBPATH = "\${TOPDIR}"
BBFILES ?= ""
BBLAYERS ?= " \\
  $SYMO_POKY/meta \\
  $SYMO_POKY/meta-poky \\
  $SYMO_LAYER \\
  "
EOF
    else
      note "bblayers.conf already exists; left untouched. Confirm $SYMO_LAYER is listed."
    fi

    note "Recording tooling evidence"
    OUT="$(new_evidence_dir workspace-bootstrap)"
    {
      echo "workspace=$SYMO_WORKSPACE"
      echo "poky_url=$POKY_URL"
      echo "poky_rev_requested=$POKY_REV"
      echo "poky_rev_actual=$(git -C "$SYMO_POKY" rev-parse HEAD)"
      echo "layer=$SYMO_LAYER"
      echo "dl_dir=$SYMO_DOWNLOADS"
      echo "sstate_dir=$SYMO_SSTATE"
      echo "host=$(uname -a)"
    } >"$OUT/workspace.txt"

    echo
    note "Tree created. Remaining steps are interactive and belong to you:"
    cat <<EOF

  cd $SYMO_WORKSPACE
  source poky/oe-init-build-env build
  bitbake --version          | tee $SYMO_WORKSPACE/evidence/bitbake-version.txt
  devtool --help             | tee $SYMO_WORKSPACE/evidence/devtool-help.txt
  bitbake-layers show-layers | tee $SYMO_WORKSPACE/evidence/layers.txt

Then acquisition, per Acquisition-Policy.md:

  bitbake <component> -c fetch
  bitbake <component> -c unpack
  $ROOT/scripts/symo-verify-acquisition.sh <component>

EOF
    ;;

  *) die "Usage: $0 [--preflight|--execute]";;
esac
