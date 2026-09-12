"""Failure modes of the canon.

Every class here names one way the idiom can be violated:

    One record.  Several readers.  A test asserting they agree.

They are deliberately distinct types.  "The record is malformed", "the reader
was asked for something it does not have" and "the guard cannot fail" are three
different problems with three different owners, and collapsing them into a
generic exception is how a project ends up guessing.
"""


class CanonError(Exception):
    """Base class for every canon failure."""


class SchemaError(CanonError):
    """A schema declaration is itself malformed.

    Raised at import time, not at read time.  A bad schema is a programming
    error in the reader, not a data problem in the record.
    """


class RecordError(CanonError):
    """A record file is structurally unreadable against its schema.

    Header mismatch, ragged rows, unreadable file.  Distinct from a *finding*,
    which is a cell-level disagreement that validation reports in bulk.
    """


class Refused(CanonError):
    """A reader was asked for a value the record does not carry.

    This is the framework's most important error.  The reader refuses rather
    than guesses: an unknown port is not port 0, an unverified license is not
    a permissive one, and a PENDING digest is not "probably fine".
    """


class Stale(CanonError):
    """A generated view disagrees with the record it was generated from."""


class VacuousGuard(CanonError):
    """A guard that cannot fail.

    Raised when a guard declares no negative control.  A check nobody has ever
    seen go red is not evidence; it is decoration.
    """


class ControlFailed(CanonError):
    """A negative control did not turn its guard red.

    The control described a defect the guard claims to catch.  The guard did
    not catch it.  Either the control is wrong or the guard is.
    """


class ProbeUnavailable(CanonError):
    """A measurement could not be taken on this host.

    Never substituted with a stored value.  An unavailable measurement is
    reported as unavailable.
    """


class ProbeInView(CanonError):
    """A view tried to read the machine.

    Views are pure functions of the record so that their output is byte-stable
    and `check` means something.  Anything that reads the machine is a
    *report*, and reports are never written to a checked-in path.
    """
