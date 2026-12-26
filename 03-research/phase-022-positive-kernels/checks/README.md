# Kernel calculations

Local deterministic checks of [the phase design](../DESIGN.md). Read the derivations before the [outputs](../experiments/).

The two programs are local Python 3.9.6 standard-library calculations. From the phase folder read [the displacement model](../DISPLACEMENT.md) before [displacement.py](displacement.py), then [the joint record](../CELLS.md) and [its decoder](../READOUT.md) before [cells.py](cells.py).

```sh
python3 -I -S -B -W error checks/displacement.py
python3 -I -S -B -W error checks/cells.py
```

The first program uses rational bounds and integer square roots on a 20-place grid for the physical inequalities. The separate binary64 complex multiplication is a diagnostic. The second uses the reviewed integer interval arithmetic and raw data from [phase 019](../../phase-019-optimal-reconstruction/checks/precision.py), with a 120-place internal grid, 19-place BR2 and 16-place JT4 input intervals and 16-place outward display. Each raw column holds incident center mass, x,z,y coefficients and off probability. The [project audit](../../../05-meta-and-planning/verify.py) binds these constants and recomputes the word tables and contrast constraints. No random samples, external code or runtime data files enter either computation.
