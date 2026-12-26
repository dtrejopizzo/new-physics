# Shared standard checks

Start with the [design](../DESIGN.md). Local deterministic checks reproduce the [saved results](../experiments/).

From the phase directory run Python 3.9 or later with isolated imports. All three programs are self-contained standard-library rational checks without randomness or external inputs.

1. [Shared ladder](shared.py) checks the [two-sector bounds](../CERTIFICATE.md), explicit flags, joint values, truncation, counts and errors.
2. [Other marginal](remnant.py) checks the [different forced allocation](../REMNANT.md) and concave maximum.
3. [Stationary spectroscopy](temporal.py) checks the [continuous energy analysis](../TEMPORAL.md) and finite-bin comparison.

```sh
python3 -I -S -B -W error checks/shared.py
python3 -I -S -B -W error checks/remnant.py
python3 -I -S -B -W error checks/temporal.py
```

The [project audit](../../../05-meta-and-planning/verify.py) checks digests before isolated replay. Earlier floating probes are selection aids only. The exact inputs and interval precision are specified in the linked records.
