# SyMoNeuRaL — canon

**The problem this solves:** the same fact is written down in several places —
a runtime name, a licence, whether a backup works — and the copies drift. Then
a document says one thing, a config says another, and nobody knows which is
true.

**The fix:** each fact lives in exactly one file. Everything else is generated
from it, and a single command checks that they still agree.

```bash
cd symoneural-canon
./symon-canon agree
```

That command reads seven small tab-separated files, checks them against each
other, runs eleven rules over them, and regenerates six documents. If anything
disagrees, it says so and exits non-zero.

- **[THE-FRAMEWORK.md](THE-FRAMEWORK.md)** — why it works this way
- **[symoneural-canon/](symoneural-canon/)** — the tool, the records, the tests

Python 3.11+, standard library only. No install, no network, no build step.
