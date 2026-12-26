# Background checks

Local programs for the [design](../DESIGN.md). Consult the analytic arguments before the [outputs](../experiments/).

Run each program from this phase directory with Python 3.9.6, e.g. `python3 -I -S -B -W error checks/fixed.py`. Each uses only embedded data and the standard library. All inputs are deterministic. Reference times are in units of the 100 ps aperture.

1. [fixed.py](fixed.py) prices the phase 013 MIXED calibration by outward arithmetic.
2. [search.py](search.py) replays the binary64 control search from MIXED.
3. [certificate.py](certificate.py) reorthonormalizes the rounded integers, checks 56 price cells, all rows, allocation and tail with outward arithmetic.
4. [direct.py](direct.py) checks two time-domain grids and performs an independent angular integration.
5. [rotation.py](rotation.py) bounds the readout scores and tilt with the same interval inputs.

See [outputs](../experiments/) and the [root verifier](../../../05-meta-and-planning/verify.py) for isolation and cross-program matching. Search and direct outputs can be sensitive to the host math library.
