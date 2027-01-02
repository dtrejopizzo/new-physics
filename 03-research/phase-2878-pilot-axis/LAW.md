# Learning a passive basis without fitting the actuator
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2877-7](../phase-2877-drive-symmetry/LAW.md), [weak capture](../phase-2875-short-sea/LAW.md). Replace plant identification by supervised endpoint marks.

## PA2878A · CONDITIONAL · Resources
Keep DS2877A with an unknown stationary common response, reset trials and the same feasible base command for every plant. Assume access to labeled pure endpoint preparations at one trial each and exact command rotations under DS2877B–C. Compare the empty strategy against any fixed-basis sharp sea score Jsea on this command, even granting the sea its optimal terminal rotation. Work at mixture midpoint y=0. No optimization over plant-dependent base commands.

## PA2878B · PROVED · Score geometry
Use SS2875 notation and Pauli matrices σ. Write S=(sI+m·σ)/2, Y=(dI+n·σ)/2. Rank at most one of both S±Y implies |m±n|²=(s±d)², hence m·n=sd. Also |n|≤s by the triangle inequality. For s>0 the empty SLD may be chosen as L=(n/s)·σ on the single sector and w=−d/(1−s) on vacuum. Indeed (SL+LS)/2=Y by the Pauli anticommutator. Thus J0=|n|²/s+d²/(1−s)≤s/(1−s)≤1/9. At s=0 take both scores zero. These formulas include collinear outputs.

## PA2878C · PROVED · Randomized pilots
For each of N pilots independently randomize endpoint sign a uniformly and axis j uniformly among three Pauli axes. Realize the basis via command rotation before the trial. Write C for click indicator, b for the ±1 clicked eigenvalue. Given a click the mark Z=3ab e_j has expectation v=n/s because E[C b|a,j]=m_j+a n_j and P(C)=s. Its squared norm is nine. Conditional on K clicks the marks are independent with this law by independent thinning. Estimate v by projecting ΣZ/(K+1) onto the Euclidean unit ball. Projection cannot increase distance to v (radial truncation). Conditional mean square error is bounded by

    [K(9−|v|²)+|v|²]/(K+1)² ≤ 9/(K+1).

Multiplying by s and averaging gives ≤9/(N+1) by integrating (1−s+st)^N from zero to one. No click floor is needed.

## PA2878D · PROVED · Empty outcomes
Estimate d by the mean of aC and s by the mean of C clipped to [0,.1]. Use their plug-in vacuum score clipped to [−1/9,1/9]. Since |w|≤1/9, its absolute error is at most (|δd|+|δs|/9)/.9 by subtracting the two fractions before final clipping. Both input mean square errors are at most s/N. By the L² triangle inequality the vacuum contribution to squared score error is at most .154/N. For the resulting observable X (estimated vector dotted with σ and estimated vacuum value), the expected midpoint weighted square error E tr ρ(X−L_full)² is at most 9.154/N by C and the Pauli square identity. Here ρ is the empty midpoint state and L_full includes vacuum. The arbitrary double-sector score is zero.

## PA2878E · PROVED · Operational comparison
Measure X by rotating the drive into its eigenbasis (any basis for a zero vector). Conditional on pilots let g be the derivative of its mean and V its midpoint variance. Then

    g²/V ≥ 2g−V ≥ 2g−tr ρX² = J0−tr ρ(X−L_full)².

Use zero at V=0, when g=0 by endpoint support. The left side is bounded above by count Fisher information by classical Cauchy. For independent pairs of target and uniformly randomized reference, the difference in X has mean yg and midpoint variance 2V. Thus its conditional squared sensitivity divided by variance per pair is g²/(2V). With total B and even B−N, expected summed pair sensitivity normalized by B/4 is at least

    (1−N/B)(J0−9.154/N) ≥ Jsea−N/(9B)−(1−N/B)9.154/N

by SS2875F. The benchmark B/4 times Jsea is the corresponding ideal paired score using all B trials and a known optimal score. This comparison concerns expected conditional local sensitivity, not uniform risk or an oracle using B unpaired target shots.

## PA2878F · NUMERICAL · Allocation
[Exact replay](checks/control.py) uses 2800 pilots, 48600 targets and 48600 references. The normalized additive shortfall is below .00630. This is an upper bound on the cost, not a positive advantage. It may exceed the entire score for weak signals.

## PA2878G · PROVED · Inference without disclosed slope
Retain each reference sign a. For candidate y average X_target−(1+ya)X_reference over M pairs. Its expectation vanishes at truth because averaging the reweighted reference reproduces the mixture. Each residual lies in [−3,3], so accept absolute means ≤√(18 log(2/α)/M). Indeed the centered log moment generating function has second derivative a tilted variance ≤9 by the range bound, giving two tails by exponential Markov optimization. Conditional and unconditional coverage are at least 1−α. The interval can span the whole domain if the empirical signed reference mean is small. A useful uniform width needs an independently justified contrast floor. Correlated drift, mixed thermal outputs and selection of the base command remain open.
