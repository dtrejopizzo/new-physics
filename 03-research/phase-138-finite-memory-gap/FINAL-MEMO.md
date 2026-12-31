# CLOSED · A finite comparison with calibration

## Record check

[Sequential experiment](../phase-137-sequential-disk/FINAL-MEMO.md), [charge kernel](../phase-134-relative-disk/FINAL-MEMO.md), [GS comparison](bibliography/), [exact arithmetic](checks/). Route 137-1 reopens with a finite horizon and unknown transmission. Priority OPEN.

## FMG1 · PROVED · Classical-record lower bound

Use n=50000 fresh SQM1 pairs in fixed order, one preparation from each source per pair, shared phases independently twirled between pairs. The target is the complex overlap h with squared Euclidean loss. The classical receiver may adapt using all earlier classical outcomes and perform any separable POVM within each pair. No quantum memory between pairs, entangled assistance, extra input standards or alternative source assignments are allowed on either side. Consider even a known fixed admissible channel. The full open h disk occurs by fixing one source at unit radius and varying the other.

On the square [−a,a]², a=0.3, the conditional Fisher trace per pair is at most 1/[12(1−2a²/4)] by SQM2 since p≤1/3 and k≤1. Conditional scores have zero mean, so traces add under adaptation. Take independent prior densities cos²(πx/(2a))/a on the two coordinates. Differentiating gives prior Fisher trace 2π²/a². The prior and observation scores are orthogonal in expectation. For any estimator projected onto the disk, integration by parts against the joint prior and data law gives expected scalar product of estimation error with joint score equal to two, since boundary density vanishes and each error derivative is −1. Differentiation is legitimate for arbitrary fixed history-dependent POVMs: finite-dimensional trace laws admit parameter-independent dominating measures from normalized traces, and informative likelihoods are affine and bounded away from zero relative to their central values on this square. Null outcomes can be omitted. Cauchy–Schwarz now bounds worst risk below by

    4 / (n/[12(1−2a²/4)] + 2π²/a²) > 0.00087.

This allows biased estimators and gives the classical side perfect knowledge of its channel.

## FMG2 · PROVED · Same-record attenuation error

Use matched TCF1 inputs with unknown λ≥0.99, arbitrary common noise occupation and independent captures. The first local flag records total charge and the complement label when applicable. Store the surviving logical qubit with known dephasing g, leaving flags unchanged. The second local flag also records charge. Use the RDI2 total-charge kernel on disjoint pairs of the n records, denoting the clipped estimate of D=λ² by B.

For x=T−4 the absolute deviation is bounded in the diagonal occupation experiment by the number of changed occupations among eight. Conditional on the initial strings those flips are independent with probabilities ≤0.01, and coherences do not affect charge statistics. The jth falling factorial moment of that number is at most c^j with c=0.08 by summing over ordered distinct indices. Thus E x²≤s=c+c² and E x⁴≤f=c+7c²+6c³+c⁴. With y an independent copy, splitting 1−K into (x²+y²)/4 and −7xy/16 and bounding the squared sum by twice the sum of squares yields

    E(1−K)² ≤ (f+s²)/4 + 98s²/256 < 0.04.

Consequently the root mean squared error of B² is below 0.0026 by clipping and |B+D|≤2.

## FMG3 · CONDITIONAL · A strict minimax separation

Assume ideal sector operations and known g=0.95 or 1, as in SQM3. On half the trials per axis use the joint logical sign in the odd subspace of matching labels, scoring zero elsewhere. This score has mean g D² h_axis/6 and second moment w²/6≤1/6 by SQM1. Let V be the two sample means multiplied by 6/g. Then E||V−D²h||²≤24/(n g²). Project V/B² onto the unit disk. The L² triangle inequality bounds root risk by

    (√(24/(n g²)) + 0.0026) / 0.99⁴.

Thus worst squared risk is below 0.00072 at g=0.95 and below 0.00066 at g=1. Compared with FMG1 this guarantees more than 17 percent relative reduction even at 0.95. Calibration uses all 100000 preparations exactly once. The cost of identifying g itself is excluded.

## Scope

The continuum realization inherits [UFD2](../phase-132-unflagged-disk/FINAL-MEMO.md) on independent instances. The bound does not establish a hardware advantage over every passive architecture. In particular the benchmark excludes coherent interference between successive packets. Next challenge the known g assumption and compare with direct storage of the full first packet where sector flags are unavailable.
