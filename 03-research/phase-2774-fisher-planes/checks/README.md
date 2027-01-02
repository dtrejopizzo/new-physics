# Checks
Phase 2774 local checks for plane optimization. Read after design.
The exploratory [search](search.py) uses floating elimination, dimensions 12,18,24,32,44 and 20 alternating updates. Run python3 -I -S -B search.py for the [transcript](../experiments/search.txt). Only the integer columns at 18,24,32 are inputs to the separate exact certificate. No floating value proves a bound.

Run python3 -I -S -B control.py here. Exact rational control. Compare [output](../experiments/control.txt).
