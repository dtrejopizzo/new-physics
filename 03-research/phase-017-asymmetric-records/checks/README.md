# Reproducible checks

Read the [design](../DESIGN.md) before these local programs. Their saved [outputs](../experiments/) concern the fixed calibration.

Read and run these original standard-library scripts in order after reviewing the source. From this phase directory use the following commands with Python 3.9.6 as tested.

1. `python3 -I -S -B checks/calibrated.py` runs the [BR2 interval checks](calibrated.py).
2. `python3 -I -S -B checks/independent.py` runs the [ungrouped simplex](independent.py).
3. `python3 -I -S -B checks/rays.py` runs the [finite enumeration and face checks](rays.py).

See the [input and precision record](../CERTIFICATE.md). No packages, input files, network access or generated random data are needed.
