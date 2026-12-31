# CLOSED · A common finite-duration envelope code

## Record check

[450-1](../phase-450-adaptive-counts/FINAL-MEMO.md) reopens for timed feedback. [Search](bibliography/). Priority OPEN. Guard scan and bandwidth target were chosen after the transfer. Time is in T and energy in h/T. The envelope space is the full real-frequency line with a carrier at the central band. This assumption matters below.

## CEC1 · PROVED · Linear source encoding

Divide the 49995 pairs into at most 26 blocks of at least 555 pairs. Keep spacing 630 within each block, and replace the period across boundaries by 9000. Both are multiples of d=9/2. Choose each block length and all its controls before its source starts. Use block coordinates with first signal centered at zero and last reference at time b. Let V be the isometry whose columns are all three NYX band translates for each of the two slots of every pair in this block. Folding gives orthogonality. Let χ equal one on [−L,b+L], decrease linearly to zero over 100 on either end and vanish outside. Use the encoding

    G=V*χ²V,   W=χV G^(−1/2).

The map is chosen without inspecting the unknown qutrit. It encodes the complete slot space, with wedge powers for multiple particles. Physical preparation must support joint block encoding, including availability of the inputs at block start.

For the [NYX2](../phase-438-nyquist-exchange/FINAL-MEMO.md) tail function l, a single basis column costs at most l/6 since it has one band and one particle. Inward pair j from a given boundary has six columns at distances at least L+630j. Therefore

    tr(I−G) ≤ E=2 l(L) (1+L/1260)

by summing (L/(L+630j))³ with the decreasing integral bound. For E<1 this makes W isometric. In Hilbert–Schmidt norm, χV differs from V by at most √E since (1−χ)²≤1−χ². Its difference from W is at most E by summing the squared singular value deficits and using 1−√x≤1−x. Put δ=√E+E.

For any orthonormal occupied columns in the input space the corresponding Slater overlap squared is the determinant of the ideal occupied projection compressed to the actual occupied frame. Its eigenvalue deficits sum to at most δ² by comparison with the individual ideal columns. Hence squared overlap is at least 1−δ². The bound is uniform over the number and choice of occupied columns in the block. No assumption about an unknown state being a known basis column enters the encoding.

## CEC2 · PROVED · Causality, bandwidth and a spectral obstruction

At L=3600 the input support extends 3700 on each side. Even through the delay network the interval between blocks is at least 9000−7400−31.5−.0001>1568. Thus there is time to process all earlier counts before starting the next block, assuming controller and source setup fit this interval. This uses a stationary router during each block, no long-lived interblock optical mode and exact integer delays for the coarse benchmark. The elapsed support including final propagation is at most

    49994·630 + 25·(9000−630) + 7400 + 31.5001.

For every normalized encoded one-particle vector the RMS energy offset about the carrier is ≤(11/9+1/(200π))/√(1−E)<1.23. Indeed the ideal columns lie within ±(1+2/9), the weak derivative of χ is bounded by .01 and Fourier differentiation costs 2π. Apply the product rule in the carrier frame, Plancherel and the norm bound on the inverse square root. This prices spectral second moment, not a hard cutoff or the cost of synthesizing W.

A strictly positive-frequency nonzero pulse cannot simultaneously have this compact support. Its Fourier integral is entire by differentiation on the bounded support, and vanishing almost everywhere on a negative interval implies vanishing there by continuity and identically by analytic continuation. At any carrier leaving the ideal bands above a sharp Fermi edge, total expected sub-edge number for an encoded Slater block is ≤δ² by projecting the column difference onto the forbidden half-line. This does not implement the pulse on a filled sea.

## CEC3 · PROVED · Sequential and fine risk transfer

For the coarse controller compare conditional records at the same previous transcript, including the independent policy seed. Overlap magnitude ≥√(1−δ²) implies classical affinity Σ√(pq) at least that large by inserting the POVM and using Cauchy–Schwarz. The record is the whole output count vector for this block. Disjoint output supports give the fresh conditional block experiment. Iterating the affinity bound from the last round, padding stopped policies, gives joint affinity ≥(1−δ²)^(26/2). Thus TV≤√26 δ by Cauchy–Schwarz on square roots and Bernoulli's inequality. This compares two causal policies, without treating the final adaptive sequence as fixed. By [AFC3](../phase-450-adaptive-counts/FINAL-MEMO.md) the risk floor decreases by at most twice this TV.

For the fine controller use a fixed partition and the [HFO3](../phase-444-heterogeneous-fanout/FINAL-MEMO.md) schedule and reporting assumptions. Compare the concatenated W frames with the ideal single coherent train. The ideal remains orthogonal by integer folding, and the actual blocks by support. Squared frame error adds to at most 26δ². The same determinant argument bounds trace distance by √26 δ for each pure preparation, hence TV for mixed preparations and subsequent detector processing. The ideal HFO bound still holds because all inter-pair distances are at least 630 times index separation, the only period input in the foreign-tail bound. Keep the original detector update per scheduled gate. No additional counts are requested in the guard.

The [check](checks/) uses rational upper bounds and integer square roots. The [receipt](experiments/guard.txt) gives L followed by TV ceiling, fine risk ceiling and adaptive coarse risk floor in millionths. At 3600 they give ≤.000100, ≤.124966 and ≥.128372 respectively. Both experiments permit the same block code and guard budget. This small strict separation does not establish a macroscopic advantage.

## OPEN

Price a physical source, particle and hole dynamics, feedback latency and detector bandwidth. A one-sided energy projection would destroy temporal support. It cannot simply be appended to the above feedback proof.
