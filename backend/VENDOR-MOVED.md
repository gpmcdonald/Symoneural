# `backend/vendor/` moved to `archive/vendor-sdks/` — 2026-09-11

It held the vendored Anthropic SDKs in nine languages: **15,298 tracked files, 91% of every
tracked file in this repository.** Nothing imported them. They poisoned every `grep`, every
tree walk and every clone, and `backend/conftest.py` already had to exclude them by glob to
stop `pytest` collecting 48 errors' worth of third-party suites before a first-party test ran.

**They were not deleted and they are not gone.** `docs/HANDOFF.md` item 6 records why that
would be wrong: `backend/apps/test_vendor_sdks.py` is a **licence-compliance control** that
reads licence text out of the copy *on disk* and compares it to `PROVENANCE.md`. Destroying
the tree destroys half of that control.

So the tree moved to `external/`, which `README.md` already defines as *"third-party
material, read-only ... nothing in it may be imported, built, linked or executed"* — which is
exactly what these are. The control still reads the same bytes from the same disk; git simply
stopped carrying somebody else's SDK.

    tracked files before   16,843
    tracked files after     1,545
