# CLOSED · Sharp phase contrast for a prescribed capture envelope

## Record check

[721-1](../phase-721-local-signal-comparison/FINAL-MEMO.md) grants arbitrary selection in the signal plane. Here both strategies use the same real magnitude with controlled dot detuning. Searches of the record for phase control, phase determinants, Lewis weights and isotropic position did not identify this optimization. [Search limits](bibliography/README.md). The determinant-one normalization, speed threshold and late-pulse example were selected during analysis. No priority claim.

## PCO1 · PROVED · Full phase optimum and exact speed threshold

Keep the LCD1 source of [720](../phase-720-low-carrier-disk/FINAL-MEMO.md), x=t−0.6 and v=(f,g)ᵀ the real envelopes after removing exp(5ix). Fix any nonzero admissible real coupling c and terminal magnitude w=c exp(−∫_t^1 c²/2). Assume its positive set has connected interior I and is zero off its closure. This includes rested pulses in LCD2. Grant a real time-dependent detuning with |φ'|≤Ω, φ absolutely continuous. Indeed adding −iφ' b to the dot equation multiplies the terminal integrand by exp(iφ(t)−iφ(1)). In the convention where the occupied mode is conjugate to the integrand, reverse the sign of the drive. Either sign is available. Thus its mode is w exp(iφ) up to constant phase. Capture weight ∫w² and amplitude cost do not change. This prices peak detuning, with no separate detuning slew or switching cost.

Set θ=5x−φ, u=(cos θ,sin θ)ᵀ and B=∫ w u vᵀ. Its columns are the real and imaginary parts of the two complex overlaps. The coefficient of Im z in the ideal click law is det B by LCD2. The sea term now depends on φ but is independent of z. For equal real coordinate, single-shot total variation equals |det B| times the imaginary separation, multiplied by the fixed readout slope when present. This objective concerns a continuous family of pairs and is not a Fisher or risk optimum.

Define H as the minimizer over positive definite real symmetric two-by-two matrices of determinant one of

    J(H) = ∫ w sqrt(vᵀ H v).

Then the exact unconstrained maximum of |det B| is J(H)²/4. All optimizers on the positive support have

    u = O H^(1/2) v / sqrt(vᵀ H v)

for one constant orthogonal O. The necessary and sufficient detuning budget to reach this value is

    Ω* = min over σ=±1 of sup on I |5 − σ (f g'−g f')/(vᵀ H v)|.

**Proof of existence and uniqueness.** The continuous f is strictly positive on the closed aperture since |3x|≤1.8<π, with the removable value at zero. The analytic ratio g/f is nonconstant by its nonzero derivative at x=0. Hence ∫w|eᵀv| has positive minimum over unit e. Applying this to a top eigenvector proves coercivity as the largest eigenvalue of H tends to infinity. The determinant constraint gives compact sublevel sets. Between two distinct admissible matrices H₀,H₁ use the path H₀^(1/2) exp(tD) H₀^(1/2) where D is the symmetric logarithm of H₀^(−1/2) H₁ H₀^(−1/2). Its eigenvalues are ±d with d>0. Each integrand without w is sqrt(a exp(td)+b exp(−td)) with a,b≥0 and a+b>0. Its second derivative is at least d²/4 times itself by differentiation. Strict convexity on this path proves uniqueness.

**Proof of sharpness.** Put M=H^(1/2), y=Mv. The nuclear norm (sum of singular values) of BM=∫w u yᵀ is at most ∫w||y||=J by the triangle inequality. The product of the two singular values is at most J²/4 and equals |det B| since det M=1. Varying H along M exp(tD) M for every symmetric trace-free D gives at the minimum

    ∫ w y yᵀ / ||y|| = (J/2) identity.

Indeed the derivative pairs D with half the left side, and the trace fixes the scalar. Differentiation under the integral follows from compactness and the positive denominator. Thus choosing u=O y/||y|| gives BM=(J/2)O and equality. Conversely equality requires nuclear norm J. Choose an orthogonal polar factor O so tr(Oᵀ BM)=J by singular value decomposition. Pointwise uᵀ O y≤||y||, so equality forces the asserted formula almost everywhere with w positive.

**Proof of the price.** On the interval the normalized vector admits a smooth angle since f>0 and M is invertible. Its angular derivative is det(y,y')/||y||², and orthogonal transformation multiplies this by σ=det O. Subtract from 5 to get φ'. Constant extension of φ outside support suffices. Conversely continuous optimizers agree everywhere on I with the equality form. For any smaller cap the optimum is strictly smaller since bounded-speed phases with initial value fixed modulo 2π form a compact set in uniform norm and the objective is continuous. This finite threshold is an implicit formula specific to each envelope.

## PCO2 · PROVED · Matched hardware and the cost of carrier tracking

The constant detuning φ'=5 maximizes |∫w f exp(iθ)| by triangle inequality. Since wf>0 inside I, equality requires constant phase there modulo 2π and hence det B=0. Exact tracking loses the entire imaginary diameter despite optimal capture of F. Moreover, for any Ω>0 the best contrast strictly exceeds that of the real resonant dot φ'=0 for this same w.

To prove the latter let a(t)=w f, r=g/f, U=∫a exp(iθ), V=∫a r exp(iθ). The contrast with sign is Im(conjugate(U) V). At θ=5x its first variation for an angular perturbation h is

    ∫ a h Re[exp(−iθ)(r U−V)].

If this vanished for every smooth compact perturbation in I, then g Re(exp(−5ix)U)=f Re(exp(−5ix)V) there and by real analyticity on the entire real line. At x=0 this gives Re V=0. At x=π/4 the envelope g vanishes while f and sin(5π/4) do not, giving Im V=0. The identity then gives U=0. Thus for nonzero starting contrast a perturbation of either sign increases its magnitude in the appropriate direction with arbitrarily small positive speed budget. For zero starting contrast interpolate linearly in the unwrapped phase from zero drive to an optimizer of PCO1. The determinant is real analytic in the interpolation parameter by boundedness of the phases. It is nonzero at the far endpoint and hence nonzero arbitrarily close to zero. Both controls respect the same upper cap, though the resonant one consumes no detuning.

## PCO3 · PROVED · Two settings on the same late pulse recover the disk

For a concrete check choose the rested triangular command supported on [5/8,1], peak 3/4 at 13/16 and slopes ±4, with the same pole as LCD2. Then I=(5/8,1) up to the endpoint. Both envelopes are positive there and

    r = sqrt(3/2) · 2 sin(4x)/(1+2 cos(2x))

is strictly increasing. Indeed the derivative has sign 2b²−1+2b³ with b=cos(2x)≥1−0.8²/2=0.68, giving a positive lower bound. Use constant detunings 5 and 4 with common cap 5. The first row has strictly positive real-coordinate coefficient and zero imaginary coefficient. The second has strictly positive imaginary coefficient by the identity

    det B = ∫_{s<t} a(s)a(t)(r(t)−r(s)) sin(θ(t)−θ(s)) ds dt,

since θ(t)−θ(s)=t−s. The two ideal probabilities therefore identify the entire disk once offsets are calibrated. The same identity proves the sharp optimizer within the smaller class |5−φ'|≤1 on this pulse: either constant endpoint maximizes absolute contrast since |sin(θ(t)−θ(s))|≤sin(t−s). Equality requires a common sign and saturation for almost all pairs, hence constant residual speed ±1 by continuity. With the extra physical cap 5 only detuning 4 remains among those endpoints. This restricted class is not the full peak-cap class of PCO1.

## Next dependency

The exact contrast optimum does not establish a finite-budget improvement in calibrated disk risk. Price sea counts and response uncertainty for multiple phase profiles under one cap. Test signal-plane approximations with the same allowed control before claiming a many-body or hardware advantage.
