# CLOSED · Coarse physical timing still loses association

## Record check

[447-1](../phase-447-unpaired-counts/FINAL-MEMO.md) reopens with real time gates, not oracle membership of simulated pairs. [Search](bibliography/). Priority OPEN. Grid chosen after deriving the comparison.

## TBC1 · PROVED · Coherent train versus independent blocks

Keep UPC at period 630T. Within each public setting partition the 5555 pairs into g consecutive blocks differing in length by at most one, fixed before the commands. Use a stationary passive splitter with arbitrary normalized path amplitudes, delays in {0,d,...,6d}, d=9/2, and a fixed unitary recombiner with vacuum auxiliary inputs. Record ideal number-resolved output counts in each block, allowing arbitrary subsequent classical estimation and access to the full command schedule. The time cut between successive blocks lies midway between the last nominal pair's latest path center and the next pair's first center. Extend the two exterior bins to infinity. There are no timestamps within a bin, detector recovery side channels, switching or coherent storage across bins beyond this specified device.

Condition on commands and the pure signal hypotheses of UPC2. Let v_j denote all output orbitals, orthonormal by folding and isometry. Write Q_b for time restriction to bin b across all outputs. The total off-block occupancy

    E=Σ_j ‖(1−Q_{b(j)})v_j‖² ≤ 3·9g·tail(299)

uses the NYX2 pair tail from [438](../phase-438-nyquist-exchange/FINAL-MEMO.md). Indeed each boundary leaves at least (630−31.5)/2≥299 to the nearest center, with additional 630 per inward pair. For each side the one-sided loss is at most the full two-sided tail bound at that distance. Its ratio to tail(299) is ≤(1+n)^(−3) for inward index n starting at zero. The sum is at most 3/2 by integral comparison. Path recombination preserves total intensity pointwise. This estimate charges boundaries even at the exterior.

Let U span the restricted columns Q_{b(j)}v_j. They are independent if E<1, since the column perturbation has operator norm at most its Hilbert–Schmidt norm √E. Let W be an orthonormal frame of U, chosen by block. The filled wedge of W overlaps the original wedge in squared modulus det(V*P_U V), with V the original column isometry, by the determinant inner product. The eigenvalue deficits sum to at most E since Q_{b(j)}v_j belongs to U. Thus the product is at least 1−E and any count law changes by at most √E in TV by the pure-state trace distance formula. The W counts factor by bins because the occupied spaces have disjoint support.

Now compare with independent full-line experiments, each using just the columns belonging to its own block. Conditional on all particles falling within their assigned bins, the independent states project to exactly those normalized restricted wedges. Counting ports commutes with that condition. Outside probability is at most E by expected missed number. Consequently the true block counts differ from the product of independent whole-line block counts by at most √E+E. No independence of the true time bins was assumed.

## TBC2 · PROVED · Tensorized loss of association

Each independent block has response degree at most six and therefore obeys [UPC1–3](../phase-447-unpaired-counts/FINAL-MEMO.md). Only the 2g blocks of real and imaginary comparisons between bands 0 and 1 are informative for those hypotheses. All other blocks can be simulated identically. Within an informative block of n trials let M be binomial(n,1/2). The chi-square bound of UPC3 averages to at most

    h(n)=2/(n+1)+12/((n+1)(n+2))+(3/4)^n.

Indeed for M positive, 1/M ≤ 1/(M+1)+3/((M+1)(M+2)). Average the first fraction via the integral of the generating function and the second by inserting a weight 1−t in that integral. Substitution u=(1+t)/2 and enlarging to [0,1] bounds the latter integral by 4/((n+1)(n+2)). The zero case only enlarges this upper bound. Commands remain observed random variables.

For the independent block laws relative to the product of UPC null laws the second likelihood moments multiply. Triangle inequality through that product, followed by the two TBC1 transfers, bounds TV between the actual hypotheses by

    √((1+h(floor(5555/g)))^(2g)−1) + 2(√E+E).

The [check](checks/) rounds upward before exponentiation and encloses square roots by integer arithmetic. [Rows](experiments/blocks.txt) give g, shortest length, occupancy and TV ceilings in millionths, then a risk floor in millionths. Even granting ten bins per setting (90 bins total), every estimator has worst-case squared loss at least .357951 by the common-mass argument. With only setting boundaries it is at least .485033. At 25 bins per setting this lower bound no longer separates from .124766. This is not evidence of a threshold.

## Scope and OPEN

Against ten bins per setting the [HFO3](../phase-444-heterogeneous-fanout/FINAL-MEMO.md) upper bound leaves a gap of at least .233185 on the same input family, with fine timing instead of coarse readout. The comparator may even use the identical seven paths and ideal detectors. The advantage concerns timing resolution with a fixed randomized probe protocol. Arbitrary alternative probe schedules, detectors recording more than counts, active controls, bandwidth costs and general marginal receivers are unresolved. Test whether sorting probes by sign removes the separation.
