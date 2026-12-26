# Information and disturbance checks

Reviewed, self-contained standard-library programs local to this phase. Start with [the protocol](../DESIGN.md) and compare with [saved outputs](../experiments/). No imported software or device data.

Run from the phase directory with `python3 -I -S -B -W error checks/NAME.py`. Use CPython 3.9.6 for exact byte comparison. No random seeds or external inputs.

1. [temporal](temporal.py) uses binary64 principal-value quadrature on the C integers, including both orientations and empty-sea controls.
2. [plane](plane.py) adapts the phase 005 interval kernel, with exact C inputs and basis certificates.
3. [moments](moments.py) checks rational finite examples and evaluates two sampling tolerances in binary64. See the [audit](../../../05-meta-and-planning/verify.py) for input and output ties.

4. [Third counter](third.py) uses exact fractions for two passive receivers with equal sector inputs and distinct weakest information. The plane check also cross-validates all three C sector distributions.
