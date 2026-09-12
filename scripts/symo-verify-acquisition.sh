#!/usr/bin/env bash
# Verify a component AFTER BitBake has fetched and unpacked it.
#
#   bitbake <component> -c fetch
#   bitbake <component> -c unpack
#   scripts/symo-verify-acquisition.sh <component>
#
# This runs on the reference machine and verifies what is actually on that
# machine's disk. It reads nothing from upstream and re-derives nothing from a
# remote. If the artifact is not in DL_DIR, acquisition did not happen through
# BitBake and the component is not part of the build.
#
# See Acquisition-Policy.md.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
source "$ROOT/scripts/lib/symo-common.sh"
CFG="$ROOT/config/project.env"
[[ -f "$CFG" ]] && source "$CFG"

COMPONENT="${1:?component name required, e.g. ninja}"

SYMO_WORKSPACE="${SYMO_WORKSPACE:-$HOME/ai-platform}"
SYMO_DOWNLOADS="${SYMO_DOWNLOADS:-$SYMO_WORKSPACE/downloads}"
SYMO_BUILD="${SYMO_BUILD:-$SYMO_WORKSPACE/build}"
LICENCES="$ROOT/meta-symoneural/licences.tsv"
LOCKS="$ROOT/config/source-locks.tsv"

[[ -d "$SYMO_DOWNLOADS" ]] || die "DL_DIR does not exist: $SYMO_DOWNLOADS. Run symo-init-workspace.sh --execute first."
[[ -f "$LICENCES" ]] || die "missing $LICENCES"

OUT="$(new_evidence_dir "acquisition/$COMPONENT")"
note "Verifying $COMPONENT; evidence -> $OUT"

fail=0

# ---- 1. the artifact must be in DL_DIR ---------------------------------
note "DL_DIR artifacts"
mapfile -t artifacts < <(find "$SYMO_DOWNLOADS" -maxdepth 2 -iname "*${COMPONENT}*" -not -name '*.done' -not -name '*.lock' 2>/dev/null | sort)
if [[ ${#artifacts[@]} -eq 0 ]]; then
  echo "ABSENT: nothing matching '$COMPONENT' in $SYMO_DOWNLOADS" | tee "$OUT/downloads.txt"
  echo "        The component was not acquired by BitBake. A copy obtained any" >>"$OUT/downloads.txt"
  echo "        other way is NON-AUTHORITATIVE and is not promoted." >>"$OUT/downloads.txt"
  fail=1
else
  : >"$OUT/downloads.txt"
  for a in "${artifacts[@]}"; do
    if [[ -f "$a" ]]; then
      printf '%s  %s\n' "$(sha256sum "$a" | cut -d' ' -f1)" "${a#"$SYMO_DOWNLOADS"/}" >>"$OUT/downloads.txt"
    else
      printf '%-64s  %s\n' "(directory — git fetch)" "${a#"$SYMO_DOWNLOADS"/}" >>"$OUT/downloads.txt"
    fi
  done
  cat "$OUT/downloads.txt"
fi

# ---- 2. locate the unpacked tree ---------------------------------------
note "Unpacked source"
UNPACKED="$(find "$SYMO_BUILD/tmp/work" -maxdepth 4 -type d -name "${COMPONENT}-*" 2>/dev/null | head -1 || true)"
if [[ -z "$UNPACKED" ]]; then
  echo "ABSENT: no unpacked tree for $COMPONENT under $SYMO_BUILD/tmp/work" | tee "$OUT/unpacked.txt"
  echo "        Run: bitbake $COMPONENT -c unpack" >>"$OUT/unpacked.txt"
  fail=1
else
  echo "$UNPACKED" | tee "$OUT/unpacked.txt"
fi

# ---- 3. licence files, md5 AND sha256, against licences.tsv ------------
note "Licence verification"
: >"$OUT/licences.txt"
rows=0
while IFS=$'\t' read -r comp stage rev file md5 sha method on; do
  [[ "$comp" == "Component" ]] && continue
  [[ "$comp" == "$COMPONENT" ]] || continue
  rows=$((rows+1))
  if [[ -z "$UNPACKED" ]]; then
    echo "SKIP  $file — no unpacked tree to check against" >>"$OUT/licences.txt"
    fail=1
    continue
  fi
  target="$(find "$UNPACKED" -maxdepth 3 -name "$file" -type f 2>/dev/null | head -1 || true)"
  if [[ -z "$target" ]]; then
    echo "FAIL  $file — declared in licences.tsv, absent from the unpacked tree" >>"$OUT/licences.txt"
    fail=1
    continue
  fi
  am="$(md5sum "$target" | cut -d' ' -f1)"
  as="$(sha256sum "$target" | cut -d' ' -f1)"
  if [[ "$am" == "$md5" && "$as" == "$sha" ]]; then
    echo "OK    $file  md5=$am  sha256=$as" >>"$OUT/licences.txt"
  else
    echo "FAIL  $file" >>"$OUT/licences.txt"
    echo "        expected md5=$md5    sha256=$sha" >>"$OUT/licences.txt"
    echo "        actual   md5=$am     sha256=$as" >>"$OUT/licences.txt"
    echo "        STOP. Reconfirm the selected release before changing any" >>"$OUT/licences.txt"
    echo "        checksum. A licence checksum mismatch is a hold-point" >>"$OUT/licences.txt"
    echo "        failure, not a value to update." >>"$OUT/licences.txt"
    fail=1
  fi
done <"$LICENCES"
if [[ $rows -eq 0 ]]; then
  echo "ABSENT: $COMPONENT has no rows in meta-symoneural/licences.tsv" >>"$OUT/licences.txt"
  fail=1
fi
cat "$OUT/licences.txt"

# ---- 4. what the source lock still needs -------------------------------
note "Source lock state"
awk -F '\t' -v c="$COMPONENT" '
  NR==1 { for (i=1;i<=NF;i++) h[$i]=i; next }
  tolower($h["Component"]) ~ tolower(c) {
    printf "row %s  %s  version=%s  status=%s\n", $h["Stage"], $h["Component"], $h["Version"], $h["Status"]
    n=0
    for (col in h) if ($h[col]=="PENDING") { printf "  PENDING: %s\n", col; n++ }
    if (n==0) printf "  no PENDING fields\n"
  }' "$LOCKS" | tee "$OUT/source-lock.txt"

{
  echo "component=$COMPONENT"
  echo "host=$(uname -a)"
  echo "workspace=$SYMO_WORKSPACE"
  echo "dl_dir=$SYMO_DOWNLOADS"
  echo "date=$(date -Is)"
  echo "result=$([[ $fail -eq 0 ]] && echo PASS || echo FAIL)"
} >"$OUT/context.txt"

( cd "$OUT" && sha256sum ./* >SHA256SUMS 2>/dev/null || true )

echo
if [[ $fail -eq 0 ]]; then
  note "ACQUISITION VERIFY: PASS for $COMPONENT"
  echo "This verifies acquisition and licence identity only. It is not the"
  echo "component's build hold point, and it does not freeze the source lock."
else
  note "ACQUISITION VERIFY: FAIL for $COMPONENT"
  echo "Do not proceed to devtool or build. Do not update any checksum to make"
  echo "this pass."
  exit 1
fi
