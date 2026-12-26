# Deterministic finite observation checks

Read [the design](../DESIGN.md), [capture](../CAPTURE.md) and [error analysis](../ERROR.md) first. These are local programs for the specified analytic inputs. There is no random seed or external data. From the phase directory run in the following order with CPython 3.9.6 and the system C11 compiler.

1. [evolve.py](evolve.py) and [step.c](step.c) form one reviewed calculation. Run `python3 -I -S -B -W error checks/evolve.py`. The driver makes the 78-digit tables, rounds to binary64, builds the fixed grid with /usr/bin/cc and runs it inside a temporary directory. Flags are recorded in the driver. The run here used Apple clang 21.0.0 on ARM64. It also checks the error ceilings in [NE2](../ERROR.md) and the [decision](../DECISION.md).
2. [interface.py](interface.py) checks the [trine](../INTERFACE.md) rational bounds and float-grid estimates via `python3 -I -S -B -W error checks/interface.py`.
3. [passive.py](passive.py) verifies the [free apparatus](../PASSIVE.md) using integer fixed point and fractions via `python3 -I -S -B -W error checks/passive.py`.

Compare [the outputs](../experiments/). The [project verifier](../../../05-meta-and-planning/verify.py) checks hashes before compiling, runs in fresh directories and compares bytes. Hardware, independent priority and the proof assumptions are outside that check.
