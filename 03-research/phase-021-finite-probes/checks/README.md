# Probe calculations

Read [the design](../DESIGN.md) before reviewing the local calculations and their [receipts](../experiments/).

Both calculations were written for this phase. Read [the temporal derivation](../TRANSFER.md) and [preparation model](../PREPARATION.md) before [probes.py](probes.py), then [the spatial argument](../SPATIAL.md) before [spatial_probe.py](spatial_probe.py). Reviewed Python 3.9.6, standard library only. Run from the phase directory.

```sh
python3 -I -S -B -W error checks/probes.py
python3 -I -S -B -W error checks/spatial_probe.py
```

The programs have no runtime file inputs, randomness or network dependency. The [project verifier](../../../05-meta-and-planning/verify.py) traces constants to the [orbital overlaps](../../phase-012-joint-register/experiments/target.txt), [rotor bounds](../../phase-019-optimal-reconstruction/experiments/rotor.txt) and [spatial yield](../../phase-020-fixed-marginals/experiments/spatial_control.txt). The first program uses rational arithmetic, integer upper square roots at 40 decimal places, moment tests and outward display at 16 places. The second uses rational arithmetic, square root intervals at 18 places, Taylor bounds for exponentials and trigonometric functions and outward display at 10 places. These checks do not validate the physical assumptions.
