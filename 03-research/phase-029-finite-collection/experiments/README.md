# Incident probabilities and checks

Read the [program descriptions](../checks/) and [design](../DESIGN.md) first. Tables below are deterministic standard output for T = 100 ps, dimensionless orbital energy in h/T, 769-site leads and time 112 in units of T/(2π). The inputs are the prescribed cosine packet, delay and translation. Every trial is counted.

1. [evolve.txt](evolve.txt) gives error ceilings, monitored trial, probability components, complex matrix entries and held-out superpositions. The two late columns are individual arm weights, to be averaged. See the [propagation analysis](../ERROR.md).
2. [interface.txt](interface.txt) gives the finite trine circuit bounds and label frequencies on separate held-out inputs [NI4–NI5](../INTERFACE.md).
3. [passive.txt](passive.txt) gives independent one-particle losses, site matrices, the merged report law and coherent sorter checks [NP2–NP5](../PASSIVE.md).

These are model outputs without experimental observations. Interpret printed decimals using the corresponding error estimates.
