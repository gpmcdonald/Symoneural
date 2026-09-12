# SyMoNeuRaL Build Stages And Hold Points

## Purpose

This is the authoritative development and commissioning sequence.

> Build the lowest reusable layer first, prove it, freeze its interface or artifact, then allow dependent components to integrate with it.

Planning checkmarks are not evidence.

## Authority

Technical architecture, source/build-policy, hold-point, and commissioning changes require Garrett's technical approval as defined in `Governance.md`.

Material commercial/licensing changes also require company commercial review before release.

## Immediate Risk Work

Before staged work, complete applicable items in `IMMEDIATE-ACTIONS.md`.

Credential rotation for current exposure does **not** wait for Stage -1.

# Stage -1 — Current-System Evidence Capture

The running system is a reference implementation, migration/evidence source, and regression oracle.

It is not automatically accepted rebuild source.

Capture:

- current services/processes and units
- engine binaries/hashes
- model/adapter identities/checksums/licenses
- API/UI behavior and measurements
- test results
- GPU lease/governor behavior
- persistent state and backup/offload paths
- current public/auth exposure
- known defects and lessons learned

Workflow:

`workflows/00a-current-system-reference/README.md`

Hold point: desired behavior, replaced behavior, migration-only artifacts, known defects, and current risks are distinguishable and tied to evidence.

# Stage 0.0 — Host Toolchain Record

Record the build boundary that bootstraps Stage 0:

```text
gcc --version
g++ --version
ld --version
as --version
ldd --version
```

Also record:

- Debian package versions for `gcc`, `g++`, `binutils`, `libc6`, `libc6-dev`
- target triple
- GCC configure line
- include/library search paths
- relevant build environment flags
- Debian package/source identities available from the host

Workflow:

`workflows/00-host-toolchain-record/README.md`

ADR:

`Architecture-Decisions.md` → ADR-006

Hold point: exact host toolchain identity is preserved. A later compiler/libc change invalidates Stage 1 evidence until re-run.

# Stage 0 — Controlled Build Foundation

## Acceptance Order Versus Bootstrap Provider

The stage arrows are **acceptance order**, not proof that early components were bootstrapped by a preceding controlled component.

| Stage | Component | Initial bootstrap provider | Acceptance role |
|---|---|---|---|
| 0.1 | CMake | Stage 0.0 host compiler/build path | controlled CMake |
| 0.2 | Ninja | Stage 0.0 host compiler/bootstrap path | controlled Ninja |
| 0.3 | GNU Make | Stage 0.0 host compiler | controlled Make |
| 0.4 | GNU M4 | host compiler + controlled/host Make | controlled M4 |
| 0.5 | Autoconf | controlled M4 where practical | controlled configure generation |
| 0.6 | Automake | controlled Autoconf/Make | controlled Makefile generation |
| 0.7 | Libtool | controlled Autotools/Make | library build support |
| 0.8 | pkgconf | recorded compiler/build fabric | metadata resolution |
| 0.9A | OpenSSL | controlled build fabric | TLS/crypto |
| 0.9B | zlib | controlled build fabric | compression |
| 0.9C | bzip2 | controlled build fabric | compression |
| 0.9D | XZ/liblzma | controlled build fabric | compression |
| 0.9E | libffi | controlled Autotools | `_ctypes` |
| 0.9F | SQLite | controlled build fabric | `_sqlite3` |
| 0.9G | ncurses | controlled Autotools/Make | curses + libedit prerequisite |
| 0.9H | libedit | controlled Autotools + ncurses | permissive line editing |
| 0.9I | Expat | controlled build fabric | XML parsing |
| 0.9J | zstd | controlled build fabric | optional compression |
| 0.10 | Controlled CPython | controlled dependency set | controlled Python |
| 0.11 | Meson | controlled CPython | controlled Meson |

## Source Acceptance Record

Every accepted third-party source records:

- canonical upstream
- selected release/revision
- immutable `SRC_URI`
- exact commit or archive digest
- license expression/file/checksum
- allowed-modification decision
- native build system
- build/runtime dependencies
- verification method
- verified by
- verified on
- evidence path

Machine-readable ledger:

`config/source-locks.tsv`

## 0.1 CMake

Planning selection: `4.4.3`.

Status: `Selected — upstream-current/stable status and source record rechecked at actual freeze time`.

## 0.2 Ninja

Planning selection: `1.13.2`.

Recorded commit: `3441b633c2fe2c494e958780ba0f4227b1327634`.

## 0.3–0.8 GNU / Autotools / pkgconf

Required integration:

```text
Make project                  → PASS
M4 nested macro expansion     → PASS
Autoconf configure generation → PASS
Automake Makefile generation  → PASS
Libtool shared/static consumer→ PASS
pkgconf controlled .pc lookup → PASS
```

Host-path leakage is a hold-point failure.

## Stage 0.9 — Controlled CPython Native Dependency Sub-Gate

### 0.9A OpenSSL

Planning selection: OpenSSL 3.5 LTS / 3.5.8.

The earlier simulated commit is rejected. Freeze requires canonical artifact/signature/hash and local license checksum.

### 0.9B zlib

Planning selection: 1.3.2.

Any digest in planning notes is re-derived from the canonical artifact before freeze.

### 0.9C bzip2

Planning selection: 1.0.8.

Canonical digest is re-derived locally before freeze.

### 0.9D XZ / liblzma

Planning selection: 5.8.3.

Multi-license source tree; exact built/installed file licensing must be mapped.

### 0.9E libffi

Planning selection: 3.8.0.

Recorded source commit: `12ffd1f9dc56fcea79d2f742f424301ae668d663`.

Recorded release digest remains evidence to recheck against the selected canonical artifact before final freeze.

### 0.9F SQLite

Exact version/source: `Pending`.

### 0.9G ncurses

Planning selection: 6.6.

Built before libedit so libedit cannot silently bind host curses/terminfo.

### 0.9H libedit

Planning selection: `3.1-20260512`.

Canonical archive hash/license checksum remain verification tasks.

GNU Readline is not the default initial dependency.

### 0.9I Expat

Exact version/source: `Pending`.

### 0.9J zstd

Optional until a defined requirement needs it.

## 0.10 Controlled CPython

Required modules/capabilities:

- `ssl`, `hashlib`
- `zlib`, `gzip`, `bz2`, `lzma`
- `ctypes`, `sqlite3`
- `asyncio`, `socket`, `select`, `multiprocessing`
- `venv`
- XML parsing
- controlled terminal/editing support where enabled

Hold point includes real TLS, ctypes C-library call, SQLite reopen, native-extension build/import, and reproducible rebuild.

## 0.11 Meson

```text
Controlled CPython
      ↓
Meson
      ↓
pkgconf
      ↓
Ninja
      ↓
Stage 0.0 recorded compiler/linker
      ↓
working executable
```

# Stage 1 — Controlled Build Fabric Self-Rebuild

Workflow:

`workflows/02a-stage1-self-rebuild/README.md`

Use isolated build state and the Stage 0 outputs to rebuild the accepted Stage 0 component set wherever the build system permits.

Compare:

- source identity
- dependency identity
- tool versions
- search/resolution paths
- tests
- artifacts where meaningful

Preferred strong result: byte-identical artifacts where upstream builds are reproducible.

Minimum acceptance:

```text
same selected sources
same selected dependency set
same selected versions
same required tests
no unintended host dependency resolution
```

Only then:

`STAGE 0/1 BUILD FOUNDATION: VERIFIED`

# Stage 2 — Parallel Core Tracks

## 2A `symoneural-api`

Freeze mock-first contracts for health, status, capabilities, jobs, errors, events, auth context, REST, SSE, WebSocket where required, and MCP/tool interfaces.

Source scaffold:

`development/symoneural-api/`

Local dependency-free contract demo:

`development/mock-control-plane/`

These are development artifacts, not Verified production builds.

## 2B GPU Baseline

Known driver reference: `615.71.09`.

Current-system secondary evidence reports:

- RTX 5070 Ti
- `sm_120`
- CUDA 12.8 (`cu128`)

Expected compute capability family: `12.0`.

Stage -1 must replace secondary review text with direct hardware/tool output.

Framework syntax (`12.0`, `12.0+PTX`, etc.) remains version-specific and must be confirmed.

The old speculative `10.0` value is rejected.

## 2C Frontend Foundation

Next.js / React / selected Vercel Chatbot lineage / shadcn/ui / XYFlow / Monaco against Stage 2A mocks first.

# Stage 3 — First Useful Runtimes

## 3A `symoneural-llm`

Before quantization/training/LoRA, one untouched model must have recorded source/license/checksum and must load, infer, stream, unload, reload, and report GPU/VRAM behavior.

## 3B `symoneural-ravencalc`

NumPy + SymPy + SyMoNeuRaL-owned deterministic math boundary.

## 3C `symoneural-cli`

Consumes SyMoNeuRaL API/MCP; no separate per-runtime integration sprawl.

# Stage 4 — Model Acquisition / Quantization

Preserve original model identity/checksum/license, baseline inference, conversion configuration/tool version, derived checksum, and derived verification.

# Stage 5 — Training / LoRA

Preserve base identity, dataset identity/rights, training config, framework versions, adapter checksum, evaluation, and load/unload compatibility.

# Stage 6 — Specialty Runtimes

## 6A Streamer

Server-side provider credential/API handling; HLS.js only handles supported HLS playback after an authorized URL/playlist exists.

## 6B Remix

Audio/DSP with service/content terms separated from source license.

## 6C Live

Hard barrier:

```text
GStreamer software pipeline PASS
      ↓
NVENC/NVDEC integration
```

## 6D Crypto

Hard barrier:

```text
generic Stratum V2 + simulator PASS
      ↓
vendor ASIC integration
```

# Stage 7 — Studio

Graph execution waits for stable lower-level contracts.

## Image Runtime Namespace Trigger

Review the `symoneural-image` namespace when the first owned image-serving API/runtime boundary is defined.

Mandatory review no later than Stage 7 Studio integration.

# Stage 8 — Robotics And Simulation

Generic schema → kinematics → 3D → planning → collision → simulated controller → manufacturer configuration → physical hardware.

Physical execution requires equivalent simulation success.

# Stage 9 — Late Tune

Only measured workloads justify custom driver/open-kernel patches, instrumentation, scheduler experiments, or workload-specific tuning.

# Stage 10 — Adaptive Fabric

Single-node semantics first; distributed routing/state/failover after.

# Stage 11 — Web / Public Ingress

Local system must remain fully usable without public ingress.

Public exposure requires a current Security Readiness gate.

# Cross-Cutting Readiness Gates

These are recurring gates, not late tasks.

| Gate | Workflow | Initial trigger | Re-run trigger | Mandatory before |
|---|---|---|---|---|
| Security | `90-security-readiness` | Stage -1 baseline | credential, route, auth/authz, command/tool, or exposure change | public ingress / unattended |
| Data/State | `91-data-state-backup` | first persistent-state inventory | state path/schema/storage/migration change | unattended / destructive migration |
| Testing Guards | `92-testing-guard-validation` | first critical guards | new/changed guard or regression | component `Verified` |
| Operations | `93-operations-readiness` | first persistent service | service/topology/monitoring/backup change | unattended |
| System DoD | `94-system-definition-of-done` | pre-commission | accepted scope change | commissioning |

## Negative-Control Acceptance Bar

Current-system secondary evidence reports 25 detections from 27 lease negative-control attempts.

Therefore the reference lease guard is **not fully proven** until the two misses are root-caused.

For critical guards:

- valid injected target defects must be detected 100%, or
- every miss must be explained and demonstrated not to represent an undetected target defect

# Stage 12 — Commissioning

Documents:

- `Commissioning.md`
- `System-Definition-of-Done.md`

Workflow:

`workflows/95-commissioning/README.md`

Sequence:

```text
Definition-of-Done candidate PASS
        ↓
local-only commissioning
        ↓
soak + recovery tests
        ↓
private/public exposure only if accepted scope requires it
        ↓
final security/operations/regression recheck
        ↓
COMMISSIONED
```

# Effort Budget And Escalation

A development session means one focused project work session within the operator's real 2-2-3 rotation.

These ranges are planning controls, not promises.

| Work | Expected sessions | Approx. calendar window | 2× review | 3× mandatory stop/review |
|---|---:|---:|---:|---:|
| Stage -1 | 2–4 | ~1 week | 8 | 12 |
| Stage 0.0 | 1–2 | <1 week | 4 | 6 |
| Stage 0.1–0.8 | 8–14 | ~2–4 weeks | 28 | 42 |
| Stage 0.9–0.11 | 10–18 | ~3–5 weeks | 36 | 54 |
| Stage 1 | 3–5 | ~1–2 weeks | 10 | 15 |
| Stage 2 | 8–16 | ~2–4 weeks | 32 | 48 |
| Stage 3 | 8–16 | ~2–4 weeks | 32 | 48 |
| Stage 4–5 | 6–14 | ~2–4 weeks | 28 | 42 |
| Stage 6 | 12–30 | parallel / multi-week | 60 | 90 |
| Stage 7 | 8–18 | multi-week | 36 | 54 |
| Stage 8 | 12–30 | multi-week | 60 | 90 |
| Stage 9 | evidence-driven | only when justified | case-by-case | case-by-case |
| Stage 10 | 10–24 | multi-week | 48 | 72 |
| Stage 11 | 4–10 | ~1–3 weeks | 20 | 30 |
| Stage 12 | 4–8 | ~1–2 weeks | 16 | 24 |

At 2×: stop expanding scope and review the dominant blocker.

At 3×: stop the affected path. Garrett must explicitly authorize continuation or architecture/tooling deviation, and the decision must be recorded.
