"""The SyMoNeuRaL canon.

    records/   one record per class of fact, hand-maintained, machine-readable
    schemas.py the declared shape of each
    readers.py the several readers, which refuse rather than guess
    guards.py  the rules, each with a negative control
    views.py   the renderings, checked byte-for-byte against the records

`symon-canon agree` is the test asserting they agree.
"""

import sys
from pathlib import Path

# The instance modules import each other by bare name; make that work whether
# the canon is imported as a package or its directory is on the path.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from guards import GUARDS          # noqa: E402
from schemas import SCHEMAS        # noqa: E402
from views import VIEWS            # noqa: E402

__all__ = ["SCHEMAS", "GUARDS", "VIEWS"]
