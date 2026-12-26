# Canonical checks

Self-contained local programs for the [design](../DESIGN.md). Review before use. Read [the output index](../experiments/) afterwards. No imported code or observations.

1. [direct.py](direct.py) integrates the posterior moments using Hermite nodes, Cartesian quadrature, polar panels and two algebraic risk expressions. See the [test protocol](../INDEPENDENT.md).
2. [enclose8.py](enclose8.py) gives directed fixed-point enclosures including the infinite tail. Read the [Taylor integration proof](../PAIRED-SEEDS.md) first.

The s = 1 prior and scaled units, fixed signs, four populated levels, radius 4 and efficiency 4/5 come from the phase records. No files, random numbers or fitted inputs. Run from the phase directory with CPython 3.9.6 as recorded.

```sh
python3 -I -S -B -W error checks/direct.py
python3 -I -S -B -W error checks/enclose8.py
```

[Project verification](../../../05-meta-and-planning/verify.py) replays both reviewed programs from clean directories and checks that the independent risks agree with the certificate at the prescribed tolerance.
