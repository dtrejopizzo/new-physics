# A two-counter ceiling without reflection symmetry
## Record check
[Screen](bibliography/), [transfer](../phase-2834-guard-transfer/LAW.md), [dual](../phase-2833-sobolev-ceiling/LAW.md), [scores](../phase-2830-loss-readout/LAW.md). Reopen 2834-7. The preliminary arithmetic used a profile distance directly as an information cost. Discard that run. Section G charges the full Lipschitz factor. Grid and rounding chosen after inspection.

## CP2835A · CONDITIONAL · Access
Keep GT2834A and the sharp midpoint y=0. Allow all complex terminal pairs meeting the guard cap. GT2834E replaces them by ideal columns .8√k X with X*HX≤I, k=1.00381. Work in the complexification of SC2833A. In its real basis let M be the midpoint covariance including .64 and Y the half difference, purely imaginary skew with entries iN/2 up to overall sign by the two conjugate source amplitudes of LR2830D. Thus the repaired covariance endpoints are kX*(M±Y)X. Both are between zero and .8I by the H floor .83 and physical contraction before .64. This question concerns quantum Fisher information for mixing the endpoints with weights (1±y)/2.

## CP2835B · PROVED · Gaussian comparison
Diagonalize kX*MX as diag(a,b) by rotating the columns. Write kX*YX as [[u,h],[conj(h),v]]. Set A=a(1−a), B=b(1−b), Q=a+b−2ab, e=|h|²−uv≥0 since Y has at most one positive and one negative direction. Define

    G=u²/A+v²/B+4|h|²/Q.

Zero denominators contribute zero since endpoint positivity then kills the relevant tangent. For a Hermitian score R with diagonal u/A,v/B and upper entry 2h/Q, direct substitution gives both tr(kX*YX R)=G and tr(diag(a,b) R diag(1−a,1−b) R)=G. This is the Gaussian tangent value. We will separately charge the departure from that tangent. Since |u|≤a, |v|≤b and |h|≤√(ab), the diagonal scores are bounded by 5 and the off diagonal by 5 using Q≥.2(a+b). Hence ||R||HS≤10.

## CP2835C · PROVED · Lift
Put F=X R X*. In SC2833 coordinates let z be its entrywise imaginary part, a real skew array. The trace pairing gives G=k|〈N,z〉|. Write V(F)=tr(M F (H−M) F). This nonnegative quadratic form on Hermitian arrays splits into real and imaginary contributions by conjugation invariance. Its imaginary part contribution is exactly 〈z,Lz〉 by expanding the trace with each skew entry counted once. Furthermore

    G ≥ k tr(M F (H−kM) F) ≥ k[1−4(k−1)] V(F).

The first inequality replaces I by X*HX in the variance, the second uses M≤.8H. All products can be taken first on truncated columns and passed to the H limit by continuity. With D the diagonal derivative weights of SC2833C, ||√D X||op≤1/√α, so the weighted skew norm of z is ≤10/(√2 α). In fact |u|/A≤2 since |u|≤min(a,1−a), likewise for v. Thus ||R||HS≤√58 and the weighted skew norm is below 6/α. Applying the same dual residual as SC2833C–F gives

    G ≤ √(k C G/[1−4(k−1)]) + 6k ε,

where C≤.033732052 and ε≤.000000949. This step uses no decomposability of z. Squaring above the additive term gives G<.03441 by the [check](checks/control.py), since the squared left side after subtraction divided by G increases there.

## CP2835D · PROVED · Exact correction
At the midpoint the independent probabilities p for 00,11,10,01 are (1−a)(1−b), ab, a(1−b), (1−a)b respectively. The true probabilities are p−e on even words and p+e on odd ones by the two endpoint determinants. Their slopes s equal the derivatives of p under (a,b) moving with velocity (u,v), because the quadratic determinant term cancels in the endpoint difference. The only off-diagonal tangent is h in the single sector. In a diagonal state the symmetric logarithmic derivative has entries twice the tangent divided by the corresponding sum of probabilities by its defining anticommutator equation. Thus the actual information is

    Σ s²/(p±e) + 4|h|²/(Q+2e).

Null sectors have zero slope. Replacing e by zero gives G by independence. Only even sectors can increase it. Each contributes an increase e s²/[p(p−e)] bounded by e since |s|≤p−e. When p>e the factor multiplying e is also bounded by G times the sum of occupation odds divided by 1−e/p for 00, or inverse odds for 11, by weighted Cauchy on s/p using A,B. If p=e use zero increase.

## CP2835E · PROVED · Coupled bound
The same G controls e. Indeed |uv|≤√(AB)(u²/A+v²/B)/2, so e≤G max(Q/4,(A+B)/4). This prevents an uncontrolled double-count correction near a dark mode. Partition [0,.8]² into closed hundredth cells. Bound Q at vertices by separate affinity and A by the upper endpoint times one minus the lower, likewise B. Use upper odds, lower p and upper e in D, reverting to the unit factor if the denominator is uncertified. This covers every point including cell edges.

## CP2835F · NUMERICAL · Envelope
The [rational replay](experiments/control.txt) bounds the relative increase by .228592 across 6400 cells. This is an enclosure of inequalities, not an attained optimum.

## CP2835G · NUMERICAL · Physical comparison
GT2834E and the GT2834 replay give full response distance below (19.427−7) ppm before any reflection projection. GT2834F and LR2830E charge at most 15.18 times that distance, below .000189. Thus the actual midpoint information is below .042465. LP2831 achieves above .0319524, over 75 percent of the unrestricted two-row supremum for this bank. The tighter 93 percent comparison still needs the old symmetry restriction. Neither bound establishes finite-risk optimality, other clocks or universal passive limits. Next retain the negative odd-sector corrections and test whether complex compression can beat the real optimum.
