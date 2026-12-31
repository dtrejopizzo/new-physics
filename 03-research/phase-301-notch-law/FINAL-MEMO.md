# CLOSED · A common leading coefficient for stationary spectral deficits

## Record check

[300-1](../phase-300-blind-aperture/FINAL-MEMO.md) reopens with a hard notch. [Search](bibliography/). The time-band concentration problem is classical. Priority of the cost asymptotic is OPEN. Use [SPC1](../phase-299-spectral-monitor/FINAL-MEMO.md) for the all-particle lift, and [BAP2](../phase-300-blind-aperture/FINAL-MEMO.md) for the endpoint energy argument.

## NCL1 · PROVED · Boundary derivative and cancellation

Use dimensionless time Bt, frequency ω/B and aperture L=BT. Let the full-readout one-particle counted effect be .9(I−K_L), where K_L compresses a fixed real multiplier m in [0,1] to [0,L]. Assume an integrable multiplier with C² convolution kernel k near all relevant lags (compact spectral support suffices). At L* assume a simple top eigenvalue λ*=1/9. Let κ be the least nonnegative constant in SPC1 with first absolute spectral cost |ω|/B. Then for h=L−L* decreasing to zero from above,

    κ(L) = (π/32) h / log(1/h) (1+o(1)).

The zero-cost region includes all smaller apertures by nesting. The coefficient is for these efficiency, alarm, time and spectral-cost conventions.

**Derivative.** Normalize the leading eigenfunction f_L on [0,L]. Locally choose it continuously by phase. Indeed on [0,1] the kernel L k(L(x−y)) varies continuously in uniform norm. The variational top value therefore varies continuously, and the isolated gap forces the rescaled eigenvectors to converge up to phase by orthogonal decomposition. The gap persists since two orthogonal near-maximizers cannot both approach the same line. Extend each f beyond its interval by the eigenintegral divided by λ. These extensions converge uniformly with two derivatives on nearby compact intervals by the kernel assumption.

Pair the two eigenintegrals for nested intervals on the smaller interval and use Hermitian symmetry. For b>L this gives

    (λ_b−λ_L) ∫₀ᴸ conjugate(f_L) f_b
       = λ_L ∫_L^b conjugate(f_L extended) f_b.

Dividing by b−L and using continuity from either side yields λ'=λ|f_L(L)|². Extending the left edge instead gives the same derivative by translation invariance, hence equal endpoint magnitudes. They cannot both vanish. Otherwise integration by parts gives K_L f'_L=λ f'_L, forcing f'_L to be a scalar multiple of f_L by simplicity. Zero initial data then contradict normalization. Thus λ'>0.

**Cost.** In unit-interval coordinates φ_L(x)=√L f_L(Lx), the boundary coefficient C_L of BAP2 is 2Lλ'/(πλ). Write d=λ−1/9. The BAP2 proof applies to complex functions as well: the endpoint cross term is an oscillatory exponential whose integral against 1/ξ is bounded, and the uniform C² and gap bounds proved above give the same remainder estimates. Explicitly any positive-numerator unit vector lies within O(√d) of the top line. Its first absolute moment on the unit interval is at least C_L log(1/d)−O(√log(1/d)) by truncation at 1/d. Tapering the leading vector at width d/log²(1/d) loses o(d) in numerator and gives the matching upper moment to relative o(1). The physical moment divides by L. Therefore κ is asymptotic to 9L*d/(16 C_* log(1/d)), where L* denotes the critical aperture. Substitution of d=λ'_* h+o(h) cancels the slope and gives 9πλ*/32=π/32. The comparison extends to all particle sectors by SPC1.

## NCL2 · PROVED · Hard notch threshold

Set m=1 on [−1,1] and zero outside. The kernel sin(x−y)/(π(x−y)) follows by Fourier inversion. For 0<L<π it is strictly positive. The compact positive operator has a simple top eigenvalue: taking absolute values improves the Rayleigh quotient unless the phase is constant almost everywhere on the nonzero set, and the eigenintegral then gives a strictly positive representative, excluding orthogonal top eigenvectors. The unique crossing satisfies

    .3502557016 < L* < .3502557017.

The [rational program](checks/notch.py) maps to [−1,1] with measure dx/2 and works with πK. Its kernel is L sinc(L(x−y)/2), with sinc(z)=sin(z)/z. On the search interval [.34,.36] Taylor sums through indices 6 and 7 bound it above and below by alternating remainders. Integrating powers against even monomials gives the binomial recurrence in apply. Four upper iterations give a polynomial v certified positive by constant dominance. The code bounds each residual πKv−πv/9 using constant dominance again. Integrating the strict sign against the positive top eigenfunction certifies the eigenvalue side. The π bounds use π/4=4 atan(1/5)−atan(1/239) by tangent addition in the principal quadrant and alternating series. [Bisection receipt](experiments/notch.txt). Monotonicity and NCL1 exclude other crossings. This is a spectral benchmark, not an exact causal implementation.

## NCL3 · PROVED · Causal approximation with priced latency

In dimensionless units multiply the notch kernel by (1−|x|/D)_+ and subtract from the delta impulse. Delay the whole impulse by D. Its support is [0,2D]. Before delay the subtracted multiplier m_D is m convolved with the probability density D sinc²(Dξ/2)/(2π), by the triangular autocorrelation identity and Plancherel. Thus the counted amplitude √.9(1−m_D) times the delay phase is contractive. Read through L+2D. This specifies a causal counted row, not a full device construction.

The L¹ difference between m_D and m is bounded by the density average of min(2|ξ|,4), the translated interval difference. Splitting at 1/D and 2 and bounding the outer density by 2/(πDξ²) gives O((1+log D)/D) for D≥1. The squared pass multiplier differs from 1−m by at most twice that pointwise absolute error. Since a normalized aperture Fourier intensity is bounded by L/(2π), the compressed effect error in norm is O(L(1+log D)/D). For D=h⁻² this is o(h) near threshold. The cost proof survives: every numerator changes uniformly by o(h), so the same top-line proximity and taper lower construction apply. The latency grows without bound in this joint limit. No fixed-latency equivalence is asserted.

## NCL4 · NO-GO · A moving readout boundary changes the coefficient

At zero guard in BAP1 reflect time about the aperture end. The kernel becomes [exp(−|x−y|)+exp(−x−y)]/2 on [0,L]. It is independent of L but not translation invariant. The right-extension derivative identity still uses only continuity. The normalized top vector is proportional to cos(kx) with k tan(kL)=1. At crossing k²=8, the moving endpoint squared magnitude is 8/9 of the fixed one. Thus the moving share of the sum is 8/17. Substitution in BAP2 gives (9πλ*/16)(8/17)=π/34 instead of π/32. For infinite guard the reflected kernel has no image term and equal endpoints restore π/32 by BAP1–2. The change concerns the boundary of the receiver, not a modification of canonical commutation relations.

## OPEN

Test multiple top eigenmodes and disconnected apertures. A vanishing boundary combination could change the scaling. Audit priority before any novelty claim.
