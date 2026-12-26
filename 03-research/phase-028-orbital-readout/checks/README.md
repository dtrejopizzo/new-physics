# Replay programs

Read the [design](../DESIGN.md) first. These four reviewed local calculations use only CPython 3.9.6 and its standard library. From this phase directory run in order

    python3 -I -S -B -W error checks/known.py
    python3 -I -S -B -W error checks/range.py
    python3 -I -S -B -W error checks/finite.py
    python3 -I -S -B -W error checks/recovery.py

1. [Known labels](known.py) uses integer amplitudes in cyclotomic bases, exact fractional counts and a positive Taylor lower bound for GK6.
2. [Range](range.py) uses rational arithmetic with outward bounds and 96 intervals for smooth profiles. See [GM3–GM4](../RANGE.md) for units and thresholds.
3. [Finite length](finite.py) verifies (3) of [GL6](../LENGTH.md) and the score margins with rational upper bounds. SI conversion and explicit small matrices are binary64. Gauss orders and residual checks are given in [GT3](../TRIAL.md).
4. [Recovery](recovery.py) solves the compressed cosine and sine systems by complex symmetric elimination for GX4 with binary64 arithmetic. The K integral uses midpoint counts 236 and 254 after endpoint substitution, the E pieces and individual-energy terms use orders 36 and 54 and the direct moment checks use four times those orders. Both quadrature replays require agreement within 2e-8. This comparison is not an interval enclosure.

Inputs are embedded, theoretical and deterministic. No seeds, external packages or external code. See [receipts](../experiments/).
