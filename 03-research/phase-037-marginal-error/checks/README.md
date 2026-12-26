# Computation record

Original checks of the [design](../DESIGN.md), to be read after the [source comparisons](../bibliography/). Inputs come from the prior LF4 and ET studies. Retain the command, assumptions and error controls with each check and compare the [receipts](../experiments/).

Read [selection and failures](SEARCH.md) first. The certificates are deterministic, in the standard library of Python 3.9.6, with rational and integer arithmetic. From the phase folder run

    python3 -I -S -B -W error checks/eight.py
    python3 -I -S -B -W error checks/error.py

1. [eight.py](eight.py) verifies the inverse, signs and norm bound on eight events.
2. [error.py](error.py) rebuilds the table, tests exact energy and time bins, integrates a negative envelope, bounds overlap and prints the two binary cutoffs. Allow several minutes.

Both checks read the digest-checked [ACS code](../../phase-035-alphabet/checks/spectra.py). The second uses [raw synthesis](../../phase-035-alphabet/checks/table.py) as well. Their code and dependencies were reviewed before execution. The [project verifier](../../../05-meta-and-planning/verify.py) checks the recorded outputs and the lower-bound arithmetic against the previous cut inventory. It replays the earlier ET clipping computation separately.

3. [digital.py](digital.py) exports all 28-bit tables and checks the two marginal diameters. Run `python3 -I -S -B -W error checks/digital.py`. It verifies and reads both other local drivers by digest. The same two reviewed 035 dependencies are used.
