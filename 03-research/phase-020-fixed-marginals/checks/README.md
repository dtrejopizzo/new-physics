# Fixed marginal checks

Read [the design](../DESIGN.md) before reviewing these local calculations and [their outputs](../experiments/).

These are deterministic, reviewed, local standard-library calculations for Python 3.9.6 with no seeds or external reads. From this phase directory run the following.

1. `python3 -I -S -B -W error checks/coupling.py` for [the feasible comparison](coupling.py). [MK1–MK2](../CERTIFICATE.md) specify the $10^{-72}$ arithmetic, polynomial degree, quadrature, tail and support bounds.
2. `python3 -I -S -B -W error checks/conditional.py` for [the two lower bounds](conditional.py). [MY1–MY6](../CONVERSE.md) specify the marginal integrals, states, angular strips and the $10^{-105}$ arithmetic.
3. `python3 -I -S -B -W error checks/spatial_control.py` for [the spatial control](spatial_control.py). [MX1–MX6](../SPATIAL.md) use the BR2 intervals, the JT4 exposure and a $10^{-120}$ arithmetic grid.

The [project verifier](../../../05-meta-and-planning/verify.py) checks hashes, inherited inputs, selected numerical conclusions and isolation. No simulation of laboratory data is used.
