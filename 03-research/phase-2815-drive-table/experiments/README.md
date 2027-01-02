# Experiments
Local 2815 experiments for drive synthesis. Read after design. Inputs from 2813. Compare python3 -I -S -B checks/control.py with experiments/control.txt from phase root.

## Reading the waveform
Skip the first three lines of [control.txt](control.txt). Each data row contains the backward interval index h, polynomial degree j and four signed integers. Divide the integers by 2^46 after Horner evaluation. Time t runs forward from zero to one. A reference decoder in Python follows. Use exact rational t for exact evaluation.

```python
from fractions import Fraction
from pathlib import Path

rows = [tuple(map(int, r.split())) for r in
        Path("experiments/control.txt").read_text().splitlines()[3:]]
def drive(t):
    if not 0 < t < 1:
        return (0, 0, 0, 0)
    y = 128 * (1 - t)
    h = int(y)
    x = y - h
    assert 0 <= h < 128
    out = [0] * 4
    for j in range(20, -1, -1):
        r = rows[21*h+j]
        assert r[:2] == (h, j)
        out = [a*x+b for a,b in zip(out, r[2:])]
    return tuple(a * Fraction(1, 2**46) for a in out)
```

For a,b,c,d returned, the top-right column of the skew generator is (a+ib,c+id). Its bottom-left row is the negative adjoint. All other entries are zero. Multiply by −i ℏ/T for the physical Hamiltonian in the forward state equation. See [law](../LAW.md) for input and readout.

[Output](control.txt) from [script](../checks/control.py). No sampled data.
