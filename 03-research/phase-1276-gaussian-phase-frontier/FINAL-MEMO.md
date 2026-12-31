# CLOSED · Suffix projection, exact Gaussian frontier and sine certificates

## Record check

[Design](DESIGN.md), [screen](bibliography/), [DC1275](../phase-1275-charge-dual-certificates/FINAL-MEMO.md), [GF1274](../phase-1274-general-charge-frontier/FINAL-MEMO.md), [SP1272](../phase-1272-stopped-phase-cost/FINAL-MEMO.md), [NC1273](../phase-1273-nonlinear-charge-response/FINAL-MEMO.md). Keep the stopped calibration, relative rail charge, unrestricted invariant storage and scaled excess phase risk. Compare the sine reference with a separately specified Gaussian family. This changes the physical input resource.

## GP1276A · PROVED · Projected inequality

Write c=1−α, v=αc/4, 0<α<1. Let Q have density p with prior score L=p'/p and prior Fisher information J=E L². Use either the sine density of GF1274 or a centered normal of variance A>0. For budget ε≥0 define β=min(c,√(αcε)). The sharp normalized charge error V obeys

    (c−β)² / (J+4(α+β)²/α) ≤ V(ε)
      ≤ (c−β)² / (1/Var(Q)+4(α+β)²/α).

First work in the limiting fixed-deadline experiment. Set S=αQ+X, T=Q+X+B, Z=Q+X, with X,B independent centered normals of variances α/4,c/4 independent of Q. The estimate H comes from a kernel of Q,S, so B is independent of Q,X,H. Let U be the weak conditional score of H given Q,T along q at fixed t, I=E U²≤4ε. Set W=S−αT=X−α(T−Q), R=H−Z, and F=L(Q)+4(T−Q)+U. As in DC1275B, E[U|Q,T]=0, E F²=J+4+I and

    E[R F]=c−b,    b=E[WU],    |b|≤√(v I).

The integration by parts is valid for a normal prior too, using smooth cutoffs at infinity with bounded derivatives and finite second moments. Since B=c(T−Q)−W, we also have E[B F]=c−b. Subtract the orthogonal projection of F onto B before Cauchy-Schwarz, since E[RB]=0. Thus

    (c−b)² ≤ E[R²] (J+4+I−4(c−b)²/c).

Below threshold ε<c/α, b≤β<c. Replacing b by β and I by 4ε weakens the inequality. The resulting denominator simplifies to J+4(α+β)²/α. This improves DC1275B strictly below threshold. At and above threshold the lower bound is zero.

For the upper bound take the SP1272 tilt Y=(α+β)Q+X. Conditional on Q,T this is normal with mean αT+βQ and variance v, hence the observation costs I/4=β²/(αc). The target is Y+(c−β)Q. The best affine estimate of Q from Y has residual variance (1/Var(Q)+4(α+β)²/α)^−1 by covariance regression. This gives the stated upper bound, including zero at β=c. A deterministic affine estimate can only reduce the information cost.

## GP1276B · PROVED · Gaussian equality including the stopped physical model

For a centered Gaussian reference J=1/A. Both bounds coincide, giving the complete leading curve including adaptive timing. Here is the transfer to finite experiments, since GF1274 originally assumed compact sine support.

Let m_n=ceil(√n log n) and use reference labels j=−m_n,...,m_n with nonnegative amplitudes proportional to exp(−j²/(4An)). Translate labels by m_n for nonnegative physical weights, subtracting the known offset from the calibration target. The centered variable q=j/√n tends to N(0,A) with convergence of all fixed moments by Gaussian Riemann sums. The collective reference chord risk is the squared norm of the adjacent amplitude difference with zero extension. Multiplying by n gives limit 1/(4A): on compact sets the difference quotient tends to the derivative of the normalized amplitude, and the Gaussian derivative bound C_A(1+|q|)exp(−q²/(8A)) dominates interior quotients for mesh ≤1. The two truncation jumps cost O(√n exp(−log² n/(2A))) after scaling. Thus the total leading phase coefficient at excess ε is 1+1/(4A)+ε when spending the budget, by [SR1241](../phase-1241-shared-reference-risk/FINAL-MEMO.md).

SP1272A is finite and holds for these translated amplitudes. For the lower bound, GF1274A works on every compact q,t range, since the Gaussian probability ratio at mesh δ=1/√n is exp(δq/A−δ²/(2A)) for the backward step. All test supports are eventually interior. Tightness of q replaces boundedness in GF1274B, whose stopped martingale bound and continuation depend only on the independent signal. Thus every finite-risk subsequential limit within budget yields a deadline kernel with no greater error and I≤4ε. No density approximation theorem for unbounded priors is needed for this direction.

For recovery use the finite Gaussian-smoothed tilt at fixed σ>0 as in SP1272B. Its scaled adjacent cost is bounded uniformly in j and signal weight by the squared-root translation bound there. The integrated tail outside compact q is negligible as the compact grows by Cauchy-Schwarz and Gaussian tightness. Central convergence gives β²/(4(v+σ²)); the affine estimator's risk converges by second moments. Sending σ to zero by a diagonal sequence realizes the upper bound. This proves the result using finite ladders, whose span here grows like 2√n log n. A fixed input span D√n does not have that Gaussian limit.

## GP1276C · PROVED · Strict sine separation and a reference comparison

For the sine prior the projected lower inequality is strict for ε<c/α. By GF1274 a minimizing kernel exists. Equality requires b=β, I=4ε and U=(β/v)W by equality in the first covariance bound, including U=0 at ε=0. It also requires

    R=κ [L(Q)+(4+cβ/v)X],     κ=(c−β)/(J+4(α+β)²/α)>0,

by projected Cauchy-Schwarz. Thus H=Q+κL(Q)+kX with k=1+κ(4+cβ/v). Given Q=q,T=t this has Gaussian variance k²v and mean q+κL(q)+kα(t−q). Its score at fixed t is (1+κL'(q)−kα)W/(kv) by ordinary differentiation on the open support. Uniqueness of the weak score forces 1+κL'(q)=k(α+β) almost everywhere. This contradicts L'(q)=−2(π/D)² csc²(πq/D). The upper inequality is also strict there by NC1273B for interior budgets, and at ε=0 by nonlinearity of the bounded posterior mean compared with the unbounded affine estimate of Q.

At matched prior Fisher J=4π²/D², the Gaussian with A=1/J has the same leading collective phase coefficient as the sine but strictly smaller optimal charge error below threshold. At matched variance A=D²(1/12−1/(2π²)), obtained by integrating the sine density, the Gaussian instead has strictly larger optimal charge error at the same excess budget. These comparisons price different resources. The latter does not fix the baseline phase coefficient. Neither comparison equalizes physical support.

## GP1276D · NUMERICAL · Interior enclosures

Choose α=1/2 and ε=1/4, one quarter of the zero-error threshold, so β=1/4. The [rational check](checks/project.py) uses alternating arctangent bounds on π in the two formulas above. See the [receipt](experiments/project.txt) for outward-rounded limits on V and the width of each certified interval. The identity π/4=4 atan(1/5)−atan(1/239) follows by tangent addition (tan of the quadrupled angle is 120/119 and the difference is in the first quadrant). These are analytic enclosures evaluated in exact fractions, not finite-shot predictions.

## OPEN

Tighten the sine interval using nonlinear primal and dual tests. Compare implementations under genuinely matched charge support and physical control constraints. Priority and experimental performance remain open.
