# Precision calculations

Read the [design](../DESIGN.md) and program sources before replay. The local checks use the recorded calibration and have corresponding [outputs](../experiments/).

1. [precision.py](precision.py) evaluates the two analytic optima, implements both four-label rules, bounds the sign tradeoffs, coarsens the rotor independently and evaluates both budget transitions. BR2 raw word intervals have width at most $10^{-19}$ and JT4 inputs have width $10^{-16}$ except for the stated tail bound on total variation. Integer arithmetic rounds outwards on a $10^{-120}$ grid. Explicit algebra establishes identities. Overlap of computed enclosures checks their consistency.
2. [rotor.py](rotor.py) integrates ten pairs of angular blocks, bounds the remaining information and encloses the global coefficient using directed integer intervals on a $10^{-105}$ grid. The approximate maximizer is a choice of test point. The upper and lower bounds certify its use.

From the phase directory run `python3 -I -S -B -W error checks/precision.py` then `python3 -I -S -B -W error checks/rotor.py`. Both are deterministic standard-library programs reviewed for isolated replay. They have no seeds, file inputs or network access. See [verification](../../../05-meta-and-planning/verify.py) for source bindings and output checks.
