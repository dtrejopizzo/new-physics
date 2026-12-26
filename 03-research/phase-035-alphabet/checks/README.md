# Alphabet calculations

Original reproducibility work for the [design](../DESIGN.md). Read before the [receipts](../experiments/). Steps 1–4 and 6 also run in the project verifier.

Read the [search record](SEARCH.md), then run these commands from the phase directory with Python 3.9.6.

1. `python3 -I -S -B checks/table.py` rebuilds the [ten messages](table.py) from the LF4 guide and fixed lookup.
2. `python3 -I -S -B checks/spectra.py` verifies the [25 direction tests](spectra.py) on both full lines.
3. `python3 -I -S -B checks/assignment.py` verifies the [section, calibration margins, integrals and digital trial](assignment.py).
4. `python3 -I -S -B checks/lower.py` calculates the [nine-message ceiling](lower.py). This reviewed driver checks [bound.c](bound.c) by digest and uses the system C11 compiler with signed 128-bit integer support in a temporary directory.
5. Run the [separate nine-message construction](NINE-AUDIT.md) on the same local drivers. See [ALN1–2](../NINE.md).
6. `python3 -I -S -B -W error checks/robust.py` verifies [ALR3](../ROBUST.md) with the [calibration driver](robust.py) and [wide-integer clipper](exact.c). Same compiler convention as step 4, now using signed and unsigned 128-bit support. See the [post-inspection search notes](SEARCH.md).

There are no external executable downloads or experimental inputs.
