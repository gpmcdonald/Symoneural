# symon-canon

> **One record. Several readers. A test asserting they agree.**

This is the named form of a pattern SyMoNeuRaL had already written five times by
hand — ports, runtimes, rate limits, restore manifests, and the system and
licence tables that were designed the same way before a line of them existed.
Each time it was copy-pasted it worked. Each time it was copy-pasted it could
not check itself against the other four.

The framework is the pattern with an object that holds all of them at once.

---

## The rules, and where each one lives in the code

| Rule | Enforced by |
|---|---|
| The record is hand-maintained and machine-readable. The Markdown is the rendering, never the record. | `record.py` parses TSV strictly; `render.py` writes Markdown and nothing reads it back |
| Measurements are not stored, so a stale figure is impossible by construction. | `Column(measured=True)` — a record file containing that column is refused at load |
| Generated output has a check that fails when it is out of date. | `symon-canon check`, byte-for-byte |
| The reader refuses rather than guesses. | `Cell.value` raises `Refused`; `Cell.is_()` is false for an unknown, so no `else` branch can absorb it |
| A check that cannot fail is a bug. | every guard carries a negative control; `symon-canon prove` injects the defect and fails if the guard stays green |

## Three cell states, not two

    VALUE     the record carries an answer
    PENDING   the record declares that nobody knows yet
    ABSENT    the column does not apply to this row

"We have not checked" and "this does not apply" are different facts, and a
reader that returns `""` for both has discarded the only information the
operator needed. The whole framework is built on keeping them apart:

```python
>>> current.successor("symoneural-diffuse")
Refused: symoneural-diffuse has no declared rebuild namespace. This is an
open architecture decision, not a lookup failure
```

That refusal is ADR-005. It used to be a paragraph; now it is a cell, and
`symon-canon pending` lists it next to the other 423 declared unknowns.

## Views versus reports

A **view** is a pure function of the records. The canon it receives refuses
probes, so its output depends only on files under version control — which is
what makes `check` mean anything. A **report** may read the machine, and is
printed, never written to a checked-in path.

That split is what lets "measurements are not stored" and "generated output is
checked" both be true at once, instead of one quietly defeating the other.

```
$ ./symon-canon report
  gpu.vram_total       unavailable — FileNotFoundError: nvidia-smi is not on PATH
                       how: nvidia-smi --query-gpu=memory.total
```

An unavailable measurement is reported as unavailable. It is never replaced by
a remembered number.

## Negative controls

```
$ ./symon-canon prove
PROVE: PASS (13 negative controls, every guard watched go red)
```

Each guard declares at least one defect it claims to catch. `prove` injects
each defect into a *copy* of the canon and fails if the guard does not fire. A
guard with no control is not a weak guard — it is a `vacuous-guard` finding and
it fails the suite.

```python
@guard("obligation-stays-out-of-owned-code",
       "Only permissive source may be compiled into SyMoNeuRaL-owned code.")
def _boundary(canon): ...

@_boundary.control("a GPL application core linked straight into owned code")
def _(canon):
    canon.mutate("sources", "obsproject/obs-studio", Boundary="proprietary-core")
```

## Commands

```
./symon-canon agree      # the suite: records, guards, controls, views
./symon-canon validate   # schema, types, enums, references
./symon-canon guards     # the rules, and what they say
./symon-canon prove      # every negative control
./symon-canon render     # write the views
./symon-canon check      # fail if a view is out of date
./symon-canon pending    # every declared unknown — the open questions
./symon-canon show sources --where Classification=strong-copyleft
./symon-canon schema     # the declared shape of every record
./symon-canon report     # measurements, read now, never stored
./symon-canon stats
```

Standard library only. No virtual environment, no network, no build step.

## The canon

Seven records, in `canon/records/`:

| Record | Rows | Holds |
|---|---:|---|
| `runtimes` | 12 | the rebuild runtime namespaces and their hold points |
| `current-runtimes` | 9 | the machine as it runs today, and what inherits it |
| `applications` | 20 | surfaces, their parents, and which runtime each sits on |
| `sources` | 61 | every upstream, its licence class, integration boundary and acceptance gaps |
| `source-locks` | 21 | the Stage 0 controlled toolchain and its freeze state |
| `state` | 7 | where state lives and whether it is provably recoverable |
| `decisions` | 31 | the open questions, their owners and their next steps |

Six generated documents in `canon/views/`. Editing one is pointless; `check`
compares bytes and the record wins.

`current-runtimes` is a separate record from `runtimes` on purpose. ADR-001
says the running system is a reference and not the new build, and two records
with a declared `Successor` between them makes that structural rather than
rhetorical — which is how the three runtimes with nowhere to land became
visible.

## What it found on first run

```
$ ./symon-canon agree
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

That red is correct and it is the point. The upstream weights are recorded as
backed up, and the restore has never been exercised — decisions B2 and B3.
The suite says so on every run now, instead of a sentence in a document saying
it once.

## Layout

```
symoneural-canon/
  src/symon_canon/     the framework — generic, knows nothing about SyMoNeuRaL
    cells.py           the three-valued cell
    schema.py          column and record declarations
    record.py          strict TSV loading
    canon.py           every record at once, plus cross-record validation
    reader.py          the base reader, and its refusals
    guard.py           guards and the negative-control harness
    probe.py           measurements, and honest unavailability
    render.py          views, and byte-exact staleness
    agree.py           the suite
    cli.py             symon-canon
  canon/               the SyMoNeuRaL instance
    schemas.py readers.py guards.py views.py
    records/*.tsv      the records
    views/*.md         generated
  tests/               52 tests, stdlib unittest
```

## Tests

```
python3 -m unittest discover -s tests
```

`tests/test_framework.py` builds deliberately broken canons and asserts the
machinery notices: a stored measurement, a ragged row, a dangling reference, a
hand-edited view, a guard with no control, and a control that injects nothing.

`tests/test_symoneural_canon.py` separates two things that must not be
confused — the canon being *sound* (always green) from the guards *reporting
findings* about the system (which may legitimately be red, and are ratcheted so
a new kind of violation cannot appear unnoticed).

## Adding a record

1. Declare it in `canon/schemas.py`.
2. Write `canon/records/<name>.tsv` by hand. Say `PENDING` where you do not
   know; a blank in a `declare` column is a silent hole and is rejected.
3. Add a reader in `canon/readers.py` for the question you actually ask, and
   make it refuse when the record cannot answer.
4. Add a guard in `canon/guards.py` for any rule you would otherwise write in
   prose — with the defect it catches, as a control.
5. Add a view in `canon/views.py` if a person needs to read it.
6. `./symon-canon render && ./symon-canon agree`.
