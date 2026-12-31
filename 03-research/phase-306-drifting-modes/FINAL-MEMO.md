# CLOSED · Three compatible outputs with drifting response

## Record check

[305-1](../phase-305-finite-resolution/FINAL-MEMO.md) reopens with a vacuum rail and pre-draw drift. [Search](bibliography/). Priority OPEN. Use the FRS1 stationary band and unit aperture. Numerical design choices were selected after bounding candidate variances.

## DMO1 · PROVED · Compatible moment kernels

Normalize e proportional to 1−(2t)^32 and o proportional to t times that envelope on [−1/2,1/2], zero elsewhere. Both are continuous with bounded weak derivatives (before normalization at most 64 and 33). Let v be an independent normalized vacuum rail. The three output modes are

    (e ± (i o + v)/√2)/√2,      (i o − v)/√2.

They are orthonormal on the extended space, hence their number projections commute. Read one per copy. Denote the first two ideal probabilities' half-sum and half-difference by P,D and the last probability by Z. In this memo A=(∫e)² and B=(∫t o)². Let C,S be the normalized cosine and sine transforms as in FRS1 and r=1/2. Expansion gives

    P=A/(4π) ∫m W,    D=√(ABr)/(2π) ∫u m CS,
    Z=(1−r)B/(2π) ∫u² m S²,    W=C²+r B u² S²/A.

Write c=∫t²e/(2∫e), s=∫t³o/(6∫t o). Taylor bounds give 1−cu²≤C≤1−cu²+cu⁴/48 and 1−su²≤S≤1. The [rational check](checks/drift.py) verifies by substitution that 1−.04u²≤W≤1 (use convexity of the upper polynomial in u²), 1−CS≤.064u² and 1−S²≤.048u². Thus P≤1/6 and Z<.005.

Let α,β be the constant and linear projection coefficients, and γ the coefficient against the normalized second Legendre polynomial √(5/2)(3u²−1)/2. Then

    |2πP/A−α| ≤ 1/75,     |3πD/√(ABr)−β| ≤ .024,
    |K Z−J P−γ| ≤ .046,
    K=3√(5/2)π/[2(1−r)B],    J=2√(5/2)π/A.

For the first two integrate as in FRS1. In the last error the two terms have opposite signs, so bound the larger magnitude using ∫u⁴=2/5 and ∫u²=2/3.

## DMO2 · CONDITIONAL · Risk at 100000 slots

On each fresh copy draw privately among +,−,Z,empty,filled with probabilities .28,.28,.14,.22,.08. Conditional on prior history, all five potential binary means have the same affine response d_i+G_i p with .8≤G_i≤1 and 0≤d_i≤1−G_i fixed before this draw. The profile is fixed. This permits arbitrary feedback from previous reports. Trusted controls have ideal probabilities zero and one.

For setting j of probability q use the empirical average of

    c_j + 1{setting=j}(Y−c_j)/q,

with centers .5,.5,.1,.1,.9 respectively. Write U,V for the half-sum and half-difference of the first two averages, T for the third, E,F for the controls and Ghat=F−E. If Ghat<.75 output .5. Otherwise use the clipped polynomial with coefficients

    αhat=2π(U−E)/(A Ghat),
    βhat=3π V/√(ABr),
    γhat=.1 [K(T−E)−J(U−E)]/.9.

The slope deliberately retains gain shrinkage. The curvature estimate is shrunk more strongly because its count noise is amplified by K.

**Proof.** After subtracting the corresponding predictable means, each average is martingale noise, including when the average gain Gbar is random. For a linear combination the variance is bounded by the sum of squared weights times E[(Y−c_j)²|j]/(Nq_j), by dropping the squared conditional mean of the random part. The five second moments are bounded by .25,.25,.18,.17,.17 using the ranges above. In particular the centered gain increment before averaging has variance below 3 and magnitude below 14. At tilt −.01 use exp(x)≤1+x+x² for |x|≤.14 and iterate conditional expectations. Fallback probability is at most exp(−N(.01·.05−.0003))=exp(−20).

For α the noise numerator U−E−P Ghat has zero predictable part. Divide its root second moment by .75 on success. Including bias gives the bound a computed in the program. For β the root error is at most b+.2|β| with b the scaled half-difference noise plus .024. For γ put l=.1. First combine the deterministic error −(1−l)γ with the centered noise scaled by l/.9 in quadrature on the full space. Restricting the squared error to success cannot increase its integral. Add by triangle inequality l(|γ|/9+.046/.9) for gain variation and bias. This gives the program's g at |γ|=√(5/32), with var bounding the unscaled noise variance (use |K−J|≤K).

The weighted derivative expansion of FRS2 gives γ²≤5/32 and the residual beyond degree two at most 1/9−β²/9−γ²/2, retaining the first derivative coefficient as well. The squared γ bound minus γ²/2 increases with |γ| since (1−l)²>1/2 and all added terms are nonnegative increasing. Maximizing (2/3)(b+.2|β|)²−β²/9 gives (2/3)b²/(1−6·.2²). Adding 2a², the remaining tail, curvature term and fallback allowance proves root mean squared L² error below .440. [Receipt](experiments/drift.txt). This improves the earlier .453 certificate under a broader drift model. It does not prove optimality or isolate the benefit of the third mode from the envelope and estimator changes.

## DMO3 · NO-GO · Setting-dependent offset

Allow the offset to depend on the current setting. Compare zero occupation with m=.75 on the band. For any normalized signal mode in the unit aperture, even with a vacuum rail, its latter occupation p is at most .75/π by Cauchy on the Fourier amplitude. Set gain .8 in both worlds and set the offset on the empty-profile world to .8p on that signal setting, zero elsewhere. It lies below .2. Use zero offset for the other profile and identical controls. The binary reports have identical laws even under adaptive single-mode choices, while half the profile separation is .75/√2>.53. Thus no uniform .44 guarantee survives this change. This argument does not cover simultaneous multi-output records.

## OPEN

What drift can be tolerated when several outputs are read on the same copy, with detector correlations and a fixed number of calibration shots? Mode synthesis, side information and temperature remain unpriced.
