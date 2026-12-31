# CLOSED · Strict improvement over affine readout throughout the interior

## Record check

[Design](DESIGN.md), [screen](bibliography/), [SP1272](../phase-1272-stopped-phase-cost/FINAL-MEMO.md), [SC1271](../phase-1271-stopped-charge-frontier/FINAL-MEMO.md). Same deterministic deadline M=floor(αn), 0<α<1, c=1−α, v=αc/4, sine density π on [0,D] with D finite positive. In calibration Q has density π, X is independent N(0,α/4), S=αQ+X and Z=S+cQ. Cost means n times excess phase chord risk over the collective optimum, in the limit. Charge risk is normalized mean squared error. The quantum realization uses unrestricted coherent retention as in SP1272A. The comparator consists of SP1272B–C tilts with smoothing tending to zero.

## NC1273A · PROVED · Weighted derivative cost

Use U=S+f(Q) with bounded continuously differentiable f and bounded derivative, extended to a neighborhood of [0,D]. Its attainable cost is

    E_f = ∫ π(q) f'(q)² dq / (4v).

Indeed in the finite construction replace βl/√n by f(l/√n), retain Gaussian smoothing σ>0, and use the square-root instrument and matching phase decoder. In SP1272B the scaled adjacent center displacement becomes M/n−I+f'(q)+o(1), uniformly for the reference indices. The limiting conditional density derivative is −f'(q) times the shifted Gaussian derivative. The same tail estimate holds with 4 replaced by (1+sup|f'|)². The reference edge weights converge by Riemann sums to π(q)dq, giving the stated integral with v replaced by v+σ². Let σ decrease sufficiently slowly as n grows. Every continuous charge estimator of at most linear growth used below transfers by the joint CLT and bounded fourth moments. This is the cost achieved by retaining U, without claiming that every implementation of a coarsening pays it.

## NC1273B · PROVED · Equal-cost improvement at every interior tilt

Write a=α+β, b=c−β for 0≤β<c, U_a=aQ+X, μ_a(u)=E[Q|U_a=u], H_a(u)=u+b μ_a(u). Then H_a is the charge posterior mean. Differentiation under the Gaussian integral gives μ_a'=4a Var(Q|U_a=u)/α. The first two derivatives of H_a are bounded by compact Q support (the second uses the third centered moment), and H_a'≥1.

For perturbation f(q)=βq+t h(q) keep the original decoder H_a. Its risk derivative at zero is

    −2b ∫ π(q) L_a(q) h(q) dq,
    L_a(q)=E_X[(q−μ_a(aq+X)) H_a'(aq+X)].

The remainder is O(t²) for bounded h by Taylor expansion and bounded baseline residual. The integral of π L_a vanishes by conditional centering. Define

    G_a(q)=∫_q^D π(x)L_a(x) dx / π(q)

with endpoint values zero. This function is continuous, since the numerator vanishes cubically at either endpoint and π quadratically. It is strictly positive inside: the numerator is the expectation of H_a'(U_a) times the conditional covariance of Q with the upper threshold indicator at q. Every posterior has positive density on the whole interior. Thus G_a is nonconstant. Integration by parts gives ∫π L_a h=∫π G_a h'.

For β>0 take h(0)=0 and h'=G_a−Eπ G_a. Use

    f_t(q)=β (βq+t h(q)) / √(β²+t² Varπ G_a).

Its derivative has exactly the original weighted squared norm β², and its first variation is h. The error decreases at rate 2b Varπ G_a>0. In particular some small positive t strictly improves the *optimal* affine decoder at the same asymptotic phase cost, even using the unchanged decoder. If desired f_t remains increasing for sufficiently small t. The normalization is applied before the asymptotic construction. This proof does not compare finite n at identical exact penalties.

Any affine slope outside [0,c] is dominated for a budget constraint: at equal absolute slope ≤c the positive choice has smaller residual coefficient and a larger absolute Gaussian signal coefficient, hence no larger posterior variance by degradation. Above c one may instead use the exact-charge endpoint. Intercepts are immaterial. Even the best tagged random mixture of these affine strategies at an interior budget is strictly improvable. The compact curve on [0,c] has a compact convex hull with finite mixtures realizing its lower boundary. The two endpoints alone yield at best the chord V_α(1−β²/c²) at budget β²/(αc), strictly worse than the affine bound V_α(1−β/c)² of SP1272C. Thus a minimizing finite mixture uses an interior component. Replace it by the construction just proved and keep its tag. All conditional phase risks are uniform in phase. This argument does not cover arbitrary noisy affine observations with nonvanishing smoothing.

## NC1273C · PROVED · Local optimum for fixed smooth additive directions

At β=0 put G=G_α. For any fixed smooth direction h with ∫π h'²=1, the first-order gain at f=t h is 2c ∫π G h' even with posterior reoptimization. To see the last point, condition on the perturbed observation u. The posterior likelihood relative to the baseline is proportional to exp((t h(q)(u−αq)−t²h(q)²/2)/(α/4)). Along the interpolation its posterior mean of Q has derivative bounded by C(1+|u|) by the covariance formula. The conditional charge equals u+cQ−th(Q), so the squared difference between the new and old posterior means averages to O(t²). By orthogonal projection this is exactly the extra improvement from changing decoders.

Consequently the best first-order gain per square root of phase cost in this class is

    4c√v ||G||_{L²(π)},

attained by h'=G/||G||. Smooth endpoint extension follows from the smooth Gaussian averages and the removable endpoint factors above. This is strictly larger than the affine value by strict Cauchy-Schwarz.

## NC1273D · PROVED · A signal-dependent direction improves even that local slope

Consider U=S+t h(Q,S), where h and its derivatives through order three are bounded and smooth, and |t| small enough that the map in S is increasing with derivative ≥1/2. Use extensions in q near the support. Write w=∂_q h. The achievable scaled phase cost to second order is

    t² A(w)/4 + o(t²),     A(w)=E[(∂_s w(Q,S))² + w(Q,S)²/v].

Here are details of the two limits. Conditional on scaled reference q and scaled total T=q+(J−n/2)/√n, the limiting S law is N(αT,v). Along the adjacent edge its scaled increment is M/n−I, with conditional expectation tending to zero in L¹ on central sequences. Taylor expansion of the perturbed center gives scaled increment (1+t h_s)(M/n−I)+t w+o(1). With fixed Gaussian smoothing, the bounded-increment argument of NC1273A thus gives one quarter the integrated Fisher information of the transformed conditional density in q at fixed T. Indeed the density derivative is the integral of −t w times the smoothing kernel derivative. The integration law is Q distributed by π and T conditional on Q normal with mean Q and variance 1/4.

For zero smoothing write F(s)=s+t h(q,s), f the N(αT,v) density. The output density at F(s) is f(s)/F'(s). Differentiating at fixed output yields the score

    −t [∂_s(w/F') + (w/F') f'/f].

The smoothed score is the conditional expectation of this score given the noisy output by differentiation of the convolution. Its squared norm converges to the unsmoothed one as σ decreases: approximate the square-integrable score by bounded continuous output functions, whose evaluations at the noisy output converge in mean square. Conditional expectation minimizes squared prediction loss. The norm is dominated by the original squared norm, uniformly integrable here by the Gaussian and bounded derivatives. Thus a diagonal sequence realizes the unsmoothed cost. Divide by t² and let t tend to zero. Gaussian integration by parts in s gives ∫(w_s+w f'/f)² f=∫(w_s²+w²/v)f, proving the formula after averaging.

Keeping H_α as decoder, the linear gain is 2c B(w), where

    B(w)=E[K(Q,S) w(Q,S)],
    K(q,s)=H_α'(s) ∫_q^D (x−μ_α(s)) p_s(x) dx / p_s(q),

and p_s is the posterior density of Q given S=s. This follows by the same integration by parts conditional on S. K is positive and continuous inside. At each fixed interior q it tends to zero as s→+∞: rewrite the numerator using the complementary lower interval, where p_s(x)/p_s(q) is bounded by C_q exp(−4s(q−x)) for x≤q and s>0. Therefore K genuinely depends on s. Its conditional mean given Q=q is G(q), by integrating against the joint density or testing the additive identity.

Take w₀=G(q). The derivative of B(w)/√A(w) at w₀ in a smooth compactly supported interior direction u is E[(K−G)u]/√A(w₀), since B(w₀)/A(w₀)=v and ∂_s w₀=0. This is strictly positive for a negative bump where K<G. The perturbed direction is realizable by integrating w in q from zero. It has bounded smooth derivatives as required. Hence for small positive perturbation the gain per square root of cost exceeds NC1273C, already with the unchanged decoder. This is a local comparison of fixed directions, not a global bound on arbitrary sequences.

## OPEN

Find the sharp interior frontier for arbitrary kernels or prove matching local converse bounds. The role of adaptive timing away from the two endpoints remains unresolved. No device or novelty claim is made. [Checks](checks/README.md) cover algebraic identities only.
