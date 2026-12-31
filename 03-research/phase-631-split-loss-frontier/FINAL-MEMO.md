# CLOSED · Split loss and a noisy first record

## Record check

[630-1](../phase-630-self-calibrated-frontier/FINAL-MEMO.md) reopens with three distinct transmissions. [628](../phase-628-connected-port-law/FINAL-MEMO.md) treats correlated detection flags. [Search limits](bibliography/README.md). The absolute scale reference, fractional allocation and drift radius were selected after design. [Rational checks](checks/split.py) support the [receipt](experiments/split.txt). No priority clearance.

## SLF1 · PROVED · Observable scale and its obstruction

Use [629](../phase-629-signal-bath-frontier/FINAL-MEMO.md) with independent fresh attempts and perfect supplied tag. First read one bath occupation with transmission a, observing Z. After outcome z choose the other bath occupation with recorded probability r_z, otherwise one uniform equatorial signal count. Transmissions b for bath and s for signal include storage. All three are unknown interior constants. Use independent thinning without dark counts, with b the same after either first bit. The conditional correlations come from the same two bath modes in every setting.

Let u=am, v=bm, κ=h−m² and ρ=κ/m². By the joint click probability abh the second bath probabilities are

    B₁=v(1+ρ),    B₀=v[1−uρ/(1−u)].

For positive completion rates the records identify u, v=uB₁+(1−u)B₀ and ρ=B₁/v−1. Signal records identify s from their mean and the two phases from their harmonics provided the signal allocation is positive. The bath scale is free: change m locally, set a=u/m, b=v/m and h=m²(1+ρ). At interior parameters this leaves the experiment invariant. Thus the independence null can be tested but nonzero absolute κ cannot be estimated consistently without more information. A reference sending a definite occupation to the first counter identifies a and restores the scale if its response transfers.

## SLF2 · PROVED · Efficient frontier in the specified policy class

At κ=0 use the normalized efficient informations X,Y of SCF1. Include a fixed positive fraction of first-counter references and write the following per live attempt, before multiplying both fractions by the live share. Set

    t=u r₁+(1−u)r₀,    K=ab(1−m)²/[(1−u)(1−v)].

Then for the bath-first policy with uniform signal axes

    X=(1−t)(1−√(1−s)),    Y=K r₁ r₀/t

with zero Y for no completion. Indeed the likelihood factors into first-bit, conditional bath, signal and independent reference terms. In coordinates (a,u,v,ρ), the first-bit score is orthogonal to the conditional scores, and the reference isolates a. At ρ=0 the B derivatives in u vanish. Eliminate the common level v: the difference of the ρ derivatives is v/(1−u), so the efficient ρ information is

    [u r₁(1−u)r₀/t] [v/(1−u)]² /[v(1−v)].

This is the weighted variance of the two slopes using Bernoulli information. Transform to κ by dividing by m⁴ at independence, then normalize by 1/[m²(1−m)²]. The derivative of κ with respect to the scale at fixed ρ vanishes here. This explains why the reference only costs its allocation at this point. The signal calculation follows SCF1 by reflection, with the same completion policy for both tags. No equality at nonzero κ is inferred.

For a prescribed t put d=min(u,1−u). The largest product r₀r₁ equals t²/[4u(1−u)] for t≤2d, and (t−d)/(1−d) otherwise. Indeed the two completed masses sum to t and their product is maximal at equal masses until the rarer outcome is exhausted. Thereafter complete every rare outcome. This is a pointwise envelope for this policy class, not an assertion of optimality among general adaptive mode mixtures. One may implement a constant pair r₀,r₁ without first learning u.

At m=0.10, a=0.95, b=0.90, s=0.96, choose r₁=1,r₀=1/4 and spend 5000 of 100000 attempts on the scale reference. Then X=0.51585 and Y>0.62 including the overhead. The sum exceeds 1.135, beating even the lossless prechosen plane frontier of SBF2 with oracle nuisances. These are expected Fisher fractions for stationary thinning, not a realized precision or a claim of interaction at independence. The extra resources are conditional switching, a known occupied reference and the supplied tag.

## SLF3 · CONDITIONAL · Correlation test with bounded response drift

Use the same allocation. Keep the first 8000 completed bath reads after Z=1 and first 18000 after Z=0. Abstain if short. Allow the second bath efficiency to vary across time and first outcomes within any common interval of width 0.005. Thinning is independent of the unseen current bath occupation conditional on the first record, selection and history. Assume stable first transmission and fresh iid source. No stability of the signal detector is needed for this test.

Reject independence when the two empirical completion rates differ in absolute value by more than 0.045. Under independence the predictable means lie in an interval of width at most 0.005 since the remaining true probability is m in either arm. Deviations at most 0.02 in each stream suffice for validity. For power take m=0.10, a=0.95, h=0.02 and b in [0.8975,0.9025]. True conditional occupations are 0.20 and (m−0.20u)/(1−u), respectively. Even the least favorable observed gap exceeds 0.09. Hence both errors within tolerance force rejection. This alternative differs from the point used to evaluate Fisher information.

For a stream of k selected outcomes the tail is at most 2 exp(−2k·0.02²) by conditional Hoeffding. To handle random quotas extend the independent input process past the deadline for the proof only, drawing each completion decision before seeing its second count. A shortage under the alternative costs at most exp(−2(np−k)²/n) per arm with n=95000 and p=u or (1−u)/4. The 5000 separate first-counter standards estimate a to ±0.03 except with probability 2 exp(−9). The receipt bounds the combined failure below 0.005. Under the null shortages cannot increase false rejection and only the two stream tails are needed. The test does not use the scale estimate for rejection.

The width restriction is a physical assumption, not verified by first-counter standards. If b can differ arbitrarily by first outcome, a null can reproduce the example by choosing m′ larger than both observed rates and u, a′=u/m′ and b′_z=B_z/m′ in the absence of first calibration. Even with a fixed by calibration, small enough ρ at interior b can be absorbed by b′_z=B_z/m with the same m. Thus separate second-branch qualification remains relevant.

## OPEN

Determine whether randomized standards can eliminate the assumed drift width while retaining the adaptive advantage and an honest finite confidence statement. Test the four-mode control bound under imperfect mode selection.
