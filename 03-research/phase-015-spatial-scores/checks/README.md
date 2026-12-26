# Spatial checks

Reviewed local calculations for the [design](../DESIGN.md). Read the analytic record first, then compare the [outputs](../experiments/).

From the phase directory, run the reviewed standalone Python 3.9 programs in order. Both use embedded calibration constants from [BR2](../../phase-014-background-floor/experiments/certificate.txt). There are no random inputs.

1. [spatial.py](spatial.py) evaluates the analytic solution using outward intervals, controller thresholds and finite comparison bounds. See [SC1](../CERTIFICATE.md).
2. [direct.py](direct.py) independently integrates spherical sections and enumerates score planes. See [SI1–SI3](../INDEPENDENT.md).

    python3 -I -S -B -W error checks/spatial.py
    python3 -I -S -B -W error checks/direct.py

Each stdout matches the correspondingly named text under [experiments](../experiments/). The [project verifier](../../../05-meta-and-planning/verify.py) also compares the inputs, cuts, costs, loads, display constants and thresholds.
