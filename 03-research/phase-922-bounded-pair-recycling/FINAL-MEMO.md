# CLOSED · Recenter charge without a population oracle

## Record check

[921 SPRX3](../phase-921-shared-pair-reference/) accumulates charge deterministically. [914](../phase-914-recycled-tracking-memory/) assumes known populations in a different clock problem. Use [920 UPTM2](../phase-920-uncapped-parity-tomography/) with one fixed aperture subspace and randomized settings. [Search](bibliography/). Priority pending. [Control](checks/reset.py) and [receipt](experiments/reset.txt).

## BPRX1 · PROVED · Sufficient persistent capacity

Use the uncapped parity class of 920 with fixed M,a and 2n independent copies, n sufficiently large. Allow charge-conserving instruments, fresh charge eigenstates and discarded charged outputs, no other phase resource. Only the pair register persists quantum mechanically. Neutral classical memory is free. Set d=floor(c₀√(log n/log log n)) for sufficiently small c₀. With one aligned sine reference of d levels and a persistent register of 6P+1 levels where

    P=ceil(n^(1/4) √d (log n)^(1/4)),

worst expected source trace distance is O_(M,a)(1/d), matching the upper rate in 920. More generally use any initial sine width 1≤D≤P, and sufficiently large P with P≥C_M d log n. The error is bounded by a constant depending on M,a times

    1/d + 1/D + 1/P + √(n log n)/P² + 1/n.

This is an upper bound only. Pair levels count coherent capacity. Incoherent charge throughput and arbitrary instrument complexity are separate resources.

## BPRX2 · PROVED · Reference process and boundary cost

Use the same d-dimensional aperture space on both members of every pair of trials. On the first measure its electron number r' there and set h=floor(r'/2). On the second implement SPRX3 on an independently chosen parity measurement, subtracting h pairs from every register shift and sending them to the environment in addition to the parity flag. Analyze first on a formal bilateral ladder. The shift on a charge r input is floor(r/2)−h. It does not depend on the setting. When outcomes are ignored the register diagonal convolves with the law of X=floor(r/2)−floor(r'/2): summing the rank-one effects kills all unequal input indices by completeness within each parity. Thus the marginal walk has independent symmetric increments, |X|≤d, E X²≤M² by 921's sector bound and number contraction under restriction (within each incident number sector the output count cannot increase). This is an unconditional statement. Conditioning on a measurement transcript need not yield a classical walk.

Index the physical register from 0 to 6P. Translate the supplied D-level packet from zero to 3P by adding 3P deterministic pairs. This shift uses incoherent charge, not extra phase information. After every block of b=floor(P²/(A log n)) data steps except the last, reset by the Kraus family indexed by integer l

    H_l |j⟩ = c_(j−3P−l) |j−l⟩,

where c is the normalized real sine vector of width P supported on 0,...,P−1, zero elsewhere. Sum of squares gives completeness. Discard l pairs if positive and supply −l if negative. On finite inputs one may instead supply a fixed 4P pairs and discard 4P+l, both nonnegative. The output diagonal is always supported on [3P,4P−1]. No reset label is used.

For t≤b and λ=10 log n/P, λd≤1 for the stated regime. The power series gives E exp(±λX)≤exp(λ²M²) since exp(u)≤1+u+u² for |u|≤1. Choose A≥100(1+M²). Then each pre-step marginal lies outside [2P,5P] with probability at most 2 exp(−λP+bλ²M²)≤2n^(−9) by exponential Markov applied in both directions. For general P the same conclusion holds once b≥1, automatic asymptotically under the stated lower bound.

Physically project onto [2P,5P] before each data step and abort on failure. All nonabort transitions stay inside capacity. To compare with the ideal transcript insert these checks from last to first. In each replacement the preceding state is the unchecked one, including classical records. A projection of failure probability u changes it by trace distance at most √u+u including an abort branch, by projecting a purification and then mixing in the failure branch. Subsequent channels contract trace distance (pull back any effect). Total discrepancy ≤n(√2 n^(−9/2)+2n^(−9)), also bounding any bounded risk change. This avoids assuming that the postselected walk still has independent steps.

## BPRX3 · PROVED · The phase error is outside the inverse problem

On the bilateral register take the angle density given for a finite matrix σ by Σ σ_(j,k) exp(i(j−k)t)/(2π). It is positive and integrates to one. A shift adds only a phase to amplitudes. On this diagonal a data step multiplies by the likelihood for its ideal POVM on a common phase-rotated copy: the amplitude for input x gains exp(it(floor(r_x/2)−h)), and within each output parity the common factor cancels. This holds for mixed inputs by linearity. The reset multiplies the Fourier coefficient at difference q by Σ_j c_j c_(j+q), directly summing H_l. It therefore convolves the angle density with the probability density |Σ c_j exp(ijt)|²/(2π). All finite-horizon matrices here have finite support.

Consequently the unchecked transcript can be sampled by drawing an initial sine phase and independent additive sine increments at resets, then sampling independent settings and observations conditional on that path. Calibration outcomes drop out of these likelihoods. The expected squared chord after s resets is

    2[1−cos(π/(D+1)) cos(π/(P+1))^s] ≤ π²[(D+1)^(−2)+s/(P+1)²],

by the sine recurrence in 921 and independence. There are at most n/b resets. The mean over trials of rotated source densities belongs to the same moment class, with expected distance from the true source ≤(M/2) times the largest rms chord by 921.

For each data trial choose uniformly among S≤4^d Majorana string settings of UPTM2, padding the test space to dimension d. For each string average its signed outcome multiplied by S times its selection indicator over all n trials. Conditional on the phase path this estimates its expectation on the aperture of the mean rotated source, with variance ≤S/n by independence. The same mean source works simultaneously for every string by linearity. Thus the full entry expansion and fit of UPTM2 apply with conditional stochastic error ≤exp(C d² log(d+1))/√n, absorbing √S. The phase-path error is added only after the fit by triangle inequality. This proves BPRX1 using b≥P²/(2A log n) for large n. Grouping settings deterministically by time would not justify that argument.

A reference of mean charge order d is necessary for error O(1/d) by SPRX2. The much larger sufficient persistent span is not known necessary. No finite-bandwidth hardware claim follows. Next separate actual phase diffusion from the capacity cost of avoiding boundary contact.
