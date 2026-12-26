# Joint register checks

These are local self-contained Python 3 programs, with no downloaded executable material, input files or random draws. Read [the design](../DESIGN.md) before running. Use CPython 3.9.6 on arm64 macOS for byte comparisons. From this directory run `python3 -I -S -B target.py` and substitute each subsequent filename in order, or run the [project verifier](../../../05-meta-and-planning/verify.py) from the root as documented. Each script writes to stdout. [Outputs](../experiments/) identify the limitations.

1. [target.py](target.py) evaluates the restricted Fourier modes, equilibrium compression, event contrasts and independent quadratures in [JT4](../JOINT-TARGET.md).
2. [visibility.py](visibility.py) certifies the original C plane, unconstrained axis, cap and comparison readouts by outward enclosures. Its 160 signed sine coordinates per mode come from phase 009.
3. [search.py](search.py) produces two rounded candidates by deterministic binary64 optimization. It is a discovery calculation.
4. [witness.py](witness.py) independently certifies the last integer candidate by outward fixed-point arithmetic. Like visibility.py it uses a local copy of the phase 009 interval core.
5. [outer.py](outer.py) excludes boxes by integer comparisons over a continuous relaxation. See [JR9–JR13](../ALL-PLANES.md) for the truncation-free implication and the distinction between a bound and a failed exclusion.
6. [direct.py](direct.py) performs an independent time-domain diagnostic with separate copies of the pulse tables. See [JD1](../INDEPENDENT.md).
7. [event.py](event.py) uses exact rationals to convert the enclosed rows into four 20-bit cutoffs and check finite-sample margins in [JR15–JR16](../ELECTRON-TEST.md). The verifier compares the substituted coordinates to the saved enclosures.
