"""The rules, and the proof that each one can fail.

Every guard below is a sentence someone already wrote in prose somewhere in the
SyMoNeuRaL documentation, and could not enforce because prose does not run.

Two conventions hold throughout:

*   A guard fires on what the record **says**, never on what it omits.  A
    PENDING cell is a declared unknown, and declared unknowns are reported by
    `symon-canon pending`, which exists precisely so that guards do not have to
    double as a to-do list.
*   Every guard carries at least one negative control.  `symon-canon prove`
    injects each described defect into a copy of the canon and fails if the
    guard stays green.
"""

from __future__ import annotations

import re

from symon_canon import guard

from readers import (
    REACHES_OWNED_CODE,
    Applications,
    CurrentRuntimes,
    Decisions,
    Sources,
    State,
    classify_license,
)

# ---------------------------------------------------------------- licences


@guard(
    "licence-classification-agrees",
    "A source's recorded classification must follow from its recorded licence.",
)
def _classification(canon):
    sources = Sources(canon)
    for row in sources:
        lic, declared = row["License"], row["Classification"]
        if not lic.known or not declared.known:
            continue
        derived = classify_license(lic.value)
        if derived != declared.value:
            yield _classification.violation(
                "sources", row.key,
                f"licence {lic.value!r} is {derived}, but the record classifies "
                f"it as {declared.value}",
            )


@_classification.control("a GPL-3.0 project recorded as weak copyleft")
def _(canon):
    canon.mutate("sources", "comfyanonymous/ComfyUI", Classification="weak-copyleft")


@_classification.control("an AGPL project recorded as permissive")
def _(canon):
    canon.mutate("sources", "ViewComfy/ViewComfy", Classification="permissive")


@guard(
    "obligation-stays-out-of-owned-code",
    "Only permissive source may be compiled into SyMoNeuRaL-owned code and "
    "shipped with it. Everything else needs a deliberate boundary.",
)
def _boundary(canon):
    for row in Sources(canon):
        cls, boundary = row["Classification"], row["Boundary"]
        if not boundary.in_(REACHES_OWNED_CODE):
            continue
        if cls.in_(("permissive",)):
            continue
        if not cls.known:
            yield _boundary.violation(
                "sources", row.key,
                "is integrated into owned code while its classification is "
                "unrecorded. Integration posture cannot precede licence review",
            )
            continue
        yield _boundary.violation(
            "sources", row.key,
            f"is {cls.value} and integrated as {boundary.value}. That licence "
            f"class needs a boundary, not the core",
        )


@_boundary.control("a GPL application core linked straight into owned code")
def _(canon):
    canon.mutate("sources", "obsproject/obs-studio", Boundary="proprietary-core")


@_boundary.control("a proprietary vendor SDK compiled into owned code")
def _(canon):
    canon.mutate("sources", "nvidia/cuda-toolkit", Boundary="proprietary-core")


@guard(
    "mixed-licence-needs-file-level-review",
    "A repository whose subdirectories carry different licence classes may "
    "never be accepted as a whole.",
)
def _mixed(canon):
    for row in Sources(canon):
        if row["Classification"].is_("mixed") and row["Posture"].is_("approved"):
            yield _mixed.violation(
                "sources", row.key,
                "is mixed-licence and marked approved. Acceptance has to name "
                "the files, not the repository",
            )


@_mixed.control("a repository with AGPL subdirectories approved wholesale")
def _(canon):
    canon.mutate("sources", "unslothai/unsloth", Posture="approved")


@guard(
    "unverified-source-is-not-integrated",
    "Integration posture cannot be decided for a source whose licence has not "
    "been verified.",
)
def _unverified(canon):
    for row in Sources(canon):
        if row["Classification"].is_("unverified") and row["Boundary"].known:
            yield _unverified.violation(
                "sources", row.key,
                f"has an unverified licence but is already recorded as "
                f"{row['Boundary'].value}",
            )


@_unverified.control("an unidentified upstream given an integration posture")
def _(canon):
    canon.mutate("sources", "unidentified/zeus", Boundary="proprietary-core")


@guard(
    "no-approval-without-acceptance",
    "No source is approved until its upstream, licence, boundary, revision, "
    "licence checksum and verification date are all on record.",
)
def _acceptance(canon):
    sources = Sources(canon)
    for row in sources:
        if not row["Posture"].is_("approved"):
            continue
        gaps = sources.gaps(row.key)
        if gaps:
            yield _acceptance.violation(
                "sources", row.key,
                "is approved with " + str(len(gaps)) + " acceptance step(s) "
                "outstanding: " + "; ".join(gaps),
            )


@_acceptance.control("a permissive favourite approved before its revision is pinned")
def _(canon):
    canon.mutate("sources", "ggml-org/llama.cpp", Posture="approved")


# ------------------------------------------------------------ Stage 0 locks


@guard(
    "frozen-lock-carries-evidence",
    "A frozen toolchain component has a digest, a licence checksum and a date. "
    "Frozen is a claim about evidence, not a mood.",
)
def _frozen(canon):
    for row in canon["source-locks"]:
        if not row["Status"].is_("Frozen"):
            continue
        missing = [c for c in ("SHA256", "LicenseChecksum", "VerifiedOn")
                   if not row[c].known]
        if missing:
            yield _frozen.violation(
                "source-locks", row.key,
                "is frozen without " + ", ".join(missing),
            )


@_frozen.control("a component frozen while its digest is still pending")
def _(canon):
    canon.mutate("source-locks", "Ninja", Status="Frozen")


# ------------------------------------------------------------------- state


@guard(
    "backup-untested",
    "A backup nobody has restored from is not a backup.",
)
def _backup(canon):
    for row in State(canon).untested_backups():
        yield _backup.violation(
            "state", row.key,
            f"is backed up, and the restore is recorded as "
            f"{row['RestoreTested'].display()}",
        )


@_backup.control("a state class backed up with the restore never exercised")
def _(canon):
    canon.mutate("state", "application-state", BackedUp="YES", RestoreTested="NO")


@guard(
    "no-secret-values-in-the-record",
    "The canon records where secrets live. It never records their values.",
)
def _secrets(canon):
    patterns = (
        re.compile(r"(?i)\b(password|passwd|secret|token|api[_-]?key|"
                   r"private[_-]?key|access[_-]?key)\b\s*[:=]\s*\S"),
        re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
        re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
        re.compile(r"\bghp_[A-Za-z0-9]{20,}\b"),
        re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"),
    )
    for record in canon:
        for row in record:
            for column in record.schema.stored:
                if column.kind == "sha256":
                    continue                    # a digest is evidence, not a secret
                text = row[column.name].raw
                for pattern in patterns:
                    if pattern.search(text):
                        yield _secrets.violation(
                            record.schema.name, row.key,
                            f"{column.name} looks like it contains a credential "
                            f"value, not a reference to one",
                        )
                        break


@_secrets.control("a credential pasted into a notes column")
def _(canon):
    canon.mutate("state", "secrets", Notes="api_key=ghp_0000000000000000000000")


# ------------------------------------------------------- cross-record truth


@guard(
    "disabled-runtime-has-no-ready-surface",
    "A surface cannot be ready on a runtime the record says is disabled. "
    "The rack lights what is live.",
)
def _disabled(canon):
    current = CurrentRuntimes(canon)
    apps = Applications(canon)
    down = {r.key for r in current if r["Status"].in_(("disabled", "config-gated-off"))}
    for row in apps:
        if row["Runtime"].known and row["Runtime"].value in down and row["Status"].is_("ready"):
            yield _disabled.violation(
                "applications", row.key,
                f"is ready while its runtime {row['Runtime'].value} is "
                f"{current.cell(row['Runtime'].value, 'Status').display()}",
            )


@_disabled.control("a surface left marked ready on a runtime that was switched off")
def _(canon):
    canon.mutate("applications", "miner", Status="ready")


# --------------------------------------------------------------- decisions


@guard(
    "open-question-has-a-next-step",
    "An open question with no next step is not a decision, it is a worry.",
)
def _next_step(canon):
    for row in Decisions(canon).unactionable():
        yield _next_step.violation(
            "decisions", row.key,
            "is open and records no next step",
        )


@_next_step.control("an open question recorded with no way to close it")
def _(canon):
    canon.mutate("decisions", "A12", NextStep="")


@guard(
    "answer-carries-a-date",
    "A decision that has been answered records when.",
)
def _answered(canon):
    for row in Decisions(canon).answered():
        if not row["AnsweredOn"].known:
            yield _answered.violation(
                "decisions", row.key,
                "has an answer with no date. An undated answer cannot be "
                "aged, and a stale answer is worse than an open question",
            )


@_answered.control("a decision answered without recording when")
def _(canon):
    canon.mutate("decisions", "A1", Answer="GPU arm stays off")


GUARDS = [
    _classification, _boundary, _mixed, _unverified, _acceptance,
    _frozen, _backup, _secrets, _disabled, _next_step, _answered,
]
