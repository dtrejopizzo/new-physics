# Reproducible tests

These reviewed local calculations use only the CPython 3.9.6 standard library. Read [the design](../DESIGN.md) first. From this phase directory run in order

    python3 -I -S -B -W error checks/witness.py
    python3 -I -S -B -W error checks/asymmetry.py
    python3 -I -S -B -W error checks/clock.py

1. [witness.py](witness.py) constructs normalized Fourier and correlation-matrix effects and checks charge windows including row reuse. Binary64 comparisons use absolute tolerance 2e-12. Rational and positive-series checks verify [YT1](../TEST.md), with 52-digit decimal display input for the intercept.
2. [asymmetry.py](asymmetry.py) verifies [YA5](../ASYMMETRY.md) with fractions and integer square roots. The trial parameters in the file were selected after exploration.
3. [clock.py](clock.py) checks [WM1–WM4](../MOTION.md) by midpoint quadrature with 8192 cells, dimensionless energies, a 100 ps period and a 20 fs offset. It evaluates exact discrete conditional projections and finite digit controls for [YH2 and YH5](../CLOCK.md). The 1e-12 quadrature check is a finite comparison against analytic values.

All inputs are embedded, deterministic and theoretical. No seeds, network, external packages or experimental data. Compare [retained results](../experiments/).
