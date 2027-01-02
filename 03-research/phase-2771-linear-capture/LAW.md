# A finite switched receiver above the retained ceiling
## Record check
[Screen](bibliography/), [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), [edge certificate](../phase-2769-edge-rank/LAW.md) and [controls](../phase-2770-coupling-price/LAW.md). Bypass the large asymptotic constants by certifying a different receiver directly.

## LC2771A · CONDITIONAL · Model
Use CP2770A at η=4/5, ideal complex couplings, empty storage, sharp sea and the fixed equiprobable Paper 02 pair. Use y in [−1,1] and normalized time t=(1+y)/2. Count every trial. Compare against the certified unrestricted retained receiver, not a universal electronic benchmark.

## LC2771B · PROVED · Coarse optimal envelope
For completeness M,K in CP2770D are both below 10¹⁶. Indeed ER2769A gives ||D(λ)||≤204 on [0,1]. The positive constraint map of Paper 02 equation linear then gives ||W₀||_HS≤204√2. The two pole distances satisfy 1/8≤p≤253 and 11/8≤q≤253 by diagonal positivity and testing the two coordinate vectors. Thus δ=η(p+q)≥1.2 in the residue formula, each residue norm is below 600 by the adjugate formula, both absolute frequencies are below 1/2 and each scalar normalization below 3. Passing from the two b profiles to orthonormal columns costs less than 4 by their Gram determinant d² with d>.377 and trace ≤2. The resolvent polynomial coefficients satisfy |d_l|≤1 as in ER2769C. Each transformed profile after including the scalar normalization is bounded, also for its s-weighted time derivative, by

    6 Σ (n+1)² 7ⁿ/n! = 6·71 exp(7) < 10⁶,

since s=min(t,1−t), s|dx/dt|≤2 and 2s≤1. Summing two poles and allowing √2 for the row norm gives the claim since raw graph normalization has norm ≤1. This is far too loose to guide hardware.

## LC2771C · PROVED · Direct competitor
Let g be the two complex columns from the [embedded vertices](checks/control.py) divided by 100000, zero at both endpoints and linear between normalized knots k/200. For Gram G take Gram–Schmidt in column order, giving F=gC with C*C unitarily equivalent to G inverse. For raw covariance M=g*Kg the probability of the first bit alone being occupied is

    η M₁₁/G₁₁ − η² det M/det G.

This follows from the first normalized column and the determinant under congruence. Guess plus on that word, minus otherwise. No approximation of an optimal eigenbasis enters.

## LC2771D · PROVED · Integration rules
Write h=1/200. The hats have mass matrix h(4,1)/6 on diagonal and first off-diagonal. The imaginary sea kernel entry for index difference n (row minus column) is

    h/(12π) Δ⁴[n³ log|n|],

with centered fourth difference and zero at argument zero inside the brackets. Indeed the two hats convolve to four unit boxes after scaling. Four integrations of PV(1/x) give x³ log|x|/6 modulo cubics, yielding this stencil by box integration. Equivalently smooth the kernel first and pass to the limit in the continuous fourth primitive. Add half the Gram. For the signal moments each hat integrates y^n with measure dy/2 by the centered second difference of 50 y^(n+2)/((n+1)(n+2)) at spacing .01. The two overlaps combine with signs ±i and the rank-one term carries factor 1/2.

## LC2771E · NUMERICAL · Outward budget
The [replay](experiments/control.txt) uses rational center arithmetic. As in ER2769D the π error is below 10⁻³⁹. The degree 69 cosine and degree 70 moment tails plus coefficient truncation at scale 10²² cost below 10⁻¹⁹ uniformly by the checked exponential majorant. Each integrated hat component adds ≤71/10²² rounding. Vertex components are below 3. Thus each complex overlap error is below 10⁻¹⁶ by summing 199 hats, and the raw signal covariance error below 10⁻¹⁴ per entry (each raw column norm below 3 by the vertex bound and each b norm ≤1).

For log k split off powers of two and use 30 atanh terms with argument ≤1/3. Each part costs less than 2/10²² including truncation, hence log error below 2·10⁻²¹ for k≤201. With stencil absolute sum 16 and |k|³≤201³ this costs below 4·10⁻¹⁷ per kernel entry including π rounding. Summing fewer than 40000 products bounded by 5 gives total raw covariance error below 10⁻¹⁰ per entry. Exact Gram lower bound .979 follows by diagonal dominance. True entries have magnitude below 5 by contraction. Expanding two determinant products gives error below 21·10⁻¹⁰, so success error is below 10⁻⁸. The rational center lies strictly between .667413 and .667414. Consequently success lies in [.667412,.667415], above .664869 by more than .00254.

## LC2771F · PROVED · Actuator price
Convexity and exact segment differences give squared row peak below 4.20 and squared derivative below 167860 before orthonormalization. After multiplying by C, use ||C||≤1/√.979. CP2770C with m√η=2 then yields dimensionless coupling peak below 4.15 and derivative below 866, at H=0. For T=100 ps sufficient budgets are 415000 s^(−1/2) and 8.66·10¹⁷ s^(−3/2). These are sufficient, not necessary. Corners are allowed by the Lipschitz contract.

## LC2771G · OPEN · Boundary
The improvement is small and binary. No thermal guarantee, calibrated sample separation, electronics bandwidth or macroscopic advantage follows. The next comparison must retain the thermal change of both the incoming excitation and the common bath, and provide a uniform retained benchmark at the same temperature.
