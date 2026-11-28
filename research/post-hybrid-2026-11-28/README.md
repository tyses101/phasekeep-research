# Post-hybrid numerical verification: A–D

Executed 28 November 2026. **SIMULATED / equation-derived author-side checks by Codex**, not an external human audit, a reproduction of unavailable council code, or hardware validation. All **80 fixed-criterion checks passed**. No thresholds were relaxed.

The pre-run [plan](PLAN.md) was committed as `871cb3e` before execution. [Source](verify.py) and complete [results](results.json) record assumptions, thresholds, versions, seed, all individual outcomes and provenance hashes.

## Actual results

| Fixture | Result | Scope |
|---|---|---|
| A: physical two-spin exchange and dephasing | C1 sampled difference 0.0035858154; 95% conservative upper bound 0.0151499341, below 0.08 | 65536 simulated shots per preparation; ideal gates |
| A: differential control then exchange | Signed Z means +1 and −1; contrast 2; confidence-adjusted signed thresholds pass ±0.55 | Hd=(Z1−Z2)/4 gives the requested logical Rz; not a match to historical 1.621 |
| A: noise controls | Collective delay preserves the code; differential X contrast 0.00247875218, matching exp(−6) | gamma=.3, delay 10; outside-code collective-noise positive control also passes |
| B: detuned drive | Peak transfer .009975 (0.9975%); endpoint 1.20e−28 | R=1, Delta/R=199/200, T=400pi/R |
| B: phase disagreement | Reference-relative operator is −I, with distance 1.76e−13; logical superposition overlap 1 | Not Z and not an orthogonal two-level state; separate spectator overlap 3.00e−29 |
| C: difference-frequency conversion | Partial conversion .5; full conversion 1; correct inverse and independent intermediate targets pass | Three pump phases; 32 complex random logical inputs and a reference-entangled target test |
| C: phase-mismatched return | Original-rail population returns approximately 1; equal-superposition overlap 1.09e−32 | Population return alone would falsely certify the operation |
| D: squeezing | Code survival .2500000000000001; leakage .7499999999999999; conditional identity fidelity 1 | Effective closed two-mode model, dual-rail code, r=arcosh(sqrt(2)) |
| D: recovery and convergence | Inverse reference overlap .9999999999999996; full ladder-vector error 1.77e−14 at cutoff 96 | 32 complex logical inputs; code-survival convergence alone was insufficient at smaller cutoffs |

The D unconditional identity entanglement overlap with the original code is .25, not 1. Full controlled inverse recovery is a different operation and returns overlap approximately 1. Physical loss or inaccessible sectors would invalidate that inverse argument.

## Reproduce

```
python -I research/post-hybrid-2026-11-28/verify.py
```

Executed with Python 3.12.14, NumPy 2.3.5, complex double precision, seed **20261128**. NumPy is the only external dependency. Output is `results.json`; minor floating-point differences across numerical libraries are possible. Matrix and convergence tolerances are 1e−10. Oscillator ladder cutoffs were 8, 12, 20, 32, 48, 64, 96. Both number-difference sectors use the same analytically derived ladder; full laboratory counter-rotating dynamics are not included.

The Bernoulli Hoeffding/union-bound calculation is specified in PLAN.md and evaluated before the random draws. Confidence describes synthetic shot estimates within the model, not experimental evidence. Lindblad evolution includes trace, positivity, Hermiticity, code leakage and full-step/two-half-step composition tests. An independent matrix-exponential implementation cross-checks the exchange propagator.

## Historical disagreement and limits

Retain historical C1 difference .022, upper bound .097065, **FAIL**, and C2 contrast 1.621 as **REPORTED / UNVERIFIED**. The earlier external execution did not complete. Original sampling, preparation and noise conditions were not supplied, so the new ideal-fixture results do not silently replace those numbers or claim exact reproduction.

The original two-rail/three-rail council examples and the full geometric council appendix remain unavailable. E (full versus effective driven oscillators) and F (three-spin numerical subsystem checks) are deferred. No continuously protected multi-block entangling operation, integrated PhaseKeep hardware, new interaction or universal DDQT efficiency is demonstrated.

## Run history

One execution after the pre-run plan commit. Exit code 0; 80 checks passed, none failed. The squeezing code-survival observable approached .25 well before the full ladder vector converged; the run continued through the prescribed cutoff sequence to 96 rather than stopping on survival alone. No retrospective tolerance or shot-count changes were made.
