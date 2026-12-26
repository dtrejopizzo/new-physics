# Shared table calculations

Read the [design](../DESIGN.md) and [references](../bibliography/) before running the local checks. The raw data are synthesized from the existing 035 LF4 inputs. Compare to the [recorded outputs](../experiments/).

Read [the selection log](SEARCH.md) before [common.py](common.py). The latter reconstructs the physical rows, tests the inverse, evaluates three event cutoffs, bounds both Fourier tails and integrates negative parts and pair overlaps. It uses the reviewed [table driver](../../phase-035-alphabet/checks/table.py) and [polynomial driver](../../phase-035-alphabet/checks/spectra.py) by SHA-256. The phase 037 inverse and trial routines were adapted here. No network, external solver, saved floating-point run or uncontrolled randomness is used. Run from the phase folder with Python 3.9 or later.

    python3 -I -S -B -W error checks/common.py

Use the [project verifier](../../../05-meta-and-planning/verify.py) to compare the printed values with the receipt in a fresh directory.
