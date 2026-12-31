# CLOSED · Rejecting the switch transient in the measurement rows

## Record check

[988](../phase-988-pole-span-rate/) priced a settling wait by assumption. [718](../phase-718-ringdown-clock/) concerns classical readout. Here the memory is a quantum mode in the propagating line. [Design](DESIGN.md), [sources](bibliography/). The orthogonality constraint on the dark probe was added to stop the mixed score from acquiring a cubic term.

## TNR1 · PROVED · Switching experiment

Keep PSR1's two targets, occupation and imaginary coherence of ordered nonnegative smooth interior pulses a,b, on the unmodified source. Keep its known negative-frequency profile h(x)=exp(−c x^p), fixed efficiency, signed real two-row controls, exact response inversion and independent trials. The three nominal poles are r_j=1+jΔ/2 for j=0,1,2, with 0<Δ≤1. During a unit aperture the actual positive pole R is constant. The incoming CAR field f and one initial fermionic mode m₀ anticommute in the graded sense. On the window take

    m'=−R m+√(2R) f,      y=−f+√(2R) m.

These equations mean the integrated linear solution with kernel exp(−R(t−s)) for s≤t. They preserve the CAR: the scalar amplitude identity |m|²' = |f|²−|y|² gives an isometry from initial mode and input to terminal mode and output, onto by backward solution. The initial mode and input may be correlated. Only the input marginal must equal the prescribed full-line state restricted to the aperture on each fresh trial, conditional on the past. No direct observation of the initial or final mode is allowed. A stationary extension is permitted. No assumption that a continuous unreset stream automatically supplies fresh trials is made.

For exact settings the minimax exponent of PSR1 is unchanged, with no wait for the initial mode to relax. For a uniform pole label error |R−r_j|≤ε≤1/4, even varying between trials, a sufficient replacement for the effective sample scale is

    M = Δ^4 / (N^(−1/2)+ε)².

As M grows the two respective expected absolute errors are at most M^(−1/2+o(1)) and M^(−min(1,1/p)/2+o(1)). For arbitrary errors this is an upper bound, not a matching readback converse. There is a separate exact obstruction at coarse resolution below.

## TNR2 · PROVED · Local cancellation identity

For every smooth real compact test w, integration by parts in (R+∂)y=(R−∂)f gives

    y[(r−∂)w] = f[(r+∂)w] + (r−R)(y[w]−f[w]).

Here brackets denote smearing. The residual has CAR operator norm ≤2ε ||w||₂, independently of the memory state. In particular the initial exponential cancels identically at r=R. This concerns selected field modes only, not reset of the filter. It works also with correlated input and memory. Under exact settings any such input row is physically obtained by scaling its indicated output row to a contraction with independent vacuum completion. Disjointness of the output rows is unnecessary by the two-dot inverse in [005](../phase-005-detector-response/CAPTURE.md).

Taking w=a gives after blank subtraction a quadratic in r with leading coefficient the original source occupation. The divided difference of PSR2 costs O(Δ^(−2)(N^(−1/2)+ε)) by bounded count variance and the norm identity. The unknown residual bias need not vary smoothly across settings.

## TNR3 · PROVED · A common reference for three different transient constraints

The required imaginary coefficient needs more rows than the occupation estimator. We build two *fixed input* probes u,v, accessible at each setting and satisfying L(b)=0 for L(y)=Im A_uy, A the input sea. All symbols below act on real compact test functions. Define

    P(∂)=∏_(j=0)^2 (r_j+∂).

Use the even order n dark difference d_n and mother g(t)=φ(nt) of [STT3](../phase-982-spectral-tail-transition/), so the transform of d_n is sin^n(ω/(4n)) times that of g. Set B=min(n,n^(1/p)), and choose

    U=P(∂)(λ₀−λ₁∂²/B²),
    u=U d_n,    v=U g'/n.

Choose a real unit vector (λ₀,λ₁) in the kernel of the single linear equation Im A_ub=0, possible even if the equation vanishes. This uses known occupation and nominal poles. Each probe factors through r_j+∂ by deleting one factor from P. The preimage norms and the output rows with two more derivatives grow at most polynomially in n, uniformly in Δ, since the finite difference has coefficient absolute sum one and B≥1. No division by pole spacing occurs. The positive-band norm of u is ≤poly(n)(3/(4n))^n, denoted δ_n.

The reference response has absolute value

    ∫₀^∞ h(x)(x/n) sin^n(x/(4n)) |ĝ(−x)|²
             · ∏_j(r_j²+x²) · (λ₀+λ₁ x²/B²)² dx.

This follows by multiplying both STT3 transforms by the same symbol. On [B/2,B] the product over poles is ≥1, |ĝ|≥const/n, and the sine is ≥B/(16n). The integral of the last square on that interval is at least c₀ B uniformly over all unit vectors: the Gram matrix of 1,t² on [1/2,1] is positive definite. Consequently

    |L(v)| ≥ const · exp(−c B^p) B² n^(−3) (B/(16n))^n.

This is the same exponential scale as the unmodified probe. No auxiliary sea is introduced.

## TNR4 · PROVED · Extracting the quadratic coefficient

Use the input rows x_r=(r+∂)a and y_r=(r+∂)b. Form Q_x(y) from STT2 with dark row u, first target x and second row y. Its ideal expectation on the input is

    Q_x(y) = L(y) Im H_xy + E(x,y),

where H is the injected covariance and E is linear in x and quadratic in y. Every residual monomial contains u in an excitation field, so the residual is bounded by δ_n times polynomial row norms. This follows by direct expansion of the subtracted coincidence; the other crossed term contains H_uy and excitation-only terms are controlled by CAR norms. Define the measured combination

    Q_(x_r)(y_r+v) − Q_(x_r)(y_r) − Q_(x_r)(v).

It equals L(v) Im H_(x_r,y_r) + L(y_r) Im H_(x_r,v) plus the polarized residual. The second term is only affine in r because L(b)=0. The polarized residual is bilinear in x_r,y_r and its quadratic coefficient is O(poly(n)δ_n). All statements use the same input state and same u,v across settings. Thus the second divided difference divided by L(v) estimates Im H_ab without amplifying the ideal leakage by Δ^(−2).

All the required rows, sums and real polarizations at pole r_j have the form (r_j+∂)w by TNR3. Use (r_j−∂)w on output. Scale by a common inverse polynomial in n to meet the two-row slew and amplitude bounds as in PSR2. At exact adjustment the terminal normal moments after vacuum completion are the desired input moments times known scales. At nonzero label error the norm bound of TNR2 and telescoping products of at most four bounded CAR fields give conditional probability errors O(poly(n)ε) including after rescaling. All blank coefficients are known; use raw linear moment estimates with balanced signal and blank groups. The centered sampling fluctuations have expected absolute value O(poly(n)/√N) by bounded martingale increments. Hence the final risk is at most

    poly(n) [δ_n + Δ^(−2)(N^(−1/2)+ε)] / |L(v)|.

Choose even n nearest log M/(2 log log M). Substitution using the TNR3 bound proves the stated rate. For ε=0 the stationary model of PSR1 is a subexperiment in the sense of a permitted adversarial choice: initialize m₀ by smearing the past input with √(2r) exp(−r times elapsed time), a normalized mode orthogonal to the current window. This implements exactly the stationary all-pass law. Thus PSR1's minimax converse applies even with arbitrary initial states allowed.

## TNR5 · NO-GO · Coarse readback and time accounting

If ε≥Δ/4 the three nominal settings can be realized by only two distinct stationary poles, e.g. map the first two to 1+Δ/4 and keep the third. Even disclosing these actual poles cannot guarantee a positive polynomial occupation exponent for the unmodified nonnegative pulse. The two-setting proof DPF5 is uniform over [1,2]: the numerator evaluated at i r stays away from zero, Legendre evaluation costs are uniform there and both all-pass inverses on the band have unit norm. Therefore the two-source ambiguity scale exp(−O(log N/log log N)) survives. This does not prove that smaller errors are harmless.

Under the timing assumptions of PSR6, if exact commanded poles are held from the start of each aperture and the sole transient is the mode above, three monotone blocks now suffice in N T + Δ/V time. This removes two waiting intervals for that mode only. Detector resets, preparation, actuator overshoot, clock offsets and ensuring fresh input marginals are separate requirements. The result does not certify a hardware cycle time.

## Next dependency

Close the readback gap between the sufficient noise scale and the two-pole collapse. Distinguish static calibration errors from unstable per-shot poles and quantify how trusted pilots change each regime. Priority and independent review pending.
