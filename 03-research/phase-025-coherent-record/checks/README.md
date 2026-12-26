# Coherent comparison checks

Read [the assumptions](../DESIGN.md) before replaying the local calculations. Compare with [the recorded outputs](../experiments/).

From the phase directory use Python 3.9 or later, standard library only. These deterministic local programs read no files and use no random seeds. For the assumptions, units, interval construction and tails see each linked derivation. Run in this order.

1. [Charged comparison](charged.py) evaluates [WC1–WC6](../CHARGED.md) using rational arithmetic and square-root brackets. See [WE1](../TEST.md) for the failed cutoff target.
2. [No oscillator standard](token.py) evaluates [WN3–WN5](../NO-TOKEN.md) on the alternative three-level support.
3. [Temporal comparison](temporal.py) evaluates [WT2–WT4](../TEMPORAL.md) from the stated endpoints of [the calibrated plane](../../phase-009-information-disturbance/experiments/plane.txt).

```sh
python3 -I -S -B -W error checks/charged.py
python3 -I -S -B -W error checks/token.py
python3 -I -S -B -W error checks/temporal.py
```

The [project verifier](../../../05-meta-and-planning/verify.py) checks the archived inputs, endpoints, independent controls and isolated byte comparison.
