# CLOSED · Separating the mean axis from zero-integral control
## Record check
[Screen](bibliography/). DERIVED. Reopen 1544-4 with arbitrary clocks. The projection criterion, trial bank, caps and spectral powers are post-design. Keep [1538](../phase-1538-switch-cap/FINAL-MEMO.md) and the [1539](../phase-1539-spectral-price/FINAL-MEMO.md) dimensionless single-slot price Q_b on [0,1], b=BT. Controls are absolutely continuous, idle at both ends, with |u|≤ΩT and |u'|≤ST² after rescaling. The task is displacement at least 2a for a=arccos(−1/4)/2, so a<.912 and cos a=√(3/8). The cost-eight worst-setting design uses the same limiting displacement. Keep angular frequency and the full SU(2) model.

## TG1545A · PROVED · Endpoint loss charged to the transverse field alone
Write u=h e+v for e a constant unit vector along the mean (any unit vector for zero mean), ∫h=M≥0, v perpendicular to e pointwise and ∫v=0. If M<a, every successful drive satisfies

    ||v||²₂ ≥ 2(cos M−cos a) ≥ 2(1−cos a)(a−M)/a.

Indeed use the quaternion convention of [1543](../phase-1543-sharp-geometry/FINAL-MEMO.md). Factor the trajectory as exp(e∫₀ᵗ h) r(t). Then r'=w r, w a rotation of v about e, so w is perpendicular to e and |w|=|v|. The terminal real part of exp(eM)(1+∫w) is exactly cos M. The remaining norm is at most ∫ |w(t)| |r(t)−1| dt ≤ (∫|v|)²/2 by unitarity and integration of the speed. Displacement forces the terminal real part ≤cos a. Apply Cauchy–Schwarz and the chord lower bound for cosine on [0,a]. This argument does not require a perturbation or bounds on sign changes of h.

## TG1545B · PROVED · A sufficient test at any bandwidth
Let q(m) minimize Q_b over signed scalar pulses of mean m with the same caps and endpoints. Existence for feasible m follows by uniform compactness. The function is convex by mixing, even, and strictly increasing for positive m by scaling and strict positivity of Q_b. A scalar minimizer at a can point along any great-circle normal. Write δ_b for the infimum of Q_b(v)/||v||² on nonzero zero-mean scalar L² functions, without actuator restrictions.

For any R>a feasible and upper bound U≥q(R), it suffices that

    δ_b · 2(1−cos a)/a > U/(R−a).

Then every vector minimizer is fixed-axis. For M≥a, Q_b(u)=Q_b(h)+Q_b(v)≥q(M)+δ_b||v||², with strict loss for nonzero v. For M<a, convexity bounds q(a)−q(M) by (a−M)U/(R−a). Apply A componentwise for the spectral price of v using its zero integral. This proves strict loss. Hence the actual optimum is q(a), including signed longitudinal drives with arbitrary temporal shapes. The proof also works for the supremal setting by compactness as in 1542 D. It does not assert every nonlimiting setting has to minimize its own cost.

Take R=2a and a feasible unit-area shape p after scaling by R. It suffices that δ_b>5 Q_b(p) since 2a²/(1−cos a)<5. This simplification needs actuator headroom. For an envelope of area between a and 2a it cannot be used, even when the endpoint is feasible.

## TG1545C · NUMERICAL · A continuum certificate through 13.5
For ΩT≥5 and ST²≥100 the sufficient test holds on [6,13.5] by [exact arithmetic](checks/local.py) below. Combined with [1541](../phase-1541-commutator/FINAL-MEMO.md) this proves fixed-axis optimality on [0,13.5] under these caps. They allow the trial pulses, and all larger finite caps are covered. This is a comparison of minima, not an explicit hardware synthesis of the optimal scalar pulse.

On each half-unit bin [l,r], upper bound the trial tail at l and lower bound δ at r by monotonicity of the band integral. With x=2t−1 and normalized measure dx/2, the band energy is b/π times the squared norm of the transform with kernel exp(−ibxy/2), output coordinate y with the same measure. The time-origin phase cancels. Replace the exponential by its degree-34 Taylor polynomial. The operator norm error is at most η=7³⁵/35! by the integral remainder and unit measures. The band form error on a unit vector is at most (14/π)(2+η)η<10⁻⁸ throughout [6,14].

The trial bank uses p proportional to (1−x²)[1+h(1−x²)]^k. Normalize to mean one by moments of dx/2. With peak P the derivative in t is bounded by 4(k+1)P by product differentiation. The code checks caps after scaling by 2·.912. It integrates the polynomial transform exactly and adds the form error times the squared norm. The trial choice is only an upper bound on q(2a), imposing no functional restriction on competitors.

For the right endpoint split odd and even input spaces. Project input monomials orthogonally off constants. The output Gram matrix G has entries 1/(i+j+1) within each parity. The input Gram H subtracts 1/[(i+1)(j+1)] for even parity only. With diagonal coefficients D_i=(−1)^floor(i/2)(r/2)^i/i! (irrelevant common phase removed), the nonzero squared singular values are the nonzero eigenvalues of D G D H by cycling the finite factors of the transform and its adjoint. Thus the maximum of the two traces of [(r/π)D G D H]^32 bounds the 32nd power of the largest compressed band eigenvalue of the approximation. Integer scaling clears all denominators. Increasing r/π using a lower π bound is safe. If this trace bound is less than (1−10⁻⁸−5 Q_upper)^32 with positive base, the full L² gap passes. No grid of admissible pulses is used.

[Rows](experiments/local.txt) give left endpoint, k, h, upward trial bound in 10⁻⁷ units, downward one minus the trace bound in those units, and test result. π is enclosed by the arctangent identity of 1539 E. The initial eighth-power bound failed starting at 11.5. The 32nd power passes through 13.5. The retained last row [13.5,14] fails this test and gives no physical separation.

## Decision
This excludes arbitrary noncommuting trajectories on a broad interval under explicit cap headroom. Next seek a sharp relation between zero-mean concentration and attainable scalar cost at large bandwidth, or test the cap-limited regime where the comparison pulse cannot fit. The single-slot model does not price repeated train interference, storage or transduction. Priority and all four gates OPEN.
