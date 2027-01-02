# Calibrating a hidden detector from the retained permutation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [parity law](../phase-2933-parity-spectrum/LAW.md), [loader](../phase-2927-charge-loader/LAW.md). Reopen 2933-5,7 with unknown response. Budgets selected analytically before data.

## PR2934A · CONDITIONAL · Two records
Take k=2, disk radius R=.12, fixed unknown loader angle and phase, losses and thermal comparison as in CL2927A–F. After the passive arm axes and loss apply the ideal private signs and fresh uniform permutation P of DT2932A. Assume a fixed memoryless four-bit POVM blind to settings and keys. Both records include the axis and decoded word P⁻¹y. Only the retained record includes P. Discard sign keys throughout. No rerouting after learning, pre-erasure storage or modification of the decoder in the erased class. These restrictions define the experiment.

For a candidate fixed output permutation a define λ_a by DT2932B applied to the channel with outputs relabeled by a before undoing P. Require max |λ_a|≥.9. This is a class promise, not a known detector or a conclusion from the pilot. It contains every deterministic port permutation and arbitrary mixtures with at least 14/15 weight on one such permutation since the other coefficient is at least −1/2. Also report a subclass where fewer than two input particles never report a pair. No Gaussian null test is being performed.

## PR2934B · PROVED · Six corrections
Compute D(P⁻¹ a y) for every candidate from each retained record. The four permutations preserving all three partitions into complementary pairs are identity and the three double transpositions. They preserve D and form a normal subgroup by conjugation. Left multiplication by any of them gives identical statistics for every P. The full action on the three partitions is onto since site transpositions induce distinct transpositions, so six representatives suffice. For a fixed permutation fault, composing with a gives λ equal to (f−1)/2, where f is the number of fixed partitions: same-or-complement probability is f/3 and all other pairs are neighbors. Thus the six corrections include one ideal correction without identifying every wire.

In the perfect inventory and vacuum comparison, for complex target z and axes X,Y the vector of signed means as a complex number is u_a z, and on +X references u_a=s M exp(iφ)λ_a by DT2932B and CL2927C–D. Here s=pη²∈[.225,.4096]. Use XX and XY respectively: the loader has no 01 amplitude, so the cross term between 10 and 01 vanishes. Single-arm coherences do not enter the product. The best modulus is at least .9s(1−.15²/8).

## PR2934C · PROVED · Selection without a separate calibration split
Spend 30000 references equally on both axes. Let U_a be the two sample means written as one complex number. Select the largest |U_a| with fixed tie order. With t=.04 the probability that any error exceeds t is bounded by

    48 exp(−30000(.923t)²/4).

Indeed one of eight equally spaced projections exceeds .923t. The two independent half-samples have ranges of length two before weighting, and squared direction cosines sum to one, giving the exponent by Hoeffding. Union over six candidates. For the no-pair-creation subclass take t=.03 and divide the exponent magnitude's denominator factor 4 into the expression 4(.411+2·.923t/3) instead. This is Bernstein applied to the weighted centered sum with variance at most 15000·.411 and summand magnitude at most two, since D² requires both particles transmitted. No independence between candidates is needed.

On the good event the selected empirical denominator is at least .9s(1−.15²/8)−t. Its error relative to its own true coefficient is at most t, even after selection. This uses the same pilot twice without assuming unbiased selection.

## PR2934D · PROVED · Risk
Use 40000 fresh targets equally on the axes, with B the selected complex sample mean. Project B/U onto the disk and return zero for zero denominator. Conditional on the pilot, the root mean squared fluctuation of B is at most sqrt(4v/40000) with v=1 or v=s in the subclass. Nonexpansiveness of projection and the triangle inequality bound good-event risk by

    [(sqrt(4v/40000)+Rt)/(.9s(1−.15²/8)−t)]².

This decreases with s in either case by division through by s. Add 4R² times the sum of pilot failure and ε=580000 exp(−20)+10^−8 for the actual inventory and thermal field. Use 2500 additional disabled trials as in F. Total cost is 72500 attempts, 290000 sensed bits and at most 362500 stored permutation bits, apart from shared task metadata.

## PR2934E · PROVED · Erased lower bound
Grant even the true response and nuisance parameters. Choose a fixed transposition and perfect entangling angle. In the comparison, for any product of two local rail bases the θ-dependent contribution on the four transversal outcomes is proportional to D: each arm's off-diagonal element changes sign between its two complementary rank-one outcomes. Loss removes that contribution. PS2933B,E annihilate it after routing-key erasure. Thus even adaptive choices among these bases and the same θ-independent standards produce identical transcript laws across the disk by induction. The average squared risk at two antipodes is at least R² by expanding the squares, and the zero estimate attains R². Projecting to the disk before comparison transfers a lower bound R²−4R²ε to the actual experiment. This is a minimax bound for the two specified classes, not pointwise superiority at each channel. If the permutation could be fixed instead, a known wire swap could simply be inverted.

## PR2934F · NUMERICAL · Paid comparison
[Exact replay](checks/control.py) and [output](experiments/control.txt) give retained minimax risk below .008523, or .002432 in the subclass, versus erased risk above .014331 in both. The latter subclass separation exceeds a factor of five. The first script incorrectly used a fixed-axis overlap instead of the conjugacy average and failed its multiplicity check. A split pilot bound also failed to certify the broad comparison. The simultaneous bound C supersedes it. The replay uses rational arithmetic after correcting a float comparison.

For 2500 disabled trials with zero full reports, reject a comparison vacuum-to-full rate ≥.002 with false exclusion probability at most .998^2500+ε<.012. This follows from independent comparison trials and full-record contraction. These standards distinguish the extreme examples of PS2933G, not all upward rates. No observed data or certification of the class promise is assumed.

## PR2934G · NO-GO · Calibration boundary
Even unlimited calibration cannot restore the erased transposition signal under A, since E grants full detector knowledge. Conversely an all-empty detector makes both records useless and violates the visibility floor. The advantage is neither a universal device improvement nor a gain over every signal-subspace receiver. Next seek a bound conditional on a data-dependent visibility certificate without a promised floor, with a priced inconclusive outcome.
