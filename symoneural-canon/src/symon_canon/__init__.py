"""symon_canon — one record, several readers, a test asserting they agree.

The named form of an idiom SyMoNeuRaL had already written five times by hand:

  * the record is hand-maintained and machine-readable; the Markdown is the
    rendering, never the record
  * measurements are not stored — they are read off the machine at report time,
    so a stale figure is impossible by construction
  * generated output carries a check that fails when it is out of date
  * the reader refuses rather than guesses
  * a check that cannot fail is a bug, so every guard carries a negative
    control and the suite proves it red
"""

from .agree import Report, agree
from .canon import Canon, Finding, findings_text
from .cells import Cell
from .errors import (
    CanonError,
    ControlFailed,
    ProbeInView,
    ProbeUnavailable,
    RecordError,
    Refused,
    SchemaError,
    Stale,
    VacuousGuard,
)
from .guard import Guard, Violation, guard, registered
from .loader import Instance, find_canon, load_instance
from .probe import PROBES, Measurement, Unavailable
from .reader import Reader
from .record import Record, Row
from .render import View, code, table
from .schema import Column, Schema

__version__ = "0.1.0"

__all__ = [
    "Canon", "Cell", "Column", "Finding", "Guard", "Instance", "Measurement",
    "PROBES", "Reader", "Record", "Report", "Row", "Schema", "Unavailable",
    "View", "Violation", "agree", "code", "find_canon", "findings_text",
    "guard", "load_instance", "registered", "table",
    "CanonError", "ControlFailed", "ProbeInView", "ProbeUnavailable",
    "RecordError", "Refused", "SchemaError", "Stale", "VacuousGuard",
]
