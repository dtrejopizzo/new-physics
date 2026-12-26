# Programs

Read [the question](../README.md) and [design](../DESIGN.md) first. This directory contains original checks with the 030 transfer convention. No measured data.

## Reading and replay order

All three are reviewed, standalone Python 3 standard-library programs, tested with Python 3.9.6. Run from the phase directory with assertions active. No external inputs, downloaded code, measured data or random trials. Matching outputs are in the [receipt index](../experiments/).

1. [seven.py](seven.py) uses the 030 integer integration, sine propagation, folded reflection and polynomial checks. It adds the cross overlap, six frozen scores, rational inverse, old-mixture and message tests. See [US1–US3](../SEVEN.md).
2. [geometry.py](geometry.py) uses the printed 030 elements and error caps to test the rational inequalities of [UG6](../GEOMETRY.md).
3. [six.py](six.py) reuses the quadrature and signal synthesis with tighter analytic bounds. It checks the deterministic balancing rule and adversarial contrast of [UW3](../SIX.md).

~~~
python3 -I -S -B -W error checks/seven.py
python3 -I -S -B -W error checks/geometry.py
python3 -I -S -B -W error checks/six.py
~~~

Units and precision are specified in the memos. Results are calculated from fixed integer settings, independent of the exploratory choices used to select them.
