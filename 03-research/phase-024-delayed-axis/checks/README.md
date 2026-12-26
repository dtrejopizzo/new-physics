# Delayed-axis checks

Reproduce the finite calculations from [the design](../DESIGN.md) and compare the [receipts](../experiments/).

All three programs were written locally for this phase. From the phase directory run `python3 -I -S -B -W error checks/NAME.py` with each listed stem. Compare standard output with the corresponding retained text. Python 3.9.6, standard library only, deterministic, no seed or imported data.

1. [pure.py](pure.py) checks [the declared prior](../PRIMARY.md) using integer intervals plus a floating candidate with a global upper certificate. Compare [pure.txt](../experiments/pure.txt).
2. [matched.py](matched.py) checks [two reference pairs](../MATCHED.md) with rational weights, integer roots and verified remainder bounds. Compare [matched.txt](../experiments/matched.txt).
3. [temporal.py](temporal.py) uses the C intervals from [009](../../phase-009-information-disturbance/experiments/plane.txt) and d from [004](../../phase-004-global-modes/experiments/certificate.txt). It exhausts word assignments using fractions and integer square roots on a mesh of $10^{-24}$. Compare [temporal.txt](../experiments/temporal.txt) and [the proof](../TEMPORAL.md).
