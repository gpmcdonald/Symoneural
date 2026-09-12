#!/usr/bin/env bash
# SPDX-License-Identifier: LicenseRef-SyMoNeuRaL-Proprietary
# Copyright (c) 2026 SymonSays LLC. All rights reserved.
#
# claude-retirement-finalize — the authoritative post-exit Claude backup. BACKUP ONLY.
#
# WHY THIS EXISTS AND WHY IT MUST NOT RUN FROM INSIDE CLAUDE
#
# A running Claude process cannot truthfully capture its own final transcript or the writes
# it makes while shutting down. Any backup taken while it is alive is therefore
# pre-quiescent by construction, however carefully it is verified. This script refuses to
# run until nothing Claude-owned is executing, which is the only condition under which the
# result can be called authoritative.
#
# IT NEVER DELETES, MOVES, UNINSTALLS OR PURGES ANYTHING.
#
# It produces a staging tree, a ZIP, an external checksum sidecar, a purge ALLOWLIST and a
# PRESERVE list. The purge is the owner's separate, later, manual decision. There is no code
# path in this file that removes a Claude file.
#
#   Run it from a normal shell AFTER /exit, once `pgrep` shows nothing:
#       /home/google/claude-retirement-finalize-20260908-050000.sh
#
#   Non-mutating self-checks, safe to run any time (used from inside Claude to test it):
#       /home/google/claude-retirement-finalize-20260908-050000.sh --preflight
set -uo pipefail

MYSELF="$(readlink -f "$0")"
LOCK=/home/google/.claude-retirement-finalizer.lock
PRESERVE_ALWAYS=(
  /home/google/Symoneural/.private/claude-backups/20260908-035459/staging
  /home/google/Symoneural/.private/claude-backups/20260908-035459/claude-backup-20260908-035459.zip
  /home/google/Symoneural/.private/claude-backups/20260908-035459/claude-backup-20260908-035459.zip.sha256
)

die() { printf 'FATAL: %s\n' "$*" >&2; printf 'CLAUDE_FINAL_BACKUP_READY=NO\n'; exit 1; }
say() { printf '%s\n' "$*"; }

# ============================================================ 1. refuse while Claude lives
#
# Matched by executable path and by process name, because either alone misses a case: a
# renamed binary keeps its path, and a wrapper keeps the name. `pgrep -f` on this script's
# own name is excluded explicitly -- otherwise the finalizer detects itself and never runs.
claude_processes() {
    ps -eo pid,comm,args --no-headers 2>/dev/null | awk -v me="$$" '
        $1 == me { next }
        /claude-retirement-finalize/ { next }
        /\/\.local\/share\/claude\/versions\// { print; next }
        /\/\.local\/bin\/claude/ { print; next }
        $2 == "claude" { print; next }
        /[Cc]laude[ -]?[Dd]esktop/ { print; next }
        /claude_desktop/ { print; next }
    '
}

zip_jobs() {
    ps -eo pid,args --no-headers 2>/dev/null \
      | grep -E '[z]ip .*claude|[r]sync .*claude-backup' | grep -v retirement-finalize || true
}

preflight() {
    local bad=0
    say "=== preflight (non-mutating) ==="

    local procs; procs="$(claude_processes)"
    if [ -n "$procs" ]; then
        say "  BLOCKED: Claude-owned processes are still running:"
        printf '%s\n' "$procs" | sed 's/^/    /'
        bad=1
    else
        say "  ok: no Claude Code, Claude Desktop or Claude-owned process is running"
    fi

    local jobs; jobs="$(zip_jobs)"
    if [ -n "$jobs" ]; then
        say "  BLOCKED: a backup or archive job is still running:"
        printf '%s\n' "$jobs" | sed 's/^/    /'
        bad=1
    else
        say "  ok: no archive job in flight"
    fi

    if [ -e "$LOCK" ]; then
        local owner; owner="$(cat "$LOCK" 2>/dev/null || echo '?')"
        if kill -0 "$owner" 2>/dev/null; then
            say "  BLOCKED: another finalizer is active (pid $owner)"
            bad=1
        else
            say "  note: a stale lock from pid $owner is present and will be reclaimed"
        fi
    else
        say "  ok: no other finalizer is active"
    fi

    # sockets are a live-session tell that a bare process scan can miss
    local socks; socks="$(find /run/user/"$(id -u)"/cc-socks -type s 2>/dev/null | wc -l)"
    if [ "${socks:-0}" -gt 0 ]; then
        say "  BLOCKED: $socks Claude session socket(s) still present in cc-socks"
        bad=1
    else
        say "  ok: no live session sockets"
    fi

    say "  ok: the pre-migration checkpoint is preserved and never touched by this script:"
    local p
    for p in "${PRESERVE_ALWAYS[@]}"; do
        if [ -e "$p" ]; then say "      present  $p"; else say "      MISSING  $p"; bad=1; fi
    done

    if [ "$bad" -eq 0 ]; then say "  PREFLIGHT=PASS"; else say "  PREFLIGHT=BLOCKED"; fi
    return "$bad"
}

if [ "${1:-}" = "--preflight" ]; then preflight; exit $?; fi

preflight || die "preflight refused; nothing was written. Exit Claude and re-run."

# ============================================================ 2. lock and stage
printf '%s' "$$" > "$LOCK" || die "cannot take the lock at $LOCK"
trap 'rm -f "$LOCK"' EXIT

TS="$(date +%Y%m%d-%H%M%S)"

# OUTPUT LOCATION -- changed 2026-09-08 on the owner's instruction. This used to stage at
# /home/google/claude-final-backup-$TS and drop the ZIP beside it at the top of the home
# directory. It now writes under the canonical private recovery root, so the final Claude
# backup is INSIDE the tree the reset archive carries rather than a sibling of it that
# somebody has to remember to include.
#
# .private/ is gitignored (/.private/ in .gitignore), so nothing here can dirty the
# repository or be committed by accident.
#
# The parent must exist before staging: this script runs after Claude has exited, and a
# mkdir failure at that point is unrecoverable without a human, so it is checked.
BASE="/home/google/Symoneural/.private/claude-backups/$TS"
ROOT="$BASE/staging"
ZIP="$BASE/claude-final-backup-$TS.zip"
[ -d /home/google/Symoneural/.private ] || \
    die "the private recovery root is missing: /home/google/Symoneural/.private"
mkdir -p "$BASE" || die "cannot create $BASE"
chmod 0700 "$BASE" /home/google/Symoneural/.private/claude-backups \
    /home/google/Symoneural/.private 2>/dev/null || true
[ -e "$ROOT" ] && die "staging directory $ROOT already exists; never reuse one"
[ -e "$ZIP" ]  && die "archive $ZIP already exists; never reuse one"

RFS="$ROOT/rootfs"; META="$ROOT/metadata"
mkdir -p "$RFS" "$META/git" || die "cannot create staging"
chmod 0700 "$ROOT"

INV="$META/INVENTORY.tsv"; EXC="$META/EXCLUSIONS.tsv"
ALLOW="$META/PURGE-ALLOWLIST.txt"; KEEP="$META/PRESERVE-LIST.txt"
ERRLOG="$ROOT/copy-errors.log"; : > "$ERRLOG"

printf 'TYPE\tCLASS\tORIGINAL_PATH\tBACKUP_PATH\tOWNER\tGROUP\tMODE\tSIZE\tMTIME\tARCHIVED\tREASON\n' > "$INV"
printf 'PATH\tCLASS\tREASON\n' > "$EXC"

FAILURES=0
fail() { printf 'FAILURE: %s\n' "$*" >&2; FAILURES=$((FAILURES+1)); }

inv() { # path class archived reason
    local p="$1" c="$2" a="$3" r="$4" t bp
    if   [ -L "$p" ]; then t=link
    elif [ -d "$p" ]; then t=dir
    elif [ -S "$p" ]; then t=socket
    elif [ -e "$p" ]; then t=file
    else t=missing; fi
    bp=-; [ "$a" = YES ] && bp="rootfs${p}"
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$t" "$c" "$p" "$bp" \
        "$(stat -c %U -- "$p" 2>/dev/null || echo -)" \
        "$(stat -c %G -- "$p" 2>/dev/null || echo -)" \
        "$(stat -c %a -- "$p" 2>/dev/null || echo -)" \
        "$(stat -c %s -- "$p" 2>/dev/null || echo 0)" \
        "$(stat -c %y -- "$p" 2>/dev/null | cut -d. -f1 || echo -)" \
        "$a" "$r" >> "$INV"
    [ -n "$r" ] || fail "inventory row for $p has an empty reason"
}
excl() { printf '%s\t%s\t%s\n' "$1" "$2" "$3" >> "$EXC"
         [ -n "$3" ] || fail "exclusion for $1 has an empty reason"; }

# `-a` implies `-l`, so a symlink is copied AS a symlink and never followed. `--no-links`
# is deliberately NOT used. An earlier backup in this series lost 99% of its files to a
# nonexistent rsync flag whose error was sent to /dev/null, so stderr is captured and the
# exit status is checked.
copy() {
    local src="$1"; shift
    [ -e "$src" ] || [ -L "$src" ] || return 1
    local rc
    if [ -d "$src" ] && [ ! -L "$src" ]; then
        local args=(-a); local ex
        for ex in "$@"; do args+=(--exclude="$ex"); done
        rsync "${args[@]}" --relative "/./${src#/}" "$RFS/" 2>>"$ERRLOG"; rc=$?
    else
        mkdir -p "$RFS$(dirname -- "$src")" 2>>"$ERRLOG"
        cp -a -- "$src" "$RFS$(dirname -- "$src")/" 2>>"$ERRLOG"; rc=$?
    fi
    [ "$rc" -eq 0 ] || [ "$rc" -eq 23 ] || [ "$rc" -eq 24 ]
}

take() { # path class reason [excludes...]
    local p="$1" c="$2" r="$3"; shift 3
    if [ ! -e "$p" ] && [ ! -L "$p" ]; then
        inv "$p" "$c" NO "not present at finalize time"
        excl "$p" "$c" "not present at finalize time"
        return
    fi
    if copy "$p" "$@"; then inv "$p" "$c" YES "$r"
    else inv "$p" "$c" NO "copy failed; see copy-errors.log"
         excl "$p" "$c" "copy failed"
         fail "copy failed for $p"; fi
}

say ""
say "=== staging into $ROOT ==="

# ---- Claude Code state -----------------------------------------------------------------
take /home/google/.claude CLAUDE_CODE_STATE "Claude Code user state: sessions, memory, plugins, history"
for f in /home/google/.claude.json /home/google/.claude.json.backup; do
    take "$f" CLAUDE_CODE_STATE "Claude Code configuration and authentication state"
done
for f in /home/google/.claude.json.tmp.*; do
    [ -e "$f" ] && take "$f" CLAUDE_CODE_STATE "configuration temp file present at finalize"
done

# ---- installed versions, before any removal --------------------------------------------
take /home/google/.local/bin/claude CLAUDE_CODE_INSTALL "launcher (symlink preserved as a symlink)"
for v in 2.1.228 2.1.231 2.1.236; do
    take "/home/google/.local/share/claude/versions/$v" CLAUDE_CODE_INSTALL \
         "installed Claude Code version $v, archived before removal"
done
# anything else that appeared under versions/
for d in /home/google/.local/share/claude/versions/*; do
    [ -d "$d" ] || continue
    case "$(basename "$d")" in 2.1.228|2.1.231|2.1.236) continue ;; esac
    take "$d" CLAUDE_CODE_INSTALL "additional installed version found at finalize time"
done

# ---- Claude Desktop, treated separately ------------------------------------------------
# Inventoried completely enough for the owner to decide, but its 12 GB of VM images and
# ~1.2 GB of Chromium caches are regenerated by the application and carry no configuration.
DESK_EX=( "vm_bundles/" "Cache/" "Code Cache/" "GPUCache/" "DawnGraphiteCache/"
          "DawnWebGPUCache/" "component_crx_cache/" "ShaderCache/" )
take /home/google/.config/Claude CLAUDE_DESKTOP_STATE \
     "Claude Desktop state; regenerable caches excluded by name" "${DESK_EX[@]}"
for e in "${DESK_EX[@]}"; do
    p="/home/google/.config/Claude/${e%/}"
    [ -e "$p" ] && { inv "$p" CLAUDE_DESKTOP_CACHE NO "regenerable application cache"
                     excl "$p" CLAUDE_DESKTOP_CACHE "regenerated on next start; no configuration, no unique work"; }
done

# ---- retained project .claude sources ---------------------------------------------------
while IFS= read -r d; do
    [ -n "$d" ] || continue
    case "$d" in "$ROOT"*) continue ;; esac
    take "$d" PROJECT_CLAUDE_SOURCE "project-local Claude configuration retained for this backup"
done < <(find /home/google -type d -name '.claude' \
             -not -path '/home/google/.claude/*' \
             -not -path '/home/google/.config/Claude/*' 2>/dev/null | sort)

while IFS= read -r f; do
    [ -n "$f" ] || continue
    take "$f" PROJECT_CLAUDE_SOURCE "CLAUDE.md project instruction file"
done < <(find /home/google -type f -name 'CLAUDE.md' 2>/dev/null | sort)

# ---- migration manifest and git state ---------------------------------------------------
for m in /home/google/.claude/scratch/*/MIGRATION-MANIFEST*.tsv; do
    [ -e "$m" ] && take "$m" MIGRATION_MANIFEST "source-to-destination disposition ledger"
done

REPO=/home/google/Symoneural
if [ -d "$REPO/.git" ]; then
    {
        echo "repository: $REPO"
        echo "branch:     $(git -C "$REPO" rev-parse --abbrev-ref HEAD 2>/dev/null)"
        echo "HEAD:       $(git -C "$REPO" rev-parse HEAD 2>/dev/null)"
        echo "root:       $(git -C "$REPO" rev-list --max-parents=0 HEAD 2>/dev/null | tail -1)"
        echo "commits:    $(git -C "$REPO" rev-list --count HEAD 2>/dev/null)"
        echo; echo "--- status --short"; git -C "$REPO" status --short 2>/dev/null
        echo; echo "--- worktree list --porcelain"; git -C "$REPO" worktree list --porcelain 2>/dev/null
        echo; echo "--- stash list"; git -C "$REPO" stash list 2>/dev/null
        echo; echo "--- branches"; git -C "$REPO" branch -a 2>/dev/null
        echo; echo "--- tags"; git -C "$REPO" tag 2>/dev/null
        echo; echo "--- fsck"; git -C "$REPO" fsck --no-progress 2>&1 | head -40
    } > "$META/git/symoneural.txt" 2>/dev/null
fi

# ---- runtime and process records --------------------------------------------------------
printf 'PATH\tTYPE\tOWNER\tGROUP\tMODE\n' > "$META/runtime-sockets.tsv"
while IFS= read -r s; do
    [ -n "$s" ] || continue
    printf '%s\tsocket\t%s\t%s\t%s\n' "$s" "$(stat -c %U -- "$s" 2>/dev/null)" \
        "$(stat -c %G -- "$s" 2>/dev/null)" "$(stat -c %a -- "$s" 2>/dev/null)" \
        >> "$META/runtime-sockets.tsv"
    excl "$s" RUNTIME_SOCKET "live kernel object, not a copyable file"
done < <(find /run/user/"$(id -u)" -maxdepth 5 -type s 2>/dev/null | sort)

ps -eo pid,ppid,user,lstart,etime,comm,args --no-headers 2>/dev/null \
  | grep -Ei '[c]laude|[a]nthropic|[m]cp' > "$META/processes.txt" || true
env | cut -d= -f1 | grep -Ei 'CLAUDE|ANTHROPIC|MCP' | sort -u \
  > "$META/environment-variable-names.txt" || true      # NAMES only, never values

{
    echo "=== type -a claude"; type -a claude 2>/dev/null
    echo; echo "=== resolved"; for x in $(which -a claude 2>/dev/null | sort -u); do
        r="$(readlink -f "$x")"
        echo "  $x -> $r"
        echo "    $(file -b "$r" 2>/dev/null)"
        echo "    sha256 $(sha256sum "$r" 2>/dev/null | cut -d' ' -f1)"
    done
    echo; echo "=== versions present"; ls -1 /home/google/.local/share/claude/versions 2>/dev/null
    echo; echo "=== npm";  npm -g ls --depth=0 2>/dev/null | grep -Ei 'claude|anthropic' || echo none
    echo; echo "=== pip";  python3 -m pip list 2>/dev/null | grep -Ei 'claude|anthropic' || echo none
    echo; echo "=== dpkg"; dpkg -l 2>/dev/null | grep -Ei 'claude|anthropic' || echo none
    echo; echo "install method: native (~/.local/bin/claude -> ~/.local/share/claude/versions/<v>)"
} > "$META/installations.txt" 2>&1

# ============================================================ 3. purge allowlist / preserve
# INFORMATION ONLY. This script performs no removal.
#
# The lists are NOT generated here. They are authored files, reviewed before this runs:
#
#   /home/google/claude-purge-allowlist-20260908.txt
#   /home/google/claude-preserve-list-20260908.txt
#
# An earlier draft of this script built them at runtime, which meant the owner could not
# read them until after the backup had already been taken -- exactly backwards for a list
# whose whole purpose is to be reviewed before anything is removed. They are now copied in
# and their digests recorded, so the archive proves which version of the lists it shipped
# with. If either is missing, that is a FAILURE: a verified backup with no purge plan
# invites somebody to improvise one.
SRC_ALLOW=/home/google/claude-purge-allowlist-20260908.txt
SRC_KEEP=/home/google/claude-preserve-list-20260908.txt

for f in "$SRC_ALLOW" "$SRC_KEEP"; do
    if [ ! -f "$f" ]; then
        fail "required list missing: $f"
        continue
    fi
    cp -a -- "$f" "$META/" 2>>"$ERRLOG" || fail "cannot copy $f into the archive"
    inv "$f" PURGE_PLAN YES "authored purge plan, copied verbatim into this archive"
done

[ -f "$SRC_ALLOW" ] && cp -a -- "$SRC_ALLOW" "$ALLOW" 2>/dev/null
[ -f "$SRC_KEEP" ]  && cp -a -- "$SRC_KEEP"  "$KEEP"  2>/dev/null

# The final archive and its sidecar must be on the preserve list, and cannot be until they
# exist. Appended here rather than left to the owner to remember.
{
    echo ""
    echo "# ---- 10. Appended by the finalizer at $(date --iso-8601=seconds) ------------"
    echo "# The archive this run produced, and its external checksum. Both, not just the ZIP."
    echo "$ZIP"
    echo "$ZIP.sha256"
    echo "$ROOT"
} >> "$KEEP"

# Refuse to ship a plan that would delete the recovery path.
if [ -f "$ALLOW" ]; then
    while IFS= read -r line; do
        case "$line" in ''|\#*) continue ;; esac
        for keep in "${PRESERVE_ALWAYS[@]}" "$ZIP"; do
            [ "$line" = "$keep" ] && fail "the allowlist names a preserved path: $line"
        done
    done < "$ALLOW"
fi

# ============================================================ 4. failure conditions
[ -s "$ERRLOG" ] && fail "copy errors were recorded in $ERRLOG"
DUPES=$(awk -F'\t' 'NR>1{print $3}' "$INV" | sort | uniq -d | head -5)
[ -n "$DUPES" ] && fail "duplicate inventory paths: $(echo "$DUPES" | tr '\n' ' ')"
awk -F'\t' 'NR>1 && $11==""' "$INV" | grep -q . && fail "an inventory row has no reason"

# ============================================================ 5-13. seal, in this order
chmod -R go-rwx "$ROOT" 2>/dev/null
chmod 0700 "$ROOT"

ARCH_FILES=$(find "$RFS" -type f 2>/dev/null | wc -l)
ARCH_DIRS=$(find "$RFS" -type d 2>/dev/null | wc -l)
DISCOVERED=$(( $(wc -l < "$INV") - 1 ))
EXCLUDED=$(( $(wc -l < "$EXC") - 1 ))

# BACKUP.json is finalised BEFORE the ZIP and never contains the ZIP's own hash: a file
# cannot hold the digest of an archive that contains it. The digest goes in the sidecar.
cat > "$META/BACKUP.json" <<JSON
{
  "kind": "claude-retirement-final",
  "timestamp": "$(date --iso-8601=seconds)",
  "hostname": "$(hostname)",
  "user": "$(id -un)",
  "kernel": "$(uname -sr)",
  "quiescent": true,
  "quiescence_basis": "no Claude Code, Claude Desktop, Claude-owned child, archive job, other finalizer, or live session socket was present at start",
  "discovered_path_count": $DISCOVERED,
  "archived_file_count": $ARCH_FILES,
  "archived_directory_count": $ARCH_DIRS,
  "excluded_count": $EXCLUDED,
  "archive_path": "$ZIP",
  "archive_sha256_recorded_in": "$(basename "$ZIP").sha256",
  "preserved_pre_migration_backup": "/home/google/Symoneural/.private/claude-backups/20260908-035459/claude-backup-20260908-035459.zip",
  "purge_performed": false
}
JSON

( cd "$ROOT" && find . -type f ! -name SHA256SUMS -print0 | sort -z \
    | xargs -0 sha256sum > SHA256SUMS ) || die "cannot write SHA256SUMS"
SHA_BAD=$( cd "$ROOT" && sha256sum -c SHA256SUMS 2>/dev/null | grep -cv ': OK$' )
[ "${SHA_BAD:-1}" -eq 0 ] || fail "SHA256SUMS did not verify ($SHA_BAD failures)"

# exact staged inventory: path AND type, so the comparison below is not merely a count
( cd "$ROOT" && find . -printf '%y\t%p\n' | sort ) > "$META/STAGED-PATHS.tsv"

( cd "$(dirname "$ROOT")" && zip -q -r -1 -y "$ZIP" "$(basename "$ROOT")" ) \
    || die "zip failed"
chmod 0600 "$ZIP"

unzip -t "$ZIP" >/dev/null 2>&1 || fail "unzip -t reported a damaged archive"

# ZIP inventory compared EXACTLY against staging, entry by entry
unzip -Z1 "$ZIP" 2>/dev/null | sed "s|^$(basename "$ROOT")|.|" | sed 's|/$||' | sort -u \
    > "$META/ZIP-PATHS.txt"
awk -F'\t' '{print $2}' "$META/STAGED-PATHS.tsv" | sed 's|/$||' | sort -u \
    > "$META/STAGED-PATHS-ONLY.txt"
if ! diff -q "$META/STAGED-PATHS-ONLY.txt" "$META/ZIP-PATHS.txt" >/dev/null; then
    diff "$META/STAGED-PATHS-ONLY.txt" "$META/ZIP-PATHS.txt" > "$META/ZIP-STAGING-DIFF.txt"
    fail "ZIP contents differ from staging; see metadata/ZIP-STAGING-DIFF.txt"
fi

sha256sum "$ZIP" > "$ZIP.sha256" || die "cannot write the sidecar"
chmod 0600 "$ZIP.sha256"
( cd "$(dirname "$ZIP")" && sha256sum -c "$(basename "$ZIP").sha256" >/dev/null 2>&1 ) \
    || fail "the external sidecar did not verify"

# Nothing below changes the staging tree or the ZIP.
say ""
say "BACKUP_ROOT=$ROOT"
say "ZIP_PATH=$ZIP"
say "ZIP_SHA256=$(cut -d' ' -f1 "$ZIP.sha256")"
say "ZIP_SIZE=$(du -h "$ZIP" | cut -f1)"
say "ZIP_MODE=$(stat -c %a "$ZIP")"
say "STAGING_MODE=$(stat -c %a "$ROOT")"
say "DISCOVERED_PATHS=$DISCOVERED"
say "ARCHIVED_FILES=$ARCH_FILES"
say "EXCLUDED_ITEMS=$EXCLUDED"
say "PURGE_ALLOWLIST=$ALLOW"
say "PRESERVE_LIST=$KEEP"
say "PRE_MIGRATION_BACKUP_PRESERVED=$( [ -e /home/google/Symoneural/.private/claude-backups/20260908-035459/claude-backup-20260908-035459.zip ] && echo YES || echo NO )"
say "FAILURES=$FAILURES"

if [ "$FAILURES" -eq 0 ]; then
    say "CLAUDE_FINAL_BACKUP_READY=YES"
    exit 0
fi
say "CLAUDE_FINAL_BACKUP_READY=NO"
say "Unprotected or unverified items are listed in:"
say "  $INV  (ARCHIVED=NO rows)"
say "  $EXC"
say "  $ERRLOG"
say "All evidence is preserved. Nothing was deleted."
exit 1
