# Sharp transfer by binary testing
## Record check
[Design](DESIGN.md), [priority and sources](bibliography/), [1953](../phase-1953-finite-entropy/LAW.md). We use Frenkel's integral approach. No priority claim for the representation or its consequences.

## TP1954A · PROVED · Tracial calculation
Use the faithful baseline s, centered Hermitian normal direction h with −s≤h≤s, and 0<u<1 of 1953. Define P(a)=sup over effects e of a(e), and b(z)=P(h−zs)+P(−h−zs) for 0<z<1. In nats the mean over signs of D(s±uh || s) is

    J(u) = u² ∫₀¹ b(z)/(1−u²z²) dz.

First work with finite faithful normal trace τ and bounded densities S,H with S bounded below by a positive scalar. Put B_t=(S+t)^(−1/2) H (S+t)^(−1/2). Differentiate D(S+xH || S) in x. By trace cyclicity in the holomorphic derivative of a log a (integrate the resolvent derivative around the positive spectrum), centering and the log resolvent formula, the derivative is

    τ H(log(S+xH)−log S) = ∫₀^∞ τ[x B_t² (1+xB_t)⁻¹] dt.

Indeed sandwich the difference of resolvents by (S+t)^(1/2). Norm B_t≤1 and O(1/t) at infinity give integrable domination on compact interior x ranges. Integrating and averaging yields ∫ τ[−log(1−u²B_t²)/2] dt. Layer cake gives weight u²z/(1−u²z²) times the integrated trace of {|B_t|>z}. For each sign the trace of {±B_t>z} equals that of {±H−zS>zt} by invertible congruence. In detail the trace of the positive projection of a self-adjoint element is the maximal trace of a projection with strictly positive quadratic form on its nonzero vectors. Any such subspace projects injectively onto the positive spectral subspace, so polar decomposition bounds its trace. An invertible algebra element maps a closed subspace to a closed subspace of equal projection trace by the same polar decomposition. Integrating over t gives b(z)/z by spectral calculus. This proves the formula.

## TP1954B · PROVED · Arbitrary type
For unbounded densities in a finite algebra take p=1_{[1/n,n]}(S), q=1−p. Restrict to pMp ⊕ Cq omitting zero corners. The compressed H is bounded by form domination, and the scalar baseline is strictly positive if present. The trace is inherited. To see convergence, extend back by the normal channel x↦pxp+s(qxq)q/s(q) (omit absent terms). Composed functionals converge in norm by Cauchy–Schwarz and s(q)→0. Lower semicontinuity and data processing in both steps squeeze restricted entropies to the originals. Testing suprema converge by the same comparison. Use dominated convergence since b≤2.

For a general algebra with faithful normal state invoke [Haagerup–Junge–Xu, Theorem 2.1](bibliography/). In the dyadic modular crossed product R lift s,h by the canonical normal conditional expectation onto M. The lifted baseline is faithful. Restriction back recovers both, hence entropy and testing values are unchanged. R has increasing finite subalgebras with weak-star dense union. Testing suprema converge by Kaplansky density (approximate positive contractions via squares). Entropy converges too by the [401 variational formula](../phase-401-tagged-recovery/FINAL-MEMO.md) as used in [1828 A](../phase-1828-entropy-curvature/CURVATURE.md). Specifically for each resolvent parameter the supremum of 2 Re h(y)−s(yy*)−t(s±uh)(y*y) increases to the full value by bounded strong-star approximation and normality. These suprema are nonnegative, so monotone convergence applies after subtraction of the baseline as in 1828. Dominated convergence on the testing side finishes the proof. There is no finite-matrix approximation assumption.

## TP1954C · PROVED · Sharp sandwich
For each normal unital completely positive readout E in Heisenberg notation subtract its output profile from the input profile and sum over the directions of 1953. Call the result L(z). Each difference is nonnegative because E sends effects to effects. Restrict outputs to baseline support if needed. Thus

    G(u)/u² = ∫₀¹ L(z)/(1−u²z²) dz,
    g = K−F = 2∫₀¹ L(z) dz,
    u²g/2 ≤ G(u) ≤ u²g/[2(1−u²)].

The second line follows at zero by dominated convergence and the definition of curvature. For quantum outputs replace F by output entropy curvature throughout. For the classical endpoints the same bounds hold for the infimal loss with g replaced by K minus supremal F, by taking infima. No exchange of optimizers is needed. The kernel increases strictly away from zero, so either bound at fixed procedure is strict if g>0. In particular the zero criterion survives and the entire normalized loss has nonnegative series coefficients in u². The argument applies to each channel in a restriction, storage and readout chain separately.

## TP1954D · PROVED · Both constants sharp at each u
Take four equiprobable atoms, scores ±(a±ε) with independent signs, 0<a<1 and 0<ε<min(a,1−a). Restrict to the outer sign. Then g=ε² and G is the centered second difference [j(u(a+ε))+j(u(a−ε))]/2−j(ua) with j from 1953. Taylor's theorem gives G/(u²g)→1/[2(1−u²a²)] as ε→0. Then let a tend to zero or one. The visible sign attains both optima under this restriction by data processing. Tensoring with any fixed faithful spectator leaves both experiments equivalent by embedding and slicing. These examples test constants only.

## TP1954E · NUMERICAL · Controls
[Exact checks](checks/control.py) verify the second difference curvature brackets via positive series terms through degree 20 with the geometric second derivative truncated consistently. They also check the total mass of the piecewise linear loss profile by trapezoids at every breakpoint. No floating point or entropy approximation enters the proof.
