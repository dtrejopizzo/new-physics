# Computations for individual requests

Original checks for the [design](../DESIGN.md), using the [phase 035 algorithms](../../phase-035-alphabet/checks/). Read before the [receipts](../experiments/).

Start with [the selection record](SEARCH.md). From this phase folder use Python 3.9.6 and the system C11 compiler with 128-bit integer support.

1. `python3 -I -S -B -W error checks/px.py` runs [the PX check](px.py) with two hash-checked 035 sources, [table.py](../../phase-035-alphabet/checks/table.py) and [spectra.py](../../phase-035-alphabet/checks/spectra.py).
2. `python3 -I -S -B -W error checks/et.py` runs [the ET check](et.py). It verifies the [kernel](poly.c) digest, compiles privately with /usr/bin/cc and provides integers on standard input. Allow several minutes and about a gigabyte of memory for the clipping check.

Both local drivers and their dependencies were inspected before replay. All numerical inputs are in those files. The searches are optional and no external source package is executed.
