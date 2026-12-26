# Reproducible checks

Read the [design](../DESIGN.md) before the local programs and compare their outputs with [experiments](../experiments/). Only inspected, locally written code is eligible for automatic replay.

## Replay

Run from the project root with CPython 3.9.6 or later and its standard library. The archived run used 3.9.6 on arm64 macOS.

```sh
python3 -I -S -B -W error 03-research/phase-001-fermi-leakage/checks/leakage.py
```

Read [leakage.py](leakage.py) in order, from exact identities to the independent time integral to the spectral quadrature. All inputs are literals. The [protocol](../DESIGN.md) fixes dimensions, bounds, cutoffs and tolerances. The [output](../experiments/leakage.txt) contains rounded diagnostic values. The program raises ArithmeticError on a failed test. No fitting, samples from a device, randomness, network or external packages.
