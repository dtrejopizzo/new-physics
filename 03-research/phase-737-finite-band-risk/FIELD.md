# Variable score fields, inverse sensitivity and a physical obstruction

## Record check

[737-21](SMOOTH.md) leaves variable fields and correlated laws open. [FBR16](CHORD.md) concerns a worst-direction modulus. Here the local quantity prices both target derivatives together, with an explicit bias term. See [search limits](bibliography/README.md), [program](checks/field.py) and [receipt](experiments/field.txt). The frequency, counts, matrix and moment thresholds were chosen during exploration. Priority OPEN.

## FBR27 · PROVED · Dual formula for the strongest first-score field bound

Work on a bounded open box in real coordinates s, with positive smooth interior prior density π of mass one. Write E for prior integration and use Euclidean and Frobenius pairings. Let z and its weak first derivatives be square integrable under π. There are finitely many available Bernoulli rows p_j(s), smooth with probabilities bounded away from zero and one and bounded derivatives. Put b_j=∇p_j/√(p_j(1−p_j)). Assume the matrix with rows b_jᵀ has smallest singular value uniformly positive (full column rank). Define for an input-by-output matrix G

    g_s(G) = max_j ||Gᵀ b_j||,
    g_s*(L) = min { Σ_j ||u_j|| : L = Σ_j b_j u_jᵀ }.

The second norm is dual to the first: the image of the compact sum-of-lengths unit ball under the indicated map has support function g_s, and separation identifies its gauge. Uniform rank and boundedness give equivalence with Euclidean norms. Measurability follows also by taking the dual supremum over a countable dense set.

For a smooth compactly supported field G let D G be the columnwise weighted divergence π⁻¹ div(πG). With N independent fresh preparations, adaptive row choices and arbitrary final estimates, Bayes squared error is at least

    L_N = sup_G { 2 E〈∇z,G〉 − E||D G||² − N E g_s(G)² }
        = min_f { E||z−f||² + E g_s*(∇f)² / N }.                 (1)

The minimum runs over weighted square-integrable f with distributional derivatives on the open box in weighted L². No boundary value is imposed on f.

**Risk bound.** For likelihood score S use the test vector D G + GᵀS. Integration by parts cancels the estimator's conditional mean derivative and leaves E〈∇z,G〉 as its pairing with estimation error. Conditional centering eliminates the cross term. The projected score second moment is at most N E g_s(G)² by summing conditional variances as in FBR22. Expand the square after subtracting the test vector. This argument does not presume a differentiable decision rule. For fixed random seed the finite transcript likelihood is smooth and differentiation acts only on those probabilities.

**Equality of the variational expressions.** Give the product space of vector and matrix fields the squared norm E||x||²+N E g_s(Y)². On the subspace (−D G,G) the functional E〈∇z,G〉 equals E〈z,−D G〉 and is bounded. Optimizing the scalar multiplier of each G identifies its squared norm with the supremum in (1). Hahn–Banach gives an extension of equal norm. By Hilbert space representation in the equivalent ordinary L² norm every extension pairs with some (h,L). Its squared dual norm is E||h||²+E g_s*(L)²/N, by pointwise duality and integration. For the reverse inequality approximate the pointwise supremum of 2〈L,Y〉−N g_s(Y)² by maxima over increasing finite rational grids containing zero, selecting the first maximizer and using monotone convergence. On compact tests the extension identity reads E〈z−h,−D G〉=E〈L,G〉. Since π is smooth and positive inside, πG ranges over compact smooth tests, so L=∇(z−h) distributionally. Conversely every admissible f supplies (z−f,∇f). This proves equality and attainment. Strict convexity of the squared bias gives uniqueness of f up to null sets. It need not be an implementable estimator mean.

**Interpretation.** At a given input the second term uses one common allocation for the output coordinates. Indeed the minimum of Σ||u_j||²/x_j over the probability simplex is (Σ||u_j||)² by Cauchy, attained at weights proportional to lengths for nonzero total length. Zero terms can receive zero mass. The least cost is unchanged by smooth invertible reparameterization with bounded Jacobian and bounded inverse Jacobian, transforming the prior by pushforward. The chain rule multiplies both sides of the row decomposition by the same invertible transpose. The squared bias is unchanged. This is an invariant of this statistical experiment and loss. It is not an equality with the operational risk or a universal physical uncertainty relation.

## FBR28 · PROVED · Strict improvement over constant fields for FBR25

At detuning 8.5 use all four pulses and the FBR25 product law. The check verifies full column rank by multiplying the nominal inverse into the true row enclosure: the infinity residual is below .003, including the 3ε row perturbation. The box scaling is invertible. The compact FBR25 box stays inside positive click and failure probabilities by the FBR25 certificate. Constants belong to the closure of the test space in the product norm: multiply by smooth cutoffs on strips of thickness δ at each face with derivative bounded by C/δ. The prior vanishes quadratically there, giving squared cutoff-gradient cost O(δ). The original divergence is in weighted L², so the omitted tail tends to zero.

The constant-field objective attains a maximum at a nonzero matrix K: the quadratic prior penalty is 10||K||² and E∇z is nonzero. If this were also optimal among fields, first variations against any compact smooth H of either sign would give

    |E〈∇z + ∇D K,H〉| ≤ C E||H||

for some finite C, since g_s² is uniformly locally Lipschitz at K and the divergence cross term integrates by parts. Thus the matrix on the left would be essentially bounded, by testing on interior neighborhoods. But ∇D K is the Hessian of log π times K, with diagonal Hessian entries −4(1+s_i²)/(1−s_i²)². A nonzero row gives an unbounded component approaching its face, while ∇z stays bounded. Contradiction. The improvement is strict for the optimized maximum-per-step score functional. It supplies no numerical size for the improvement.

## FBR29 · NO-GO · One actual policy rules out the prior even with nonlinear bounds

Use frequency 8.5, pulse indices 0,1,2 and counts 43000,44000,13000. Let c be the vector of nominal intercept coefficients and B the nominal two signal columns. For observed click fractions Y return the disk projection of

    W(Y−.0005·1−.95c),
    W = [ −95.92121522   136.91501731    16.69017797
         −112.74594689    43.37285434   −21.32727774 ].

This is a fixed physical policy in the stated rested menu with known transfer. Define normalized nuisance variables x=(d−.0005)/.0005, y=(η−.95)/.049. Suppose E x=E y=0 and E[z | d,η]=0. Dependence between d and η is allowed and the conditional distribution of the signal can change with both. These are conditions on a candidate law for a Bayes lower bound, not promises needed to execute the policy.

Conditional bias before projection differs from

    .0005 x W1 + .049 y Wc + (.049/.95)y z

by norm at most e=||WB−I/.95||_F + 3ε || |W|1 || < .000368, using FBR7. The three modeled terms have total expected squared norm at most

    Q=A E x²+B₀ E y²+C E xy,
    A=.0005²||W1||²,  B₀=.049²(||Wc||²+.95⁻²),
    C=2·.0005·.049〈W1,Wc〉.

The two signal cross terms vanish by conditioning and ||z||≤1. With nominal mean p=.0005·1+.95c, Jensen bounds integrated variance trace by

    V=Σ_j ||W_j||² [p_j(1−p_j)+3ε]/n_j < .012021

where W_j denotes a column. Projection contracts. Thus the Bayes risk is at most V+(√Q+e)². In particular:

* FBR25 has E x²=E y²=1/7 and E xy=0, so even the optimal field bound at this frequency is below .01377.
* For E x²,E y²≤1/3 and E xy≤0, risk is below .016076. Even allowing E xy≤.109 the bound is below .017022.
* For E x²,E y²≤.4 and E xy≤0, risk is below .016882.

Any common prior satisfying the stated centering conditions and certifying .017022 must have Q>.004949. The check uses unrounded V,e for this threshold. Because the rival is admissible, changing the proof method alone cannot rescue FBR25 as the common full-band law. This is not a uniform upper bound over the physical disk.

## Verification and next decision

The 24000-cell rows and ε=.0000004 are inherited from FBR7. All policy inputs are explicit decimals. At 48 digits the mean, bias and variance evaluations use bounded sums and products of numbers below 200 and division by positive counts or .95. Rounding is below 10⁻³⁰, far below the reported decision margins. The computed nominal inverse is used only through the checked residual. The shifted score field needs no numerical solver for the strict comparison.

FBR6 remains OPEN. Test laws with substantial positive offset-gain correlation, extreme calibration weights or signal-calibration alignment. Screen against more than one fixed policy before investing in further lower certificates. No application outside the stated menu follows.
