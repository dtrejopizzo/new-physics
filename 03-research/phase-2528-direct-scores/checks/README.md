# checks
Phase 2528 local checks. Read after design.
The first mask replay used int.bit_count, unavailable on the project interpreter. Replaced by binary string counting without changing the test.

Run python3 -I -S -B control.py here. Exact rational control. Compare [output](../experiments/control.txt).
