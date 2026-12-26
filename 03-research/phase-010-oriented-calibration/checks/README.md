# Calibration calculations

Self-contained programs authored for the [calibration protocol](../DESIGN.md). Read the relevant derivations first and compare each program with its [saved output](../experiments/). Use only reviewed programs.

## Reading order and commands

1. [separate.py](separate.py) searches with a fixed integer recurrence and verifies the two accepted examples rationally. See [PA1–PA3](../SEPARATION.md).
2. [recover.py](recover.py) reconstructs the missing polynomial from two independent directions. It checks rank without an oriented input on both examples.
3. [precision.py](precision.py) uses exact fractions and interval roots to certify the 0.06 crossing under absolute error boxes. The sampling estimates at the end use binary64.

Run `python3 -I -S -B -W error checks/NAME.py` from the phase directory with CPython 3.9.6 for byte comparison. These are standalone programs. The [offline verifier](../../../05-meta-and-planning/verify.py) checks both embedded tables against the first calculation and the older three-counter output.
