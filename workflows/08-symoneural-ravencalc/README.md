# Stage 3B — symoneural-ravencalc

## Purpose

Build deterministic symbolic/numerical mathematics independently of LLM inference.

## Prerequisites

- Stage 0/1 verified
- controlled Python available
- NumPy/SymPy source/license records selected
- API result/error contract available

## Hold Point

Representative symbolic/numerical/calculus tests pass deterministically and results serialize through the API schema.

## Long-Hand Method

1. Build NumPy and SymPy through the controlled Python environment.
2. Create the SyMoNeuRaL-owned math interface.
3. Define exact input/result/error schema.
4. Add symbolic algebra/calculus regression tests.
5. Add numerical precision/tolerance tests.
6. Expose through the API adapter.
7. Keep AI explanation separate from deterministic computation.

## Script Method

Planned workflow script after implementation:

```bash
./workflows/08-symoneural-ravencalc/run.sh
```

## Evidence To Preserve

- NumPy/SymPy versions
- math regression results
- precision policy
- API serialization tests

## Common Failures And Workarounds

- **Different symbolic forms compare unequal:** Normalize expressions or compare mathematical equivalence, not only string formatting.
- **Floating-point drift:** Use explicit tolerances/precision and record the numeric backend.
- **LLM explanation contradicts math result:** The deterministic math result remains authoritative; treat AI output as commentary.

## Coder Fallback Method

Use only after the **Long-Hand Method**, **Script Method**, and documented **Common Failures And Workarounds** have all failed.

Fallback prompt:

`prompts/coder/08-symoneural-ravencalc-fallback.md`

Procedure:

1. Stop the workflow at the failed hold point.
2. Preserve the exact command, exit code, stdout/stderr, logs, source/config identity, and environment details.
3. Open the fallback prompt.
4. Fill in its Failure Report Template with actual evidence.
5. Send the completed prompt to Coder.
6. Apply only the smallest reviewed corrective change.
7. Re-run the failed step and all downstream verification required by this README.
8. If Coder recommends changing architecture, licensing, security policy, source provenance, a frozen interface, or hold-point criteria, stop for Garrett's technical approval.

Coder is a diagnostic/escalation path, not a bypass path.

## Deviation Rule

A deviation is allowed only when the normal path cannot satisfy a defined technical requirement.

Before deviating:

1. record the reason
2. identify the affected source, recipe, interface, or hold point
3. record the proposed replacement or workaround
4. review license/provenance impact
5. run the same or stronger verification tests
6. update `Source-Dependencies.md`, `System-BOM.md`, and the applicable workflow README
7. do not silently weaken a hold point

Emergency local experiments may use temporary overrides, but temporary overrides do not become accepted SyMoNeuRaL build state until they are converted into tracked recipes/configuration.
