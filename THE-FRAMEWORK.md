# The Framework

> **One record. Several readers. A test asserting they agree.**

This document names the architectural idiom SyMoNeuRaL was already using and
had never written down. Naming it is not a formality. Until it had a name it
was copy-pasted; now it is a library, and the copies can be checked against
each other.

Implementation: [`symoneural-canon/`](symoneural-canon/). Standard library
only, no network, no build step.

---

## Where it came from

The pattern had been applied independently five times before anyone noticed it
was one pattern:

- `ops/PORTS.tsv` with `apps/ports.py`
- `ops/RUNTIMES.tsv` with `apps/runtimes.py`
- `apps/ratelimits.py`
- `restore/manifests/*.tsv` with `restore/lib/`
- the system and licence tables, designed the same way before a line of them
  was written

Five implementations of one idea is not reuse. It is five places for the same
bug, and no way to notice that two of them disagree about the same fact.

## The five rules, restated as things a machine can enforce

**1. The record is hand-maintained and machine-readable. The Markdown is the
rendering, never the record.**

A fact lives in exactly one TSV file. Every document that mentions it is
generated. There is no second place to update, so there is no second place to
forget.

**2. Measurements are not stored.**

A stale figure is impossible when there is nowhere to keep one. A measured
column is declared in the schema and *rejected* if it appears in the record
file; it is read off the machine at report time or not at all. When it cannot
be read, the report says `unavailable` and names the command that failed. It
is never replaced by a remembered number.

This is the rule with a scar behind it: a projected VRAM figure was once
written in the voice of a measurement, on a system whose entire argument is
that its numbers are measured. The framework makes that particular mistake
unavailable.

**3. Generated output carries a check that fails when it is out of date.**

`symon-canon check` compares bytes. Editing a generated document does not
change anything except which file is now wrong.

**4. The reader refuses rather than guesses.**

This is the rule that needed a library, because it needed a type. A cell is in
one of three states, and collapsing the last two is the failure mode:

    VALUE     the record carries an answer
    PENDING   the record declares that nobody knows yet
    ABSENT    the column does not apply to this row

`ports.delegated()` already refused to report a surface delegated without a
port, because the wrong answer would have 404'd a live surface and sent the
operator to the routing layer to debug a data problem. That instinct is now
the default everywhere: an unknown cell is neither equal nor unequal to
anything, so it cannot fall through an `else` branch and become a confident
string.

Asking the canon which rebuild namespace inherits image generation returns:

```
Refused: symoneural-diffuse has no declared rebuild namespace. This is an
open architecture decision, not a lookup failure.
```

That is ADR-005, enforced instead of described.

**5. A check that cannot fail is a bug.**

Every guard declares at least one negative control: a defect, stated in words,
injected into a copy of the canon. `symon-canon prove` fails if the guard does
not fire. A guard with no control is not a weak guard; it is a `vacuous-guard`
finding and it fails the suite.

Six vacuous guards have shipped in this project's history. That class of defect
is now caught by construction rather than by noticing.

## What this replaces

Rules that used to live in prose, and therefore could not run:

| Written down as | Now |
|---|---|
| "Do not classify Braiins as simply GPL" | licence classification is *derived* from the recorded SPDX expression and compared to the recorded class |
| "ComfyUI is GPL-3.0, the earlier LGPLv3 classification was wrong" | a guard, with the misclassification as its negative control |
| "ViewComfy is AGPL-3.0, not MIT" | the same guard, second control |
| The ten-step source acceptance rule | `no-approval-without-acceptance`; nothing is approved with an outstanding step, and the ledger prints what each source is still missing |
| "Push GPL dependencies out of the core" | `obligation-stays-out-of-owned-code`, which fires on the *integration boundary*, not on the licence alone |
| "A backup you have never restored from is not a backup" | `backup-untested`, and a reader that refuses to report recoverability from the backup half alone |
| "Decisions only you can make" | 31 rows with owners, priorities and next steps, rendered to a document that cannot go stale |

## What it found on its first run

```
== records ==
   7 records, 161 rows: schema, types and references agree
== guards ==
   backup-untested   state[models-original]: is backed up, and the restore is recorded as NO
== negative controls ==
   13 controls: every guard was watched go red against the defect it claims to catch
== views ==
   6 views match their records
AGREE: FAIL
```

One red, and it is a true one: the upstream weights are recorded as backed up
and nothing has ever been restored from them. Decisions B2 and B3 said that in
prose. Now it is said on every run.

Alongside it, 424 declared unknowns across 161 rows — the honest size of what
is not yet known, enumerable for the first time:

```
$ symon-canon pending
-- current-runtimes --
  symoneural-diffuse   Successor   Which rebuild namespace inherits this. PENDING is an open decision.
  symoneural-project   Successor   ...
  symoneural-listen    Successor   ...
```

Three runtimes are running right now with nowhere to land in the rebuild. That
was not hidden — it was spread across a registry, an ADR and a graph, with no
object that held all three.

## Why not something else

The system-convergence question was genuinely open, and the answer is the same
for the record framework:

- **NixOS** does declare the machine and make it so, reproducibly, with
  rollback. It is the right idea and the wrong time: it means rebuilding a box
  whose four engines are hand-built CUDA binaries with RUNPATH quirks that
  Nix's isolation would fight at every step.
- **Ansible** is playbooks, YAML, Jinja and its own Python dependency for
  roughly thirty rows on one machine — heavier than the thing it replaces.
- **This** reuses the idiom already proven five times in this repository, which
  matters more than any individual tool choice, and gets most of what NixOS
  gives for a small fraction of the cost.

The instinct that "there is nothing else like this" is right about one layer —
the GPU lease with eviction and drain floors is genuinely unusual. It is not
right about HTTP serving, proxying, testing or packaging, where the existing
tools fit and the cost of replacing them is the whole project.

The framework worth building was the one already written five times and not yet
named. It is named now.

## Using it

```bash
cd symoneural-canon
./symon-canon agree      # the suite
./symon-canon pending    # what is not known
./symon-canon show sources --where Classification=strong-copyleft
python3 -m unittest discover -s tests
```

See [`symoneural-canon/README.md`](symoneural-canon/README.md) for the full
command list and for how to add a record.
