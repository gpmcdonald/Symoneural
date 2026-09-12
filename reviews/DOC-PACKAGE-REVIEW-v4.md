# Review — SyMoNeuRaL Documentation Package v4

Read all 61 files. **This is strong work**, and the discipline in it is the right discipline.
One gap is large enough to change everything downstream of it, so it comes first.

---

# 1. The gap: this package does not mention the machine that is running

Nowhere in 61 files does the existing system appear — not as a reference, not as a migration
source, not as a place to harvest evidence from.

**That box is not a prototype to be superseded. It is the only place where these are facts:**

| | measured |
|---|---|
| chat | 200 in 9.15 s, 8,326 MiB resident, LoRA applied |
| image | 200 in 14.1 s, 512×512, FLUX.1-schnell |
| the lease | 46 samples, 0 two-holder, 0 two-resident; negative control red on 25 of 27 |
| engines | four forked and rebuilding — `symoneural-listen` **sha256-identical** |
| training | 7B adapter measured at 8.39 GiB **and serving right now**; 27B measured fitting with 1.17 GiB spare |
| suite | 479 passing |
| GPU target | **sm_120, cu128** — measured on the actual 5070 Ti |

That last row is the clearest case. `Runtime-Registry.md` correctly refuses to freeze
`TORCH_CUDA_ARCH_LIST = "10.0"` without verification — **and the running machine already
answered it.** The plan is deferring a question the hardware has settled.

The same applies to roughly fifty findings in `docs/HANDOFF.md` that cost real time: the
`symoneural-diffuse` RUNPATH pinning CUDA 13.3 · `GGML_BACKEND_DL` having to stay off ·
`gpu-governor.sh with image` self-deadlocking · `pkill -f` matching the wrapper's own command
line · `AutoModelForCausalLM` random-initialising 852 of 853 tensors on the 27B · Debian
stripping `RECORD` so absence of a manifest is not evidence of provenance.

**Those are properties of this hardware and these upstreams. They are all still true in a
rebuilt system** — the rebuild just meets them again as bugs instead of as records.

### Recommendation 1 — add `Current-System.md`, and make it Stage −1

What runs today, measured, with the evidence. Then state the relationship explicitly:
**reference implementation**, **migration source**, or **to be replaced**. Any of the three is
defensible. Leaving it unsaid means the next person assumes the last one.

---

# 2. Stage 0 is disproportionate to the risk it addresses

Building CMake, Ninja, Make, M4, Autoconf, Automake, Libtool, pkgconf, OpenSSL, zlib, bzip2,
XZ, libffi, SQLite, libedit, ncurses, Expat, zstd, CPython and Meson from source — each with a
licence audit, a checksum freeze and a hold point — before one line of SyMoNeuRaL code.

OpenSSL alone with its test suite is a multi-day job. CPython with all those native deps is
another. **Stage 0 is weeks of full-time work for one operator on a 2-2-3 night rotation**,
and its output is functionally the compilers Debian already ships.

**What it buys is real: reproducibility and provenance.** But ask where the actual provenance
risk is on this system. It is not in `make`. It is in four engine binaries that exist only as
untracked build output, and in eleven model weights. **`BUILD-RECIPES.tsv` already gives
clean-rebuild evidence for the engines** — provenance achieved for the things that matter,
without rebuilding autotools.

### Three ways to get the same property, cheapest first

| | what it costs | what it gives |
|---|---|---|
| **Pin and checksum** — extend `BUILD-RECIPES.tsv`: URL, SHA-256, licence file, build command | days | reproducible *builds of what matters*, no new tooling |
| **Nix** | a learning curve, no toolchain rebuild | content-addressed store paths, full closures, **`meta.license` with SPDX on every package** — which also solves the licence ledger mechanically |
| **Stage 0 as written** | weeks | source-level control of the toolchain itself |

**Recommendation 2:** if the toolchain is genuinely part of the product, keep Stage 0 and say
why in one paragraph. If it is there for reproducibility, **Nix gets you more of it for less**,
and it gives the licence ledger for free.

---

# 3. The first working thing is very far away — and it already exists

Core Bring-Up (UI → API → LLM → model → streamed response) sits behind Stage 0, Stage 1 and
all three Stage 2 tracks. **That slice answered a request in 9.15 seconds yesterday.**

**Recommendation 3 — invert the order.** Make Core Bring-Up **Stage 1**, using the existing
engines and the existing model as the starting artifacts. Then apply this package's gates to it
component by component, replacing each with a from-source build **when that component's
provenance actually matters.**

Same destination. Working system the whole way, and each stage is validated against something
that already runs rather than against a spec.

---

# 4. BitBake — the right question, possibly the wrong tool

`System-Overview.md` is careful: *"SyMoNeuRaL is not being defined as a Yocto distribution or
image."* Good. But then BitBake is used purely for `SRC_URI` + `SRCREV` + `LIC_FILES_CHKSUM` —
source pinning with licence checksums.

That is a lot of machinery for that job. BitBake's value is cross-compilation, image assembly
and package feeds; **none of those are in the requirements.** And it brings `MACHINE`/`DISTRO`,
a sysroot model, and a task abstraction — the blueprint already has to explain away the first
of those as *"tooling configuration"*, which is honest and is also the tool telling you it is
not shaped for this.

**Recommendation 4:** state in one paragraph what BitBake gives that a lockfile or Nix does
not. If the answer is `LIC_FILES_CHKSUM`, note that Nix gives licence metadata across the
entire closure with one query, and a TSV gives it with none. **If there is a real reason, write
it down** — it is currently the largest unexplained choice in the package.

---

# 5. Five documents that are missing

For a package this thorough, the absences are conspicuous:

| missing | why it matters here specifically |
|---|---|
| **Security / threat model** | the running system has **unrotated exposed credentials**, a token with **no rate limit in front of command execution**, and a public site. `symoneural-web` gets a stage; the threat model gets nothing |
| **Operations** | `Build-Stages.md` ends at Stage 11. There is no Stage 12 — run it, watch it, back it up, recover it. **The current box was publicly dark for two weeks and nothing reported it** |
| **Data and state model** | where user state lives, what is backed up, what is disposable, what survives a rebuild. 49 GB of weights and a Drive offload already exist with no document |
| **Testing strategy** | hold points are per-stage pass/fail. **Nothing says a guard must be proven red against the defect it claims to catch** — which is the single best practice the existing system has, and it has caught the same failure class seven times |
| **Glossary** | the vocabulary is hard-won — surface · runtime · application · lease · holder · drain floor · rack row · delegated. `sigils` vs `sigil` is a real distinction with a test behind it |

---

# 6. What is genuinely excellent — keep these exactly as they are

**The verification semantics.** *"A planning checklist with `[✓]` markers is not enough."*
`Selected` / `Candidate` / `Verification Pending` before `Verified`. This is the most valuable
paragraph in the package.

**The reconciliation catching real errors.** XZ 5.8.4 does not exist. Autoconf moved to 2.73.
pkgconf advanced past 2.3.0. And it **discards a simulated commit SHA from planning text** —
catching a hallucinated hash and throwing it out is exactly right, and most people would not.

**The coder fallback prompts.** The non-negotiables — no `AUTOREV`, no floating branches, no
`git reset --hard`, no marking anything Built or Verified without evidence, a stop condition
for architecture and licence changes — are the best-written part of this package. The
nine-part required response shape is better than anything I have given your coder.

**The defensive gates**, every one of which is a lesson someone paid for: software GStreamer
before NVENC · untouched model loads, infers, streams, unloads *and reloads* before training ·
simulator before physical robot · stable local before distributed · local before public ingress.

**The licence boundary work.** Four tiers with weak-copyleft as an explicit boundary, and the
refusal to call `symoneural-live` "100% permissive" because GStreamer is LGPL and FFmpeg
depends on its build configuration. Correct, and unusually careful.

**Stage 0's ordering** is right, including Meson after CPython because Meson runs on Python —
a detail people get wrong.

---

# 7. Smaller items

- **`CMake 4.4.3` as "current upstream stable"** — your own rule says verify rather than
  record. It is stated as fact in `Build-Stages.md`; make it `Selected — pending verification`.
- **Effort estimates appear nowhere.** 12 stages, ~20 Stage-0 components, 22 workflows, one
  operator on nights. Add a rough figure per stage and, more importantly, **what happens if a
  stage takes three times as long** — that decision is better made now than at month four.
- **`symoneural-image` has no namespace.** `Runtime-Registry.md` says image generation is "a
  capability, not a thirteenth runtime" — but the running box has `image` and `sigils` as
  separate rack rows sharing `symoneural-diffuse`, with **separate governor lease names**
  (`image` and `sigil`). The current system disagrees with the plan; worth reconciling.
- **`Documentation-Reconciliation.md` will grow without bound.** It is a changelog. Give it a
  date-stamped structure now, or it becomes the file nobody reads.
- **No document owns the definition of done for the whole system.** Every stage has a hold
  point; the *system* does not. What makes SyMoNeuRaL finished, or good enough to run
  unattended?

---

# 8. If I changed three things

1. **Write `Current-System.md`** and state the relationship — reference, migration source, or
   replaced. Everything downstream depends on that answer and it is currently unstated.
2. **Move Core Bring-Up to Stage 1**, on the existing engines. Keep a working system
   throughout; replace components from source when each one's provenance earns it.
3. **Add the security and operations documents.** `symoneural-web` has a whole stage and
   "what happens when it breaks at 3am while I am at work" has nothing — and that is the
   failure you have actually had.

Everything else here is refinement. The verification discipline, the four-path escalation and
the coder prompts are good enough to keep as they are.
