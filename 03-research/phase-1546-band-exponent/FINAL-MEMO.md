# CLOSED · Support width controls the exponential price
## Record check
[Screen](bibliography/). DERIVED. Reopen [1545](../phase-1545-transverse-gap/FINAL-MEMO.md) with fixed caps and b=BT tending to infinity. The barrier integral, projection construction and estimates are post-design. Classical prolate machinery is reconstructed below. No priority inference.

## BE1546A · PROVED · Statement
Work on unit time with fixed positive finite caps H=ΩT, D=ST², idle ends and target displacement 2a, 0<a≤π/2. Write q_v(b), q_s(b) for the minimum dimensionless Fourier tail Q_b of [1539](../phase-1539-spectral-price/FINAL-MEMO.md) over all feasible vector controls and over constant-axis controls respectively. The required displacement is at least 2a. Define

    A(r)=∫₀ʳ min(H,Dt,D(r−t)) dt,
    r* = 2√(a/D) if a≤H²/D, otherwise a/H+H/D,
    I(r)=∫ᵣ¹ √[(x²−r²)/(1−x²)] dx.

If r*>1 even the full slot is infeasible by [1538 A](../phase-1538-switch-cap/FINAL-MEMO.md). Otherwise

    lim (−log q_v(b))/b = lim (−log q_s(b))/b = I(r*).

Here r* is the minimum duration for the required area. In particular the logarithm of the ratio divided by b tends to zero. This permits subexponential advantages. For the cost-eight design choose a=arccos(−1/4)/2. The same exponent applies to its best worst-setting price by the necessary limiting displacement in 1538 C and the scalar rim construction. Logs are natural. This limit increases bandwidth at fixed slot, not duration at fixed physical slew.

## BE1546B · PROVED · Spectral coordinates
Put x=2t−1 and c=b/2. Use Lebesgue measure on [−1,1]. For u(t)=g(x), Q_b is half the quadratic form of I−K_c on g, where K_c has kernel sin(c(x−y))/(π(x−y)). This follows by the Fourier change of variables. Consider

    L_c=L₀+c²x²,     L₀=−∂ₓ[(1−x²)∂ₓ].

Define L₀ by the normalized Legendre basis with eigenvalues n(n+1), domain of coefficients with square-summable eigenvalue multiples. The basis follows by orthogonalizing monomials: the expression is symmetric on polynomials, triangular with that diagonal, and polynomials are dense. Bounded perturbation gives self-adjoint L_c on the same domain with compact resolvent (use the resolvent identity at a large imaginary argument). Its orthonormal eigenvectors have eigenvalues χ_n≥n(n+1) by min-max, starting at zero index. The form norm controls ∫(1−x²)|g'|² by polynomial approximation. Interior regularity follows by integrating the distributional equation locally. For an eigenvector y, p y' with p=1−x² has an endpoint limit since its derivative (c²x²−χ)y is integrable. That limit must vanish by finite weighted derivative energy. The resulting integral gives y'=O((1−|x|)^(−1/2)) near the ends, hence bounded y and then bounded y'. A zero boundary value forces the solution to vanish by the integral iteration below. Thus eigenvalues are simple, eigenfunctions can be chosen real and have definite parity. Integration by parts also puts smooth functions on the closed interval in the operator domain by testing against the polynomial basis.

The finite transform F y(x)=√(c/(2π))∫ exp(icxt)y(t)dt commutes on these eigenvectors since applying L_c in either variable to the kernel agrees and boundary terms vanish. Hence F y=μ y on the interval and μ≠0 by analytic continuation and Plancherel. Also F*F=K_c there. Extend y to the real line by F y/μ, an entire solution of the same differential equation. For an internally normalized eigenfunction let λ=|μ|². Then

    (1−λ)/λ = ∫_{|x|>1}|y(x)|² dx.

All eigenvectors used below are normalized inside. The leakage eigenvalues 1−λ need no ordering assumption.

## BE1546C · PROVED · Uniform exponential barrier estimates
For fixed 0<r<1 put ρ=χ/c². Uniformly as c→∞,

    ρ≤r²  implies  1−λ ≤ exp(−2c I(r)+o(c)),
    ρ≥r²  implies  1−λ ≥ exp(−2c I(r)−o(c)).

The boundary estimates used for synthesis also give |y(±1)|≤exp(−c I(r)+o(c)) in the first case.

First take ρ≤r² and y(1)>0. On [r,1] the equation (p y')'=c²(x²−ρ)y and zero flux imply positivity and monotone growth toward the interior by integration back from one. On any interior subinterval [r+ε,1−ε] change to z=atanh x, so y_zz=c²p(x)(x²−ρ)y. Moving inward across each cell of a fixed partition in z, y grows by at least cosh(c Δz min√(p(x)(x²−r²))) by iteration of the positive integral equation with nonnegative entering derivative. The inner value is at most ε^(−1/2) by monotonicity and normalization. Taking logs, sending c to infinity first, refining the lower sums and then sending ε to zero proves the boundary upper bound. Parity handles the other end.

For the exterior x>1 let P=x²−1 and W=c²(x²−ρ). The equation is (P y')'=−W y. The derivative of y²+(P y')²/(PW) is nonpositive since (PW)'>0. Its limit at one is y(1)². This controls y up to two and y'(2) by O_r(c)|y(1)|. Beyond two, Y=√P y solves Y''+kY=0 with k=c²(x²−ρ)/P+1/P² positive decreasing to c². Thus Y'²+kY² decreases and |Y|≤C_r|y(1)| for c≥1. Integrating 1/P from two to infinity proves the exterior upper estimate and hence the first leakage bound.

For the reverse estimate assume λ>1/2, since otherwise it is immediate. The whole-line extension is bandlimited to c with squared norm 1/λ. Plancherel bounds the derivative norm squared by c²/λ. The interior form identity gives ρ≤3. For h=|x−1|≤ε<1/2 on either side, |p|≥h and |x²−ρ|≤4. The integrated equation bounds the absolute solution by

    |y(1)| Σ_{j≥0} (4c²h)^j/(j!)² ≤ |y(1)| exp(4c√h).

Indeed the double integration with kernel 1/h on the outer integral sends h^j to h^(j+1)/(j+1)². The remainder vanishes by local boundedness. The same sum without the constant bounds |y(x)−y(1)|. This proves the earlier uniqueness assertion (for larger ρ change the constant). On a fixed small multiple of c^(−2) outside, |y|≥|y(1)|/2, providing a lower exterior mass of order c^(−2)|y(1)|².

Inside at x=1−ε the flux equation bounds |y_z|/c by 4cε times the displayed exponential bound. Propagate to zero on the finite z interval with V=p(x)(x²−ρ), k_η=√(|V|+η) for fixed η>0. The Euclidean norm of (k_η y,y_z/c) has absolute logarithmic derivative bounded almost everywhere by

    |k_η'/k_η| + c |k_η+V/k_η|/2
    ≤ C(η)+c(√max(V,0)+√η).

This follows from the symmetric part of its first-order system and bounded V' for ρ≤3. The integral of √max(V,0) is at most I(r) when ρ≥r². Parity, normalization and the edge estimate now give

    1 ≤ C(ε,η)(1+c)|y(1)| exp(c[4√ε+I(r)+√η atanh(1−ε)]).

First take c large, then η down to zero and ε down to zero. The lower exterior mass and λ>1/2 finish the uniform reverse estimate. These ordered limits mean every fixed positive slack in the exponential rate works eventually, without an asserted finite cutoff.

## BE1546D · PROVED · Actuator-compatible synthesis
Suppose r*<r<1. There is a smooth real pulse of area a supported strictly inside the central interval of duration r, with strict slack in both caps. Take the maximal tent or trapezoid on a slightly shorter interval still above r*, scale down to area a and convolve with a sufficiently narrow smooth nonnegative unit-mass mollifier. Write g for its profile on the x interval, supported in |x|≤r₀<r. Project onto the modes ρ≤r². This projection converges to g in C¹.

Indeed for a discarded mode use

    ⟨g,y⟩=c^(−2) ⟨L₀(g/(ρ−x²)),y⟩

on the support, extending the quotient by zero. Iterating k times bounds the coefficient by C_k(c²+χ)^(−k), since all fixed-order derivatives of the reciprocal on this support are O((1+ρ)^(−1)). Normalized eigenfunctions have C¹ norm ≤C(1+c²+χ)²: integrate the flux from the closer endpoint first against the L² bound to control total variation, then against the resulting supremum bound to control the derivative. Summing with χ_n≥n(n+1) gives the claimed convergence. The continuous limit agrees with the L² expansion.

There are O(c+1) retained modes, so by C and Cauchy–Schwarz the projected endpoint values are at most exp(−c I(r)+o(c)). Subtract their linear interpolant to impose exact idle endpoints. Its squared norm is at most exp(−2c I(r)+o(c)), and the tail operator is a contraction. Restore area by a scalar factor tending to one. C¹ convergence preserves both caps (the physical derivative is twice the x derivative). The retained spectral tail estimate and triangle inequality for the tail norm give q_s≤exp(−2c I(r)+o(c)). Send r down to r* by continuity of I.

## BE1546E · PROVED · Converse and failure of the gap strategy
If along any diverging sequence the vector price decayed at an exponent strictly above I(r*), choose 0<r<r* close enough that it also beats I(r). By C the componentwise mass in ρ≥r² tends to zero. On each outer region |x|≥r+ε the lower modes vanish uniformly in aggregate. Indeed the same positive growth argument as in C between r+ε/2 and r+ε bounds every normalized low mode there by C_ε exp(−c d_ε) with d_ε>0, uniformly by the fixed positive minimum of the transformed potential on that interior segment. Sum by Cauchy–Schwarz using the actuator norm bound and O(c+1) modes.

A subsequence converges uniformly by the fixed slew and amplitude bounds. Its limit is therefore supported in |x|≤r, has idle endpoints there and still has area of the norm at least a by the speed bound. But that area is at most A(r)<a. This contradicts feasibility. When r*=1 the same argument excludes every positive rate and bounded price gives rate at least zero. This completes A.

For the zero-mean gap δ_b of 1545 the rate is instead I(0)=1. For the upper price project a fixed nonzero smooth odd function supported in |x|<r as in D. The projection is odd and its norm stays bounded below. Send r down to zero. For the reverse bound repeat C with r=0 in the reverse estimate only, which uses no positive lower cutoff on ρ. Thus δ_b/q_v tends to zero exponentially for every fixed finite feasible cap pair. In 1545 B any R>a is bounded by A(1), and U≥q(R)≥q_v. Consequently that sufficient test must eventually fail even with optimized comparison area. This does not imply a physical noncommuting advantage.

## BE1546F · PROVED · Rigidity of the limiting pulse
For any sequence attaining the rate, apply the low-mode localization argument in E with every r>r* below one, since I(r)<I(r*). Every uniform limit is supported on the central slot of duration r* (automatic if r*=1). The pointwise norm is bounded by its maximal envelope. Equality of integrated area follows from A(r*)=a and the displacement constraint, so continuity forces the full envelope everywhere. Propagators converge by the integral equation or the unitary difference estimate. The limiting Bloch path must traverse a shortest arc with full speed, hence has constant axis by 1539 C (at antipodes every shortest arc is a great semicircle). By compactness the uniform distance to this family tends to zero, even if the axes do not converge. This describes the limiting shape, without bounding spectral effects of small deviations.

## BE1546G · NUMERICAL · Example
With H=5, D=100, the [1538 action](../phase-1538-switch-cap/FINAL-MEMO.md) gives .23234<r*<.23236. Substitute 1−x²=(1−r²)y² in I. The integrand becomes (1−r²)√[(1−y²)/(1−(1−r²)y²)] on [0,1], decreasing in y and r. [Output](experiments/local.txt) uses left and right sums at the two radius endpoints with outward integer square roots. It encloses the limiting rate only.

## Decision
The only possible asymptotic advantage at fixed caps is subexponential. Next test whether narrow corrections to the limiting envelope can improve the price ratio, accounting for the nonlinear endpoint. No finite-band threshold or hardware, priority or all-pillar closure follows.
