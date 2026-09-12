#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
source "$ROOT/scripts/lib/symo-common.sh"
OUT="$(new_evidence_dir host-toolchain)"
for c in gcc g++ ld as ldd; do require_cmd "$c"; done
gcc --version >"$OUT/gcc-version.txt"
g++ --version >"$OUT/gpp-version.txt"
ld --version >"$OUT/ld-version.txt"
as --version >"$OUT/as-version.txt"
ldd --version >"$OUT/ldd-version.txt" 2>&1 || true
gcc -dumpmachine >"$OUT/target-triple.txt"
gcc -v >"$OUT/gcc-configure.txt" 2>&1 || true
echo | gcc -E -Wp,-v - >"$OUT/gcc-include-search.txt" 2>&1 || true
gcc -print-search-dirs >"$OUT/gcc-search-dirs.txt" 2>&1 || true
if command -v dpkg-query >/dev/null 2>&1; then
  dpkg-query -W -f='${binary:Package}	${Version}	${Source}
' gcc g++ binutils libc6 libc6-dev >"$OUT/debian-packages.tsv" 2>&1 || true
fi
( cd "$OUT" && sha256sum ./* 2>/dev/null || true ) >"$OUT/evidence-sha256.txt"
note "Host toolchain capture complete: $OUT"
