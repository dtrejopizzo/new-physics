# CLOSED · Two storage assignments suffice

## Record check

[Shared variance](../phase-174-dephased-anchors/FINAL-MEMO.md), [spectators](../phase-175-spectator-calibration/FINAL-MEMO.md), [thermal transfer](../phase-173-touching-windows/FINAL-MEMO.md), [sources](bibliography/). Route 175-1 reopens with physical storage routing. Priority OPEN.

## PRT1 · PROVED · A parity reduction

Partition the stored rails into the two HSM1 path pairs. Permit fresh stationary random number signs on the four rails of packet one, independent of the incoming states and controls. Write U,V for the products of the two signs in each physical pair, A=E U and B=E V. Require U and V independent with A,B in [a,1], a>0. Independence of the four signs is unnecessary. In particular distinct independent real rail visibilities at least d give a=d². The same channel then results from independent phase distributions with those real first moments by the binary occupation argument of DAC1.

Keep signal storage unchanged. Every surviving signal exchange changes all four occupations and therefore acquires mean AB. A pilot exchange on one pair changes just those two occupations and acquires its pair mean. The simultaneous accepted pilot signs factor given the flags because their ideal signs are deterministic and the two parity factors are independent. Neither within-pair dependence nor common phases change the flag law. Independence matters: U=V a single fair sign gives zero means with unit signal multiplier, while independent fair signs give zero multiplier at the same means. Even at positive equal means below one the common sign gives unit multiplier instead of A². This falsifies factorization from marginal means alone.

For anchor indices i=0,...,k with even k=6790, assign the tested logical pair to the first physical pair for even i and the second for odd i. Maintain this assignment through all retries of that anchor. Apply the inverse after storage before readout. This requires a coherent pair swap on packet one with no additional error. Its second quantization conjugates diagonal number phases by the permutation, so no residual fermionic exchange sign remains. The drifting sign acts on packet two as before. No extra input is used.

## PRT2 · PROVED · Calibration and drift

Pre-generate independent pilot attempts as in SPC1. For one anchor with geometric waiting time of parameter p=(199/200)^4/2, the number N of accepted spectator signs including the terminal attempt satisfies

    E z^(−N) = p f / (1−(1−p)f),    f=1−p+p/z.

This follows by conditioning on the waiting time and summing the geometric series. Each physical pair serves as spectator for at least k/2 independent anchors. Thus for z=53/50 the chance of completion with either count below 3000 is at most twice z^3000 times the displayed transform to power k/2. The [receipt](experiments/pairedcost.txt) bounds this below one millionth. Return zero on shortage or timeout.

Conditional on all successful scheduling flags and times, pool the first 3000 accepted spectator signs of each type. Their average clipped to [a,1] gives x independent of W with mean square error about m=(A+B)/2 at most v/6000, v=1−a². The conditional variance trace of W is at most 24/(5k)+v/k by DAC1. Without drift each bracket has mean multiplier m after correcting the data sign, since its endpoints have opposite assignments. For a group with one transition the loss from m is at most one, because each data sign differs from at most one endpoint and the corresponding mean is at most one. For two or more transitions the loss is at most two. These losses are nonnegative and telescope in budget across disjoint transition intervals. Hence E W=AB c h with m−J/k≤c≤m.

## PRT3 · CONDITIONAL · Fixed resource comparison

Set u=J/(2k)<a. Divide W by x²(x−u) and project onto the disk. The numerator bias given x has norm bounded by

    u + (1−a)²/4 + 3|x−m|.

Indeed center c at m−u, use m²−AB=(A−B)²/4 and bound the derivative of y²(y−u) by three on [a,1]. Quadratic mean triangle inequality gives the risk bound

    [24/(5k)+v/k+(u+(1−a)²/4+3√(v/6000))²]/[a²(a−u)]² + 3 × 10^(−6).

The allowances cover BRR timeout, shortage and full TWC2 transfer with the additional local switches. The classical simulation still includes these local operations. With each independent exponential coherence time at least n times the common delay (including switches modeled as instantaneous), use a=(1−1/n)². The [exact check](checks/pairedcost.py) rounds the square root up by integer arithmetic.

| Maximum changes | n | Risk upper millionths |
|---|---:|---:|
|0|110|860|
|50|200|853|
|100|500|862|

All are below 869 millionths under the same 50000-pair budget. The routing errors and parity independence require validation. Next determine whether arbitrary correlated rail signs can be handled without inferring a four-rail moment from two-rail marginals.
