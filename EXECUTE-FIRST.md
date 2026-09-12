# Execute First — SyMoNeuRaL v6

This is the safest starting point after extracting the package.

## 0. Read Immediate Actions

```text
IMMEDIATE-ACTIONS.md
```

If credentials are known or suspected exposed, rotate them before public-network work.

## 1. Audit The Package

```bash
python3 scripts/symo-doc-audit.py
```

Expected:

```text
DOC AUDIT: PASS
```

## 2. Capture The Current Running System

```bash
./workflows/00a-current-system-reference/run.sh --execute
```

This capture intentionally avoids environment dumps, credential stores, and shell history.

Review the new files under `evidence/current-system/` before sharing them externally.

## 3. Record The Host Toolchain Boundary

```bash
./workflows/00-host-toolchain-record/run.sh --execute
```

## 4. Run The Safe Development Contract Demo

```bash
./scripts/demo-contract-slice.sh
```

This runs only a local standard-library mock control plane and CLI test. It does **not** claim Core Bring-Up or production API verification.

## 5. Run Master Preflight

```bash
./scripts/symo-master-orchestrator.sh --preflight
```

This reports unresolved source locks and other blockers without changing the machine.

## 6. Read The Acquisition Policy Before Any Source Work

```text
Acquisition-Policy.md
```

There is one acquisition path. BitBake fetches every upstream into
`~/ai-platform/downloads` on the reference machine. A source cloned or compiled
anywhere else is research, is marked `NON-AUTHORITATIVE`, and is never promoted
into the build — including when it built cleanly.

## 7. Work Stage 0 From The Workflow READMEs

Start with:

```text
workflows/00-workspace-bootstrap/README.md
workflows/01-stage0-toolchain/README.md
workflows/02-cpython-subgate/README.md
workflows/02a-stage1-self-rebuild/README.md
```

Every workflow has:

1. long-hand method
2. script method
3. documented failures/workarounds
4. Coder fallback method

## Important

Any source record containing `PENDING` in `config/source-locks.tsv` is not frozen.

Do not replace pending digests with guessed values.
