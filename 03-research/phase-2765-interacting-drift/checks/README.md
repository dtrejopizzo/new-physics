# Checks
Phase 2765 local checks for drift bounds. Read after design.
Initial enumeration failed before arithmetic on this Python without int.bit_count. Replaced it with binary string counting.

Run python3 -I -S -B control.py here. Exact rational control. Compare [output](../experiments/control.txt).
