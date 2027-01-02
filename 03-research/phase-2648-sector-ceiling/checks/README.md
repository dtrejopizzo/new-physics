# Sector replay after reading LAW
Extends SD2647 with signed-hole adjugates, real-coordinate interval SLD solves and a sphere covering. The printed Gram pivots are diagnostic only. The accepted chart boxes and positive minors implement the proof.
Rejected trial: swapping chart variables during recursive bisection did not preserve labeled boxes. A partial edit also returned None. Corrected recursion bisects one labeled coordinate at a time; the 0.001 threshold did not certify at depth 26. Only the 0.000001 threshold is used.

Run python3 -I -S -B control.py here. Exact rational control. Compare [output](../experiments/control.txt).
