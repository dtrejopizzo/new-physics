# Finite-memory routing above a sharp sea
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PB](../phase-2337-positive-band/LAW.md), [SS](../phase-2336-single-stream/LAW.md). Project, context and routes searched for sea leakage, causal filter and spectral routing. [1037](../phase-1037-filtered-causal-transport/FINAL-MEMO.md) treats source inversion. Here we replace PB's spectral swap. Kernel, factor proof and constants are post-design.

## CB2338A · CONDITIONAL · Ports
Use PB2337A with independent shots, dimensionless angular frequency ξ and time x, W≥12. Each of twelve incoming rails carries its filled negative half-line and the joint six-particle positive excitation specified there. Provide one independent empty auxiliary continuum per rail. Demand a stationary number-preserving two-port unitary matrix of multipliers with impulse support [0,2D]. Measure only its first output on [D,D+1] with SS's shifted settings and losses. This is a scattering model with a vacuum resource, not a circuit synthesis. No assumption of local normality on the unfiltered input is needed.

## CB2338B · PROVED · Selectivity
Take m the least integer with 2^m≥W^4, D=8m/W. Let K be the probability density of (W/4)y when y has density proportional to sinc(y)^(2m), sinc(y)=sin(y)/y. On |y|≤1/m the power is at least 1−1/(3m) by Bernoulli, so normalization is ≥1/m. Outside |y|≥2 integrate |y|^(−2m) to bound tail probability by 4·4^(−m)=ε≤4W^(−8). Define H as the convolution of K with the indicator of [W/2,7W/2]. Then 0<H<1 everywhere, H≥1−ε on [W,3W], and by integration over the indicator
    ∫_{ξ<0} H² ≤ ∫_{ξ<0} H ≤ 3Wε.
Since sinc is the characteristic function of a uniform variable on [−1,1], K has inverse transform supported in [−D,D] by convolution; the indicator convolution retains this support. Use the multiplier convention where delay D is exp(iDξ). Set h=exp(iDξ)H. Exact rejection on a half-line would force any compactly supported impulse transform to vanish identically by analytic continuation.

## CB2338C · PROVED · Finite vacuum completion
Write L=log(1−H²). The continuous H tends to zero, so for each fixed W its supremum is strictly below one. Both H and its derivative are square integrable (integrable bounded H and a difference of translated K for the derivative). Hence L and its derivative are square integrable. Its inverse transform l is integrable by weighted Cauchy–Schwarz with weight 1+x² and Plancherel. Split l into positive and negative time parts, conjugate reflections by reality. Let g be the exponential of the transform of the positive part. Its impulse and that of 1/g are a unit atom plus causal integrable kernels by the absolutely convergent convolution exponential series. Thus |g|²=1−H². Moreover g=(1−H²)/conj(g) has impulse supported below or at 2D since the numerator has support [−2D,2D] and the inverse conjugate is anticausal. The rows
    (h,g), exp(2iDξ)(−conj(g),conj(h))
are orthonormal and all entries have support [0,2D]. This proves CAR preservation and finite memory including noise, without requiring uniform inverse conditioning.

## CB2338D · PROVED · Adding a sea to arbitrary excitations
First fill finitely many orthonormal negative modes. After scattering each additional mode b is orthogonal to all occupied inputs after transport, including the positive signal subspace. Its annihilator a kills the preceding vector ψ, also with a purification tag. For an even local effect E the change in expectation on adding this particle is
    ⟨ψ,a E a†ψ⟩−⟨ψ,Eψ⟩ = ⟨ψ,{[a,E],a†}ψ⟩.
Indeed aa†ψ=ψ and the left bra kills a†. By graded locality both occurrences of a or its adjoint on the right can be restricted to the observed projection Q (first outputs in the delayed window): the first commutator is local odd. The absolute change is ≤4||Qb||² by CAR. Summing over a negative basis gives a total variation bound for any even local record
    4·12/(2π) ∫_{ξ<0} H² dξ ≤24 W ε,
by the squared Fourier kernel integrated over the unit window. The summable tail makes the local density matrices trace-norm Cauchy: they commute with parity, so their optimal distinguishing projection is even. The limit represents the filled sea locally since finite CAR polynomial expectations converge by strong convergence of the occupied projections (expand on the negative and positive input factors and use the Slater determinant on the negative factor). This supplies local Fock normality and avoids a global infinite particle vacuum overlap.

## CB2338E · PROVED · Transfer
With sea removed, the overlap of the scattered purification with the perfectly delayed band excitation in the first output is ≥(1−ε)^6. Indeed the one-body overlaps are averages of H on the band, and different rail branches remain orthogonal. Hence the root probability distance of PB2337B is ≤√(12ε). Adding the sea costs ≤√(48Wε) in that distance by D and the pointwise square-root inequality. Relative to the ideal unprojected record the total is at most
    15/W + √(12ε) + √(48Wε) ≤ 16/W
by W≥12. Postprocessing cannot increase this distance by Cauchy–Schwarz. PB2337D therefore applies with 16/W. Its sampling and spectral lower bounds persist because the fixed sea and auxiliary input and subsequent scattering define a parameter-independent channel: pull any measurement back to a POVM on the positive modes by taking the fixed ancillary expectation. Thus the polynomial width exponent remains 1/3. This does not establish necessary memory length.

## CB2338F · PROVED · Finite simultaneous guarantee
At W≥5000, the score mean in PB2337C loses at most 64/W relative to the unprojected target, leaving a gap above .04 at threshold 1/8. SS's local null is unchanged and the paired Gaussian null applies to trusted normal outputs (linear scattering and restriction preserve Wick by substitution). Thus the same 40000 shots retain the PB false rejection and miss bounds. At W=5000 the group delay of h is 400/5000 aperture units and total memory 800/5000. The stationary device must already be running; the source is not time compact. No guarantee is made for thermal occupation of the auxiliary port, saturation or finite electronic control slew.

## CB2338G · NUMERICAL · Checks
[Exact arithmetic](checks/control.py) checks the margin, support scales and transfer inequality. The arithmetic corrected a preliminary m=49 estimate to 50 at W=5000 because 2^49<5000^4. Bounds are sufficient, not optimized. Independent proof and priority are open.
