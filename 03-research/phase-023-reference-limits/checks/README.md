# Reference checks

Review [the design](../DESIGN.md) and the derivations before replaying the local computations and comparing [the receipts](../experiments/).

1. [ladder.py](ladder.py) was written for this phase. From the project root run `python3 -I -S -B -W error 03-research/phase-023-reference-limits/checks/ladder.py` and compare standard output with [ladder.txt](../experiments/ladder.txt). Python 3.9.6, standard library, deterministic, no inputs or random seed.
2. For n one use integer principal minors on both parity chains with 55 exact rational bisections on [0,6]. Compare to integer square-root enclosures at 25 places. The finite response uses rational bounds through terms seven and eight of the alternating exponential. The risk bound uses 48 positive terms for its denominator. Display endpoints round outwards.
3. Diagnostic complex arithmetic in binary64 tests the three-port harmonics and the first 100 weights at two rotated targets with two positive reference probabilities. It checks the signs of both derivatives and the limiting three-label construction with two small odd probabilities. These diagnostics have explicit tolerances in the script and do not certify a tail. See [the proof](../SIGNAL.md).
