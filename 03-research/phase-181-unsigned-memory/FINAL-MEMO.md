# CLOSED · Unknown orientation costs half the certified contrast

## Record check

[Signed law](../phase-180-algebra-certificate/FINAL-MEMO.md), [pilot budget](../phase-179-flat-slater/FINAL-MEMO.md), [thermal distance](../phase-173-touching-windows/FINAL-MEMO.md), [sources](bibliography/). Route 180-1 reopens for magnitude only. Priority OPEN.

## USM1 · PROVED · Unsigned minimax law

Keep ALC1 but require only |C|≥c for 1/2≤c≤1. The strategy knows no sign and must be common to the promise set. The exact minimax half diamond error to the same target P is

    1−c/2.

For the upper bound use ALC1 symmetrization and then fully remove occupation coherences. The common survival probability p≥|C| by Kraus Cauchy–Schwarz. The map therefore contains p times complete occupation dephasing with a completely positive remainder. On the pinched space dephasing equals half P plus half P followed by a π phase on rail one, since each complementary pair contains exactly one string with that rail. Hence the target has weight at least c/2.

For the lower bound first apply P, then on every doublet independently of its label apply the qubit channel c id + (1−c) Ad_X where X swaps the two strings. Consider either this channel or the same channel followed by a π rail-one phase. Their contrasts are c and −c since X sends each complementary matrix unit to its reverse. Their equal mixture measures the occupation with noisy effects

    F_y = c |y><y| + (1−c) |y'><y'|

and prepares y. In particular F_y≤c I. For any fixed shared seed the encoder adjoint is unital, so the pulled-back effect compressed to an input doublet still lies below c I. On a Bell input of that doublet and a reference the unnormalized reference state for y is half the transpose of the compressed effect. Its operator norm is at most c/2. Whatever state the decoder prepares, its joint overlap with that Bell projector on this branch is at most c/4 (contract the reference state against the transposed doublet compression of the decoder state and divide by two).

For more than one doublet the branch bound must be summed with care. Test a uniform classical choice of input doublet, with its label in an additional reference register, and the corresponding Bell state. Use the projector controlled by that register onto the respective Bell pair. For each y, retain the factor tr(P_j σ_y) in the preceding bound, with P_j the doublet projection and σ_y the decoded state. These factors sum to one over labels. Dividing by N/2 labels and summing N outcomes gives overlap at most c/2. Averaging over seeds preserves it. At least one sign thus gives error at least 1−c/2. This lower bound assumes no classical input-to-decoder bypass beyond the channel, as in ALC1.

The price relative to signed recovery is c/2. It concerns preservation in a specified orientation. A different statement remains true: for each channel individually one of two final rail phase choices achieves error at most 1−c. Estimating a sign-invariant relative overlap does not require preserving this orientation.

## USM2 · CONDITIONAL · A simultaneous finite pilot certificate

Keep the FSL3 four-rail experiment, fixed mask (absorbed as a known output phase in the effective contrast), stationary memory, independent trials in the vacuum comparison and a predetermined sign schedule. On timeout issue no certificate. Group the 1784 successful pilot signs in chronological disjoint pairs and count disagreements L. Given the flag pattern each pair disagrees with probability (1−s_i s_j C²)/2, independently across disjoint pairs. For |C|≤c these probabilities are at least (1−c²)/2 even when the signs drift. Coupling by independent uniform variables bounds the probability of L≤l and completion by the lower binomial tail with 892 trials at that minimum probability. No timeout penalty is needed because failure to finish never certifies. TWC2 bounds the change in event probability by 1/4000000 for the entire run. The thermal guarantee is unconditional, not conditional on completing.

| Maximum L | Certified magnitude floor | Upper false issue probability in billionths |
|---|---:|---:|
|0|0.99|133959|
|10|0.97|212494|
|30|0.94|515129|

The [exact check](checks/unsigned.py) and [receipt](experiments/unsigned.txt) give a sum below 0.001. Thus even selecting the strongest passing row has simultaneous false certification probability below 0.001 by union bound. No added slots or knowledge of the individual sign changes is needed. For example L≤10 certifies that one of two orientations gives protected error at most 0.03, whereas using only the magnitude promise gives the sign-blind minimax bound 0.515. These statements concern the underlying single-use channel, not the thermal risk of a future implementation of its controls. No guarantee of passing frequency or independent sign standard is assumed. A posterior selection of a reconstruction risk bound would require separate inference.

Next resolve whether a multi-use relational encoding can remove this orientation cost for a stable but unknown sign without external calibration.
