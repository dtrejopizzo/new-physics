# Independent controls

Read the [design](../DESIGN.md) before any programs in this directory. This folder is reserved for reviewed local computations checking the phase proofs. The first control is an analytic incoherent mixture. No external code.

Read [contrast.py](contrast.py) and compare with [saved stdout](../experiments/contrast.txt). Run from the root with CPython 3.9.6 and the standard library.

```sh
python3 -I -S -B -W error 03-research/phase-002-excess-contrast/checks/contrast.py
```

All inputs are literals. Complex binary64 midpoint quadrature is dimensionless in inverse-bandwidth units. No randomness, fitting, hardware data or network. Finite Fourier sums and geometric series use different grid sizes. The last column is the analytic bound for mixed states.
