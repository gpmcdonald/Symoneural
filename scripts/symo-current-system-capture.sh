#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
source "$ROOT/scripts/lib/symo-common.sh"
OUT="$(new_evidence_dir current-system)"
note "Writing non-secret current-system evidence to $OUT"
date -Is >"$OUT/date.txt" || true
uname -a >"$OUT/uname.txt" || true
if [[ -r /etc/os-release ]]; then cp /etc/os-release "$OUT/os-release"; fi
for c in gcc g++ ld as ldd python3 git cmake ninja make m4 autoconf automake libtool pkgconf; do
  if command -v "$c" >/dev/null 2>&1; then ("$c" --version 2>&1 || true) >"$OUT/${c//+/p}-version.txt"; fi
done
if command -v lspci >/dev/null 2>&1; then lspci -nn >"$OUT/lspci.txt" 2>&1 || true; fi
if command -v nvidia-smi >/dev/null 2>&1; then
  nvidia-smi >"$OUT/nvidia-smi.txt" 2>&1 || true
  nvidia-smi --query-gpu=name,driver_version,memory.total,pci.bus_id,compute_cap --format=csv,noheader >"$OUT/nvidia-smi-query.txt" 2>&1 || true
fi
if command -v systemctl >/dev/null 2>&1; then
  systemctl --no-pager --type=service --state=running >"$OUT/running-system-services.txt" 2>&1 || true
  systemctl --user --no-pager --type=service --state=running >"$OUT/running-user-services.txt" 2>&1 || true
fi
ps -eo pid,ppid,user,comm,args --sort=comm >"$OUT/processes.txt" 2>&1 || true
if command -v ss >/dev/null 2>&1; then ss -lntup >"$OUT/listening-sockets.txt" 2>&1 || true; fi
df -hT >"$OUT/filesystems.txt" 2>&1 || true
free -h >"$OUT/memory.txt" 2>&1 || true
cat >"$OUT/README.txt" <<EOF
This capture intentionally excludes environment-variable dumps, credential stores, shell history, and secret files.
Review captured files before sharing externally.
EOF
note "Current-system capture complete: $OUT"
