# Modular reconstruction calculations

Read [the design](../DESIGN.md) and [local tests](../checks/) before the generated outputs. No laboratory observations or external data.

[modular.txt](modular.txt) is accepted stdout from [modular.py](../checks/modular.py), CPython 3.9.6. Columns after state labels give the three angles for the first pixel, three for the second, then erasure. Offsets are fractions of the period. The first run failed at the frame assertion at zero displacement because all six generators saw the final loop variables. The fix materialized each tuple inside the loop. A distinctness check now guards against this error.
