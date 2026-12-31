# Exact high-rate frontier and rigidity of efficient signal planes

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [BM](COMPLEMENT.md) with a signed D,V price and unequal C coefficients even when the complementary weights vanish. Apply [BN–BP](RATE-TRANSFER.md) to the resulting rank lines. The tilt and constants were selected after exploration. [Rational replay](checks/high_rate.py), [output](experiments/high_rate.txt). Priority OPEN.

## AP1827BQ · PROVED · Signed price and spectral tilt
Work in the [BM1826K](../phase-1826-balanced-compressions/FINAL-MEMO.md) coupled local relaxation at the two-electron disk origin, vacuum aperture efficiency 4/5. In [BI](SPLIT-ANGLES.md) and [BL](COMPLEMENT.md) replace the factor 5β on the squared ordinary correction amplitude by

    K = (1,−2) M (1,−2)ᵀ = 536/75,
    M = [[68/25,2/5],[2/5,113/75]].

All older bounds using BM1826A remain valid for this common relaxation. Indeed (71/25)I−M has positive diagonal and zero determinant, so the coupled derivative penalty is stronger. C alone is unchanged.

### Relative sign
Use the signed donor coordinates of BM1826K, with V divided by two on the primal side. On branch A the term replacing orbital j in the written ordered wedge by its opposite has imaginary coefficient c_j. Contracting that replacement at position j has the same sign as contracting the original at position j. The derivative along u_j thus has signed D coordinate s_j c_j after imaginary extraction. The V coordinate from the same branch is s_j y_j/2, since the single crosses with the same imaginary phase. The subtracted terms from the other order use real diagonal entries and vanish on imaginary extraction. On branch B both entries reverse sign and use p_j rather than s_j. Thus the BI coefficients −2γ and 4γ have relative ratio −2 in the actual signed basis. The four sign comparisons are replayed. The two orbital indices are orthogonal in this paired metric, so the inverse orbital penalty contributes through its trace as before. This argument changes the dual cost only for these specific tests.

### Tilt toward the more strongly missed orbital
Write x≥y≥z≥w for the local missed spectrum. Suppose y>0 and put X=(1−x)/x, Y=(1−y)/y and a=(X+Y)/2. In the leading eigenbasis weight the two C score tests by 1+d and 1−d, for 0≤d≤1. Keep the ordinary BI correction in principal coordinates with amplitude g≤2(1−d)/3, g≥0. Then the imaginary directional bound is Z/(1+Z), where

    Z = α[X(1+d)²+Y(1−d)²]/2 + 5d² + (5/2)(1−g)² + Ka g².

Indeed the signal sum stays 2b and the inverse C price is the weighted sum displayed before division by two. In the principal basis the test matrix has diagonal 1±v and off-diagonal modulus √(d²−v²). In BL's diagonal nuisance calculation replace 1−S_ii by 1±v. Since g²≤5(1−d−g)², the diagonal squared price is at most 5(1−g)²+5v². The off-diagonal perturbation has zero branch traces and opposite-branch squared mass at most 2(d²−v²), directly by its Frobenius norm. Its parity under the first index flip separates it from the diagonal terms. By PD1815B the additional price is at most 10(d²−v²). Dividing the combined price by two proves the formula including arbitrary complex rotations. For y=0 simply use the unpenalized value one.

## AP1827BR · PROVED · Two local lines
Let F be the normalized two-axis local mean of the coupled relaxation and t the local missed trace. Then

    F ≤ (7/24)(4−t),      F ≤ 1−t/6.

Equality in the second comparison requires t=0 or a balanced rank-one omission.

### First line
Use the ordered-box procedure of BM, including the high-trace analytic cut at 570/199. Replace 5β by K in its ordinary correction price. Also allow the tilted test above with

    d=α(Y−X)/(2(5+αa)),    g=min(2(1−d)/3,5/(5+2Ka)).

Freeze all trial values at the lower corner. Every coefficient of X and Y in the fixed price is nonnegative, so this is valid throughout the box. The other axis has the AX–AY bound E from BJ. The procedure compares the smaller of E and the test on the imaginary axis, averaged with E on the other axis, to the target at the upper corner. The [program](checks/high_rate.py) covers the ordered cube in 54160 terminal boxes using rational endpoints with denominator 131072. The analytic cut is valid since 5/18<7/24. No interpolation between sample spectra is used.

### Second line and its equality cases
For 0≤t≤1, BE gives F≤2/(2+0.4t)≤1−t/6, strictly inside by strict convexity. At t=1 the term q/(α+0.78q) strictly exceeds 0.4q for every fractional positive q, so equality requires a rank-one projection. AX then pinches a rank-one matrix of trace 1/5 into two rank-at-most-one blocks. Strict convexity of f requires the two branch masses equal, with a pole giving zero information instead.

For t=1+s with 0<s≤0.3, concavity of q/(α+0.78q) and transfer of mass to endpoints give D≥0.4+s/(α+0.78s) in BE. Thus 2/(2+D)<1−t/6 since 5−s>2.4(α+0.78s) throughout. For t≥1.5 the first line is strictly stronger. The remaining band is covered by 1606 terminal boxes using the tilted test and E with strict comparisons. The replay skips only boxes entirely inside the analytic ranges. This proves the equality restriction.

## AP1827BS · PROVED · Exact optimum above three modes per copy
For N independent copies, k retained modes, passive pooling with empty extensions and arbitrary collective decoding, the SLD trace mean J satisfies

    J ≤ min{7k/(24N), (2+k/N)/6}.

Choose a rank 4N−k missed signal projection as in BM and sum BR. For every integer 3N≤k≤4N the second line is attained: retain all modes on k−3N copies and the balanced rank-three output on the remaining 4N−k copies. Additivity and [SD1819A](../phase-1819-shared-disk/FINAL-MEMO.md) give the value exactly.

For literal signal subspaces equality forces that decomposition up to choice of local balanced omissions and output basis. Indeed every diagonal missed block is a projection by BR, hence its exterior column mass Tr(Q−Q²) vanishes. The global projection is block diagonal. With empty extensions the necessary restriction holds for every chosen rank 4N−k missed signal projection. No assertion about lossless decoding through arbitrary extra attenuation is needed.

By BO the optimal asymptotic shared minimum Fisher eigenvalue in units Nη² is therefore V(r)=(2+r)/6 throughout 3≤r≤4, using integer rounding from below. The infimal locally unbiased squared-error constant (input count times trace covariance) is 12/[η²(2+r)]. This uses ideal collective readout in the limit, not finite simultaneous SLD attainment. It resolves BP's high-rate test. At half budget the interval is now [5/9,7/12]. By BN the only remaining question for equality of the entire independent frontier is whether any finite bank beats 5/18 per retained mode.

## Open obstruction
For a local spectrum (1,0.3,0,0) the complementary tests vanish. The tilted trial still spends a worst-case price on all off-diagonal mass. Next retain the correlation of that mass with the principal angles in both score directions. Hardware and the other Grand Goal gates remain open.
