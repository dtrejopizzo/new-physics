# CLOSED · Pole travel acts through the fourth power

## Record check

[987](../phase-987-detuning-pilot-frontier/) treats fixed separated poles. [983](../phase-983-rare-coincidence-exponent/) controls rare outcomes and [982](../phase-982-spectral-tail-transition/) gives the real-pair estimator. Here a source alternative must work even for a continuum of adaptive settings in a shrinking interval. [Design](DESIGN.md), [search limits](bibliography/). The derivative wedge, bias cancellation and continuous-menu extension were developed after design.

## PSR1 · PROVED · Travel law

Keep DPF1's source, known stationary occupation exp(−c x^p), p,c>0, independent fresh trials, known positive efficiency, aligned clock and two real count rows on the unit aperture I. No blank drift. Use the exact lossless transfer T_r=(r−s)/(r+s), s=iω. Choose the pole separately on each trial, known exactly, in [1,1+Δ] with Δ=N^(−b+o(1)), b>0. No coherent recombination of settings. For real nonnegative nonzero smooth bumps a,b₀ with ordered disjoint interior supports estimate either source occupation in a or Im〈a,C b₀〉 for the source excess covariance C. These are unmodified targets, not specially cancelled rows.

For minimax expected absolute loss the logarithmic exponent is

    −log R_N / log N → α max(1−4b,0),

with α=1/2 for occupation and α=min(1,1/p)/2 for imaginary coherence. Three equispaced settings attain this against arbitrary adaptive pole selection. For a fixed three-point menu the same result includes b=0 (span bounded above by one). The continuum assertion requires b>0. Zero exponent need not mean inconsistency.

## PSR2 · PROVED · Upper bound, including the systematic term

Use N trials in three blocks at 1, 1+Δ/2, 1+Δ, divided into fixed proportions including blanks. By DPF4 the leading quadratic coefficient of the detected covariance tested at (r−∂)a and (r−∂)b₀ is the target before propagation. The second divided difference has weights (2,−4,2)/Δ². For occupation estimate the three real quadratic forms directly with scaled real rows. Absolute noise is O(N^(−1/2)Δ^(−2)). Assume b<1/4 below; otherwise bounded loss suffices.

For the imaginary target use M=NΔ^4 and the STT3 probe order n even within two of log M/(2 log log M). Expand the two differentiated rows first into the fixed bases a,a' and b₀,b₀'. For each of the four pairs use exactly the same STT2 probe, denominator branch and processing at every pole. This is possible because all-pass propagation leaves the known blank unchanged. Use raw unbiased averages and known background coefficients without intermediate nonlinear clipping. The linear reconstruction for each fixed pair has stochastic absolute error O(poly(n)/(√N |L(v)|)), with L(v) the STT3 reference. The signed systematic error as a function of r has derivatives of orders 0,1,2 bounded by

    const · (3/(4n))^n / |L(v)|.

Indeed the STT2 residual terms each contain a probe in an excitation contraction. Pull the rows through the filter on [1,3]. The multiplier and its first two r derivatives are uniformly bounded, so each differentiated probe still has the small band norm. The CAR norm controls the differentiated four-point terms by the product rule, regardless of the excitation number. The denominator choice depends only on fixed rows and the blank, and its extra ratio has magnitude at most one. Multiplying by the quadratic expansion coefficients preserves these derivative bounds. The second divided difference of the systematic term costs at most half its second derivative supremum by the interpolation remainder. Only sampling noise pays Δ^(−2). Thus STT3 with M replacing N gives M^(−α+o(1)). This step would fail for independently drifting settings.

## PSR3 · PROVED · Simultaneous synthesis at a transfer zero

Here and below m=ceil(5 log N/log log N). We describe a common band input construction. For b>0 expand T_r(s) in r−1 to a fixed order J with (J+1)b>12. Its coefficients have common denominator Q(s)=(1+s)^(J+1) and numerator degree ≤J+1. On the whole imaginary axis the geometric remainder is O(Δ^(J+1)) since |1+s|≥1. The same bound holds at s=1 and for its first s derivative there, by the convergent geometric series. For just three settings including b=0 use the exact common denominator ∏(r_j+s), of fixed degree and uniformly bounded coefficients. Include the identity in either rational family. All constants below may depend on the chosen fixed degree.

Use the rational moment construction of DPF6, now evaluating at s=1 (ω=−i) and taking one derivative in s there. More precisely choose two band amplitudes whose integrals against P(iω)/Q(iω) are √(2π) times its value and s derivative at 1 respectively, through numerator degree m+deg Q. Such amplitudes cost exp(O(m)) in norm: multiply the two polynomial Riesz representatives by Q(iω), expanding the derivative of the quotient at 1; Legendre evaluation and first derivative at a fixed complex point cost at most exponential in degree. Therefore after each filter the two time waves on I approximate

    t_r e^t,      (t_r t + u_r)e^t,    t_r=T_r(1),    u_r=∂_s T_r(1),

where T_r(1) means symbol evaluation at s=1. Taylor expansion of exp(iωt) through degree m gives uniform error exp(O(m))/m! plus O(exp(O(m))Δ^(J+1)) for the continuous menu, hence ≤N^(−4) eventually. The ideal exponential derivative Taylor tail has the same bound. At the identity t_r=1,u_r=0. At physical settings |t_r|≤Δ.

For occupation take the first outer product. For imaginary coherence take i times the antisymmetric difference of their outer products. The constant derivative terms cancel exactly. Thus the local signed kernel is t_r² K up to trace norm O(N^(−4)), with K=e^(t+v) or K=i(v−t)e^(t+v) in time variables t,v. Before transfer the pairing with the desired target is a nonzero constant up to this error by positivity and ordered supports. The band trace cost is exp(O(m))=N^o(1). This construction is a signed perturbation, not a normalized incident pulse.

## PSR4 · PROVED · A rare-outcome bound for occupation and a baseline converse

Write A for the fixed blank covariance. For any real unit-ball row x let a₀=A_xx. The scalar plane-wave amplitude at the complex point giving e^t is bounded by N^o(1)(√a₀+N^(−4)), by Taylor expansion through m in frequency, Legendre evaluation on [0,1] and the strictly positive blank floor there. Explicitly, the L² norm of the transform on that interval is bounded by const √a₀ using reality, the polynomial error is exp(O(m))/m! there and at the complex point, and the evaluation cost is exp(O(m)). For the derivative wave t e^t the same holds.

For two rows let G be their blank Gram and d=det G. For the occupation alternative with output wave approximately t_r e^t, the double-count change before normalization is the integral against the occupied spectral weight of the squared determinant of its overlap column and a sea plane-wave column. This is the cross term L_A of OSR1 for a rank-one perturbation. Evaluate the wedge in the first frequency at the complex point as above, now with values in L² of the second occupied frequency. Its norm on [0,1] in the first variable is ≤const √d by the Gram determinant identity (use the negative-frequency convention for both coordinates). The Taylor error is uniform in this Hilbert norm by Plancherel for the second row factors. Hence the double change is bounded by N^o(1) Δ² d + O(N^(−3)). The single changes are bounded by N^o(1) Δ² a₀ + O(N^(−3)) and likewise for the other row. All bounds allow vacuum completions.

The blank probabilities of the single-only events dominate half their respective singles by real symmetry. The no-click probability is bounded below by a positive constant: the aperture compression of this integrable occupation is compact with norm <1 (finite trace and strict pointwise occupation below one almost everywhere); contraction to two rows cannot increase its norm. The double probability is d. Thus in every cell of blank probability q the change is ≤N^o(1) Δ² √q + O(N^(−3)). For the antisymmetric alternative the same bound holds. In the double term the polarized exterior square involves the mixed product of the two wedge amplitudes just bounded, one evaluated with a derivative. Alternatively the determinant entry of K is bounded by N^o(1)(√d+N^(−4)) by the two-variable corner evaluation of RCEG2 at the complex point. The diagonal vanishes for real rows.

Split the signed one-body perturbation in vacuum and single-particle sectors with vacuum trace correction as in EGD4. Scale by

    ρ=N^(−max(1/2−2b,0)−ε)

for any fixed ε>0 before splitting and padding. Both alternatives have at least half vacuum mass for large N. Each squared root probability difference is O(N^o(1)ρ²Δ^4 + N^(−3)): if the additive remainder dominates, use absolute variation, otherwise divide the squared leading bound by the blank lower bound. Adaptive tensorization as in RCEG5 gives vanishing transcript variation and the source gap is of order ρ. Let ε decrease to zero. This proves the matching occupation exponent, and also the imaginary converse when p≤1 or b≥1/4.

## PSR5 · PROVED · Joint spectral and travel obstruction

For p>1, b<1/4 set γ=1/p and t₀=1/2−2b. Use the imaginary signed covariance C_n from PSR3 and also the rational sea synthesis in DPF6 with cutoff W=(6 log N/c)^γ and total degree l=ceil(t₀ log N/log log N). Put B=(2+W)^l=N^(γ t₀+o(1)). Concretely the order-j representative of the negative plane wave at frequency −ξ is multiplied by Q(iω)/Q(−iξ) after increasing the polynomial matching degree to j+deg Q. Thus its output matches the truncated transfer symbol at −iξ to order j. Increment norms cost at most [C(2+W)]^(j+deg Q+1), and their time compressions gain the divisor j! for the rational symbols. Summing products with total degree ≤l gives a common signed S of trace norm ≤B N^o(1) and

    ||A−R T_r S T_r* R*||₁ ≤ B N^o(1)/l! + O(N^(−3)),

where R restricts to I. Indeed W=o(l), so the omitted exponential series costs at most twice its first term eventually. The occupied tail costs O(N^(−3)). For the continuous menu replacing the truncated symbol by the true one on the band costs O(Δ^(J+1)||S||₁), and the modulus-squared discrepancy at the negative frequencies is O(Δ^(J+1)) times the integrated occupation. Both are negligible. For the exact three-symbol family no replacement is needed.

Use signed pair block −L_S(C_n), the corresponding one-body reduction correction and vacuum trace correction of FSR4. Its total trace cost is ≤B N^o(1). Scale by ρ=N^(−ε)/B, split and pad with vacuum. After transfer the coincidence difference is the polarized exterior product of the sea residual above with the PSR3 kernel times ρ. The real single differences are O(N^(−4)) because the leading kernel is imaginary antisymmetric. For the mixed term use the RCEG2 wedge at the complex point and its first derivative as in PSR4. Thus all cell differences are at most

    N^(−ε+o(1)) Δ² √d / l! + O(N^(−3)).

All blank probabilities dominate d and each alternative contains at least half vacuum. As in PSR4 the squared Hellinger cost per trial is ≤N^(−2ε+o(1))Δ^4/(l!)² + O(N^(−3)). Since l!=N^(t₀+o(1)), adaptive transcript variation tends to zero. The source gap is of order ρ. This proves the remaining converse by letting ε decrease to zero.

## PSR6 · CONDITIONAL · Paid switching

Suppose an independent reset architecture supplies a fresh stationary trial every T seconds while held fixed, starts at pole 1, and tuning at rate at most V in dimensionless pole units per second is possible in either direction. No samples are taken in transit. Suppose each change also needs a known settling time τ_s, with exact stationary operation thereafter. Three monotone blocks cost N T + Δ/V + 2τ_s at maximum speed. Any schedule reaching span Δ from the lower endpoint pays at least Δ/V in travel and at least two changes to visit three distinct settings. This is an exact overhead for that resource model. Under time budget H the design can take floor((H−Δ/V−2τ_s)/T) shots if positive, up to bounded rounding for group balance. No physical settling guarantee was derived. Uncertain pole readback, transient memory, absolute waveform resolution and finite-budget constants remain open. Priority and independent proof audits pending.
