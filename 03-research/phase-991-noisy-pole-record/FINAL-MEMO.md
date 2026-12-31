# CLOSED · The price of a noisy classical pole record

## Record check

[990](../phase-990-calibrated-gap-law/) uses repeated static offsets. Here no pilot can expose the next independent setting. [989](../phase-989-transient-null-rows/) supplies transient rejection. [988](../phase-988-pole-span-rate/) prices shrinking travel. [Design](DESIGN.md), [search limits](bibliography/). The common residual construction and simultaneous shrinking span were added during analysis.

## NPR1 · PROVED · Statistical experiment and rate

Keep TNR1's two source targets, stable known sea occupation exp(−c x^p), c,p>0, known efficiency, independent preparations and fixed control caps. Each trial independently selects J uniform on three known poles r_j=1+jΔ/2, j=0,1,2, 0<Δ≤1. No command chooses the realization. A calibrated classical channel gives a report Y about J. Conditional on J this report is independent of the input, initial memory and count apparatus. The initial filter mode may depend on J and be correlated with the fresh aperture as in TNR1. The conditional incoming marginal is the prescribed one. There is no extra access to the pole or its environment. No direct measurement of the initial mode. The lower bound grants Y before choosing real rows; the upper bound only needs Y afterward. Each use yields at most two simultaneous counts. Fresh blank or pilot uses count in N.

Write π=Pr(J=· | Y), u=(1,1,1)/3, and assume

    E[(π−u)(π−u)^T] = κ² (I−11^T/3)/3.

This includes every permutation-symmetric channel. Here 1 is the column of ones, 0≤κ²≤1 and κ²=(3/2)E||π−u||². The channel and span may vary with N. Put M=N κ² Δ^4. For expected absolute minimax error on the source occupation or imaginary coherence of the ordered nonnegative bumps,

    −log R_N / log N = α log(1+M)/log N + o(1),

with α=1/2 or min(1,1/p)/2 respectively. This is an exponent law, not an identity for finite risks. The result allows a stationary realization in the adverse class. No independence between two count outcomes is imposed.

## NPR2 · PROVED · Conditional moment reconstruction

For κ>0 put G=E ππ^T and w(Y)=G^(-1)π. Its eigenvalues before inversion are 1/3 on constants and κ²/3 on contrasts. Thus E[w_j π_i]=δ_ji and E w_j²≤3/κ². For a count score B bounded by one, using the same rows regardless of Y on that trial, E[w_j B]=E[B | J=j]. This identity also holds given past history. In particular it holds when the score for the two unwanted settings depends arbitrarily on the initial memory, subject to the conditional independence above.

Split shots among the finite lists of [TNR3–4](../phase-989-transient-null-rows/FINAL-MEMO.md), as though targeting each pole separately. Record all shots, weighting each raw moment for intended j by w_j. At J=j the corresponding derivative row cancels the initial mode exactly. Linear averaging before any nonlinear operation gives the correct mean and martingale standard error O(1/(κ√N)) per bounded raw moment. Apply the same rule to blanks if needed. Only noise pays the interpolation cost Δ^(−2); the ideal residual remains quadratic with the same leading coefficient. With the reference order set by M, TNR4 now gives the claimed rate when M grows polynomially. For subpolynomial M bounded loss suffices for the exponent. No inversion of the sign of a rare report is assumed.

## NPR3 · PROVED · A response invisible in the unlabelled average

Use a stationary full-line realization and put m=ceil(6 log N/log log N). Write T_r(z)=(r−z)/(r+z), with complex frequency variable z=iω. Fix L=r_0. Choose W in (r_1,r_2) such that

    Σ_j T_(r_j)(L) T_(r_j)(W)=0.

At the left endpoint the sum is positive and at the right it is negative. The first term always vanishes. Thus the three products t_j have zero mean and magnitudes at most const Δ². This cancellation pertains to the full count laws of the signed alternatives below, not just one prescribed score.

Use the rational wave representatives of CGL4 with denominator Q(z)=∏(r_j+z). Their source waves approximate exp(Lt), exp(Wt); each transmitted wave acquires the respective multiplier to error O(N^(−5)) in aperture norm, including the derivative in the evaluation point. Their band norms and derivative norms cost exp(O(m))=N^o(1). These statements follow from matching the degree m exponential expansion by evaluation on polynomial numerators of degree m+3, with bounded inverse denominator on [1,2]. Form the symmetric cross block for occupation or i times the cross difference divided by W−L for imaginary coherence. In the latter expression write the difference using the divided derivative before bounding norms, as in CGL4. The resulting signed covariance C has nonzero target pairing bounded away from zero at the source and setting-j local kernel

    t_j K + O(N^(−5)) in trace norm,

where K is the respective K₊ or K₋ from CGL4 with U=W. The imaginary kernel has zero real diagonals. All pole-uniform constants are independent of spacing. Define t(Y)=Σ π_j t_j. Then E t(Y)²=κ²||t||²/3 ≤ const κ² Δ^4.

## NPR4 · PROVED · A common sea residual, not just three small errors

The pair correction for the spectral converse needs the same residual at every pole so that the signed mean still cancels. Here is a separate construction. On a subsequence put t₀=lim log(1+M)/(2 log N)>0. For p>1 take l=ceil(t₀ log N/log log N), W_c=(6 log N/c)^(1/p), B_c=(2+W_c)^l. Use l+1 equally spaced frequency nodes ξ_i in [1,3]. Integrate the scalar degree-l interpolation weights for evaluation at −x against h(x) dx on [0,W_c], giving real weights b_i. The sum of absolute weights is ≤B_c exp(O(l)) times max(1,W_c): each numerator product is ≤(3+W_c)^l, each denominator is (2/l)^l i!(l−i)!, and the binomial sum and factorial bound absorb the rest.

For each node take a band representative f_i evaluating at z=iξ_i on the same rational functions as in NPR3, this time normalized for the plane wave e_ξ(t)=exp(iξt)/√(2π). Evaluation there is uniformly bounded by exp(O(m)) since the denominator has no zeros on those points. At each physical setting the output is e_ξ times a unit-modulus number up to O(N^(−5)). Therefore S=Σ b_i |f_i〉〈f_i| costs B_c N^o(1) in trace norm and yields, at every pole, the *same* local matrix A_l=Σ b_i |e_ξ_i〉〈e_ξ_i| up to O(N^(−4)). S is signed and used only inside a perturbation.

Writing A for the actual blank covariance, ||A−A_l||₁≤ B_c N^o(1)/l! + O(N^(−3)). Indeed the rank-one kernel as a function of real frequency has trace-norm derivatives of order k bounded by 1/(2π): expand the commutator with time multiplication of norm 1/2 repeatedly. Taylor approximation about zero through degree l has remainder bounded by |ξ|^(l+1)/(2π(l+1)!). Interpolation cancels the polynomial exactly. Apply the error at negative arguments and at the bounded positive nodes separately with the weight sum above, then bound the tail by the integrated occupancy. No diagonalization of an unknown source is required.

## NPR5 · PROVED · Adaptive converse

First take occupation, or either target if t₀=0 or the profile has p≤1. Here t₀ is defined by subsequence as above, allowing zero. Use just signed C in the one-particle sector, with vacuum trace correction. At setting j each cell variation equals t_j times a common coefficient plus O(N^(−5)), since the blank is invariant, the pair response is linear in the covariance, and there is no excitation pair block. The coefficient has magnitude ≤N^o(1)√q for the corresponding blank cell probability q. Explicitly the single terms obey the real-row amplitude estimate of PSR4 for evaluation on [1,2] and its first derivative. For the double term use the mixed products of the same two wedge evaluations bounded by N^o(1) times the blank determinant, up to a factorial remainder. Single-only probabilities dominate half the singles, and the blank no-click probability has a positive floor by compactness as in PSR4. Additive factorial remainders here and below can be included in O(N^(−4)).

Scale by ρ=N^(−t₀−ε) for any fixed ε>0, split and vacuum-pad as in CGL5. At fixed Y and history the same row choice applies to every latent J. Thus the conditional cell difference is bounded by ρ |t(Y)| N^o(1)√q + O(N^(−4)). Each probability dominates q/2. Squaring the square-root difference costs at most const times the squared leading coefficient without q, plus O(N^(−4)), by the two-case division of PSR4. Averaging over Y yields squared Hellinger cost ≤N^o(1)ρ²κ²Δ^4 + O(N^(−4)) uniformly per use.

For imaginary coherence with p>1 and t₀>0, use NPR4 and add signed pair block −L_S(C), correcting the one-particle reduction and vacuum trace as in FSR4. Scale by ρ=N^(−ε)/B_c. The total trace cost before scaling is B_c N^o(1). At each setting the pair variation before scaling equals t_j L_(A−A_l)(K) plus O(N^(−3)), by exterior-square polarization. Singles vanish to the same precision. The mixed term is bounded by N^o(1) B_c √d / l! plus O(N^(−3)), with d the blank determinant: K is imaginary antisymmetric, so only its off-diagonal entry enters and the two-variable wedge estimate with a divided derivative in CGL5 applies. Every blank cell dominates d. Conditional mixing thus gives squared Hellinger cost ≤N^(−2ε+o(1))κ²Δ^4/(l!)² + O(N^(−3)) per trial.

In both cases N times the bound vanishes. Reports have identical marginals, and pilot or blank trials carry no source difference. Conditional affinity tensorization therefore covers adaptive selection even with the current report before readout. The common-part risk bound gives at least a constant times ρ. Let ε decrease to zero and apply the argument on every convergent subsequence. This proves NPR1. If κ=0 one can omit pair correction entirely and scale the first construction by exp(−C m) to obtain a lower bound exp(−O(m)); the common response then cancels exactly up to the factorial remainder.

## NPR6 · Interpretation and limits

With a genuine label revealed with probability f and an explicit erasure otherwise, κ²=f. With probability f of a genuine label and otherwise an independent uniform replacement, with no replacement flag, κ²=f². The second statement uses the posterior f times the reported vertex plus (1−f)u. At full hiding the loss of a polynomial guarantee holds even for stationary filter states, not just adversarial transients. No finite absolute error or constant inconsistency claim follows from exponent zero. The channel is calibrated and independent of the quantum system conditional on the realized pole. Setting-dependent corruption or a noisy channel that must itself be learned requires a new analysis. Priority and independent proof review pending.

## NPR7 · NUMERICAL · Finite controls

[Exact checks](checks/report.py) and [receipt](experiments/report.txt) cover three rational report fractions and bracket the unlabelled zero for unit span by 80 bisections. They do not verify the asymptotic proof.
