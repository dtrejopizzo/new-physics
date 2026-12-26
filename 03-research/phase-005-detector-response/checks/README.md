# Verification programs

Read [the design](../DESIGN.md) and the related memo before any program. This folder holds reviewed self-contained local tests of aperture scores and physical response. Read [the output record](../experiments/) after the sources. No external code is an input.

First [endpoint.py](endpoint.py) checks the stationary obstruction. [pulses.py](pulses.py) and [wide.py](wide.py) search and enclose successes. The latter's selected coefficients are repeated as fixed integer inputs in [independent5.py](independent5.py), [price.py](price.py) and the first two in [converse.py](converse.py). These verify quadrature, response and necessary costs. The arithmetic kernels in the search and converse build on [phase 004](../../phase-004-global-modes/checks/certificate.py). All are local Python 3.9 standard-library programs. Run each from this folder with `python3 -I -S -B -W error NAME.py`. See [outputs](../experiments/) in this order. No seeds.
