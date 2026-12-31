# Uniform quadratic decisions at a faithful reference

## Record check

[Design](DESIGN.md), [sources](bibliography/), [TAG1–2](../phase-401-tagged-recovery/FINAL-MEMO.md), [J–K](../phase-1828-entropy-curvature/DOMAIN.md), [delayed record](../phase-1829-delayed-estimation/CERTIFICATE.md). The uniformity below concerns one use with an arbitrary effective POVM. No uniformity in a growing number of copies is assumed.

## LD1830A · PROVED · Minimal entropy curvature suffices

Let s be a faithful normal state on a von Neumann algebra. Let r_u be faithful normal states with predual derivative ℓ at zero, r₀=s. Suppose 2D(r_u||s)/u²→K(ℓ)<∞, the least curvature of J. Give a fair sign σ and prepare r_{σu}. For any POVM E, predict σ by a report a in [−1,1] with reward 2σa−a². Write G_u(E) for its best expected reward. Then

    sup_E |G_u(E)/u² − F_E(ℓ)| → 0,

where F_E is the squared L² norm of the density of ℓE relative to sE. For output probabilities p,r the optimal report is (p−r)/(p+r), and the gain is ∫(p−r)²/[2(p+r)] in any common dominating measure, with zero on joint zeros. This is the measured triangular objective before maximizing over E. For affine paths s±uℓ the identity is exact by substitution.

### A fixed resolvent test

For t>0 put ℓ_u=(r_u−s)/u and

    q_u(t)=sup_y [2 Re ℓ_u(y)−s(yy*)−t r_u(y*y)].

Use q(t) with ℓ,s in place of ℓ_u,r_u. By substitution in TAG1–2 as in J, 2D/u² is the integral of q_u against 2dt/(1+t)², and K the corresponding integral of q. All terms are nonnegative. Each fixed y gives liminf q_u≥q after taking the supremum. Thus the negative parts of q_u−q converge in integral to zero by domination by q, and the positive parts do too by the hypothesis. These functions are decreasing in t and satisfy q_u(a)≤(b/a)q_u(b) for 0<a≤b, by rescaling the quadratic objective. The same holds for q, which is finite and continuous on the positive axis by integrability and this comparison. Squeezing by interval averages on either side yields q_u(1)→q(1).

Consequently, if self-adjoint z_u are uniformly bounded and s(z_u²)+r_u(z_u²)=O(u²), then

    (ℓ_u−ℓ)(z_u)=o(|u|).

Indeed take fixed y within ε² of the limiting supremum at one. The objective gap at y is eventually at most 2ε². Vary y by real multiples of z_u and complete the scalar square. This bounds the difference between ℓ_u(z_u) and Re[s(y z_u)+r_u(y* z_u)] by √2 ε times the square root of the stated second moment. The limiting objective gives the analogous bound for ℓ. Their mixed terms differ by u Re ℓ_u(y* z_u)=o(|u|) for fixed y: z_uΩ_s→0 implies strong convergence by boundedness and cyclicity of the commutant, and ℓ_u→ℓ in norm. Let ε decrease after the limit. This sequential estimate permits z_u to depend on E and the sign of u.

### Uniform approximation by affine experiments

Choose centered order-bounded ℓ_n with score columns converging to that of ℓ by J. Put s_{u,n}=s+uℓ_n, faithful for small |u| at fixed n. For arbitrary E write p=r_u E, p₀=sE, p_n=s_{u,n} E. Let h=(p−p_n)/(p+p_n) and H²=∫ h²(p+p_n). The effect integral z=E(h) is self-adjoint of norm at most one with z²≤E(h²). As p_n≥p₀/2 eventually,

    s(z²)+r_u(z²) ≤ 2H²,     H²=u(ℓ_u−ℓ_n)(z).

By the t=1 objective and real rescaling, |ℓ_u(z)|≤√q_u(1) √[s(z²)+r_u(z²)]. Also |ℓ_n(z)|≤||C_n|| √s(z²) for score column C_n. Hence H=O(|u|) with a constant independent of E and of n after its threshold. Apply the fixed resolvent test and then the score norm bound to obtain

    H² ≤ o(u²)+√2 |u| ||C−C_n|| H.

This holds on every sequence of readouts at fixed n. Thus limsup as u→0 of sup_E H/|u| is at most √2 ||C−C_n||. The same bound holds for negative displacements.

Finally √G is the L² norm of the pointwise function (x²−y²)/√[2(x²+y²)] on the two square-root densities. This homogeneous function extended by zero at the origin is 3-Lipschitz by differentiation on the unit circle and radial decomposition (the gradient norm is at most √2 away from zero). The L² distance between √p and √p_n is at most H by scalar comparison. Therefore √G/|u| is uniformly approximated in the iterated limit by √F_E(ℓ_n). The latter differs from √F_E(ℓ) by at most ||C_n−C|| by the score contraction of 1828E. Let n increase. All limiting square roots are bounded by ||C||, so squaring proves A.

## LD1830B · PROVED · Delayed optimization

Let q range over a compact metric question space. Assume q↦r_{q,u} is predual continuous, with a common null s, uniform predual differentiation, continuous score columns in the weighted curvature norm of J and uniform convergence of the scaled entropies to K(ℓ_q). Then A is uniform also in q. Otherwise take a violating sequence and pass to q_j→q. The fixed resolvent proof applies along this sequence with limiting derivative ℓ_q and K(ℓ_q), approximating by its single core sequence. Score contraction controls replacement of the Fisher target at q_j.

For any fixed class of instruments and post-disclosure measurement choices E_q, allow unrestricted classical processing of their outcomes after q is disclosed. With standard Borel kernels the optimal sign reports can be chosen jointly Borel: compute ratios on refining finite generating partitions and take the martingale limit with default zero on failures, separately almost surely at every q. Thus uniform convergence survives infimum over q or prior averaging, then supremum over strategies, by the sup norm inequality. This includes fixed finite coherent dimension, arbitrary accessible restriction, and freely chosen strategies depending on |u|. The sign prior remains fair conditional on q. To apply 1829A to the worst question, fold the two signs into a classical hidden register in the payoff calculation: for each q the reward functional is the sum of two state evaluations with fixed weights. All continuity, compactness and insertion arguments there operate termwise, with the sign inaccessible to the instrument. This is not a minimization over the sign.

For a finite uniform list of k questions and a common classical readout before disclosure, the best gain divided by u² tends to F_shared/k. Subtracting k times this limit from summed input K gives exactly the restriction, modular and shared-measurement split of [1828B](../phase-1828-entropy-curvature/CURVATURE.md) on the dominated core. Thus a bounded discrimination reward tests the local budget without requiring an unbounded unbiased estimator.

## LD1830C · NO-GO · Finite entropy curvature alone

On pairs (n,±), n≥1, put mass p_n/2 on each sign with p_n=3·4^(−n). For small |u| choose n with p_n≥u²>p_{n+1}. Change only this pair by factors 1±sign(u) a where a∈(0,1) solves

    p_n [(1+a)log(1+a)+(1−a)log(1−a)]/2 = u²/4.

The bracket increases continuously from zero to log 2. Its target lies in (1/16,1/4], so a is bounded away from zero and one. The states are faithful, their predual derivative is zero since p_n<4u², and 2D/u²=1/2 exactly. Reading the pair index and sign gives G=p_n a², so G/u² stays bounded below despite zero Fisher information at the null. Even the binary question of which sign within the selected pair occurred, with a third report for the complement, suffices when the readout varies with u. Every fixed finite record instead has G/u²→0 by the zero derivative and positive null masses after removing null effects. This falsifies interchanging optimization and the limit under mere differentiability and finite entropy curvature. The example assumes no continuity away from zero.
