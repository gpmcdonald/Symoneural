"""The renderings.

Every document below is a function of the records and nothing else.  None of
them may read the machine: the canon a view receives refuses probes, so that
`symon-canon check` comparing bytes actually means something.

If a figure here is wrong, the record is wrong.  Editing the Markdown fixes
nothing and `check` will say so.
"""

from __future__ import annotations

from symon_canon import View, table

from readers import Applications, CurrentRuntimes, Decisions, Sources, SourceLocks, State

EDIT_NOTE = (
    "*This file is generated. Edit the record it names above, then run "
    "`symon-canon render`.*"
)


def _head(title: str, note: str) -> list[str]:
    return [f"# {title}", "", EDIT_NOTE, "", note, ""]


# ---------------------------------------------------------------- runtimes


def runtime_registry(canon) -> str:
    runtimes = canon["runtimes"]
    current = CurrentRuntimes(canon)
    out = _head(
        "SyMoNeuRaL Runtime Registry",
        "The named runtime namespaces of the rebuild, what gates each one, and "
        "which part of the running machine it inherits.",
    )

    rows = []
    for r in runtimes.sorted_by("Stage"):
        inherits = [c.key for c in current.inherited_by(r.key)]
        rows.append([
            f"`{r.key}`", r["Stage"].display(), r["Status"].display(),
            r["Purpose"].display(),
            ", ".join(f"`{i}`" for i in inherits) or "—",
        ])
    out += [table(["Runtime", "Stage", "Status", "Purpose", "Inherits from today"], rows), ""]

    homeless = current.homeless()
    out += ["## Running today with no declared successor", ""]
    if not homeless:
        out += ["Every running runtime names the rebuild namespace that inherits it.", ""]
    else:
        out += [
            "These are running now and no rebuild namespace has been declared for "
            "them. Each is an open architecture decision, not an oversight in "
            "this table.", "",
            table(["Runtime", "Status", "Why it is open"],
                  [[f"`{r.key}`", r["Status"].display(), r["Notes"].display()]
                   for r in homeless]),
            "",
        ]

    out += ["## Hold points", "",
            "What must pass before each runtime may proceed.", ""]
    for r in runtimes.sorted_by("Runtime"):
        out += [f"### `{r.key}`", ""]
        out += [f"- **Stage** {r['Stage'].display()} · **Status** {r['Status'].display()}"]
        out += [f"- **Direction** {r['Direction'].display()}"]
        out += [f"- **Hold point** {r['HoldPoint'].display()}"]
        out += [f"- **Business justification** {r['BusinessJustification'].display()}"]
        out += [f"- **Scope boundaries** {r['ScopeBoundaries'].display()}"]
        if r["Notes"].known:
            out += [f"- **Note** {r['Notes'].value}"]
        out += [""]
    return "\n".join(out)


# ------------------------------------------------------------ applications


def application_map(canon) -> str:
    apps = Applications(canon)
    current = CurrentRuntimes(canon)
    out = _head(
        "SyMoNeuRaL Application Map",
        "Which surface runs on which runtime, and what the record actually "
        "claims about each one's state.",
    )

    for runtime in sorted(current.keys()):
        on_it = apps.on_runtime(runtime)
        status = current.cell(runtime, "Status").display()
        successor = current.cell(runtime, "Successor").display()
        out += [f"## `{runtime}` — {status}", "",
                f"Rebuild successor: {successor}", ""]
        if not on_it:
            out += ["No surface is recorded on this runtime.", ""]
            continue
        out += [table(
            ["Surface", "Parent", "Status", "Note"],
            [[f"`{a.key}`", a["Parent"].display(), a["Status"].display(),
              a["Notes"].display("")] for a in on_it],
        ), ""]

    ready = apps.ready()
    unstated = apps.unstated()
    out += ["## What the record supports saying", "",
            f"- {len(apps)} surfaces recorded",
            f"- {len(ready)} the record states are ready",
            f"- {len(unstated)} whose state is declared unknown", "",
            "A surface with no recorded state is not a working surface and is "
            "not a broken one. It is unmeasured, and it is counted here as "
            "unmeasured rather than folded into either number.", ""]
    return "\n".join(out)


# ----------------------------------------------------------- source ledger


def source_ledger(canon) -> str:
    sources = Sources(canon)
    out = _head(
        "SyMoNeuRaL Source Ledger",
        "Every upstream considered, its licence class, how it would be "
        "integrated, and exactly what stands between it and acceptance.",
    )

    order = ["permissive", "weak-copyleft", "strong-copyleft", "network-copyleft",
             "proprietary", "mixed", "unverified"]
    groups = sources.by_classification()

    out += ["## By licence class", "",
            table(["Class", "Sources"],
                  [[c, str(len(groups.get(c, [])))] for c in order if groups.get(c)]),
            ""]

    out += ["## Where obligations reach", "",
            "Integration posture, not licence alone, decides whether an "
            "obligation reaches SyMoNeuRaL-owned code.", "",
            table(["Boundary", "Sources"],
                  [[b, str(len(rows))]
                   for b, rows in sorted(sources.group("Boundary").items())]),
            ""]

    for cls in order:
        rows = groups.get(cls)
        if not rows:
            continue
        out += [f"## {cls}", "",
                table(["Source", "Licence", "Posture", "Boundary", "Runtimes",
                       "Recommendation"],
                      [[f"`{r.key}`", r["License"].display(), r["Posture"].display(),
                        r["Boundary"].display(), r["Runtimes"].display(),
                        r["Recommendation"].display("")] for r in rows]),
                ""]

    accepted = sources.accepted()
    out += ["## Acceptance", "",
            f"{len(accepted)} of {len(sources)} sources are accepted.", ""]
    if not accepted:
        out += ["Nothing is accepted yet, and the ledger says why rather than "
                "rounding a recommendation up into a decision. Outstanding "
                "steps, by source:", ""]
        rows = []
        for r in sources:
            gaps = sources.gaps(r.key)
            if gaps:
                rows.append([f"`{r.key}`", str(len(gaps)), "; ".join(gaps)])
        out += [table(["Source", "Gaps", "Outstanding"], rows, align="llr"), ""]
    return "\n".join(out)


# --------------------------------------------------------------- stage 0


def stage0_locks(canon) -> str:
    locks = SourceLocks(canon)
    out = _head(
        "Stage 0 Source Locks",
        "The controlled-toolchain components and how far each one is from "
        "being frozen.",
    )
    out += [table(
        ["Component", "Stage", "Version", "Status", "Revision", "Digest", "Licence"],
        [[r.key, r["Stage"].display(), r["Version"].display(), r["Status"].display(),
          r["CommitOrTag"].display(), "recorded" if r["SHA256"].known else
          r["SHA256"].display(), r["License"].display()]
         for r in locks.record.sorted_by("Stage")],
    ), ""]
    out += ["## Freeze state", "",
            f"- {len(locks.frozen())} frozen",
            f"- {len(locks.blocked())} blocked",
            f"- {len(locks.undigested())} with no digest on record", "",
            "A record carrying PENDING is not frozen. Pending digests are not "
            "replaced with guessed values, and a component is not promoted to "
            "frozen to make a table look finished.", ""]
    return "\n".join(out)


# ----------------------------------------------------------------- state


def state_recovery(canon) -> str:
    state = State(canon)
    out = _head(
        "SyMoNeuRaL State And Recovery",
        "Where state lives, and whether anyone has proved it can be brought "
        "back.",
    )
    out += [table(
        ["Class", "Store", "Authoritative", "Backed up", "Restore tested",
         "Sensitive"],
        [[r.key, r["PathOrStore"].display(), r["Authoritative"].display(),
          r["BackedUp"].display(), r["RestoreTested"].display(),
          r["Sensitive"].display()] for r in state],
    ), ""]

    untested = state.untested_backups()
    out += ["## Recoverability", ""]
    if untested:
        out += ["The record claims a backup for these, and does not claim a "
                "tested restore:", ""]
        out += [table(["Class", "Restore tested", "Note"],
                      [[r.key, r["RestoreTested"].display(), r["Notes"].display("")]
                       for r in untested]), ""]
    out += ["Nothing in this table is asserted recoverable. Recoverability is "
            "the conjunction of a backup and a restore somebody has actually "
            "performed, and the reader refuses to report it from the first "
            "half alone.", ""]
    return "\n".join(out)


# ------------------------------------------------------------- decisions


def open_decisions(canon) -> str:
    decisions = Decisions(canon)
    out = _head(
        "Open Decisions",
        "Questions that are open, who owns each, and the action that would "
        "close it.",
    )

    first = decisions.first()
    if first:
        out += ["## Answer these first", "",
                table(["#", "Question", "Next step"],
                      [[r.key, r["Question"].display(), r["NextStep"].display()]
                       for r in first]),
                ""]

    labels = {
        "owner-only": ("Decisions only the owner can make",
                       "Not blocked on work. Blocked on a person."),
        "unmeasured": ("Nobody has looked",
                       "Cheap to measure, expensive to assume."),
        "outside-engineering": ("Outside engineering",
                                "Flagged as existing and unexamined, not advised on."),
        "parked": ("Parked, not resolved",
                   "These have an owner and a trigger. They are simply not moving."),
    }
    grouped = decisions.by_class()
    for cls, (title, blurb) in labels.items():
        rows = grouped.get(cls, [])
        if not rows:
            continue
        out += [f"## {title}", "", blurb, "",
                table(["#", "Question", "Why it is stuck", "Next step", "Owner"],
                      [[r.key, r["Question"].display(), r["Why"].display(),
                        r["NextStep"].display(), r["Owner"].display()] for r in rows]),
                ""]

    answered = decisions.answered()
    out += ["## Closed", ""]
    if not answered:
        out += ["Nothing on this list has been answered yet.", ""]
    else:
        out += [table(["#", "Question", "Answer", "On"],
                      [[r.key, r["Question"].display(), r["Answer"].display(),
                        r["AnsweredOn"].display()] for r in answered]), ""]
    out += [f"{len(decisions.open())} open · {len(answered)} closed", ""]
    return "\n".join(out)


VIEWS = [
    View("views/Runtime-Registry.md", ("runtimes", "current-runtimes"), runtime_registry,
         "The rebuild namespaces and their hold points."),
    View("views/Application-Map.md", ("applications", "current-runtimes"), application_map,
         "Surfaces and the runtimes they sit on."),
    View("views/Source-Ledger.md", ("sources",), source_ledger,
         "Licence class, integration boundary and acceptance gaps."),
    View("views/Stage-0-Locks.md", ("source-locks",), stage0_locks,
         "Controlled toolchain freeze state."),
    View("views/State-And-Recovery.md", ("state",), state_recovery,
         "Where state lives and whether it is recoverable."),
    View("views/Open-Decisions.md", ("decisions",), open_decisions,
         "The questions, their owners and their next steps."),
]
