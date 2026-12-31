# CLOSED · Relative reconstruction without a link phase
## Record check
[Screen](bibliography/). Reopen [1612 D](../phase-1612-causal-standard/FINAL-MEMO.md) by removing the pilot and changing the estimand. Ray strength, clipping and comparisons are post-design. A trace-only control bound gave inconclusive Fisher ratios near .99 and .98. A separate directional bound matters. Priority OPEN.

## RP1613A · PROVED · Identifiable algebra
Use 50000 pairs of fresh independent copies of the same two-disk state z in [1602 A](../phase-1602-pooled-loading/FINAL-MEMO.md), with the causal channels of 1612 and the two Bell error boxes of [1611 B](../phase-1611-coherent-standard/FINAL-MEMO.md). No standard, loop or external phase data. Within a pair both first rails acquire the same unknown angle. It may change arbitrarily between pairs, fixed before private settings. Keep known stationary response coefficients apart from this phase. Grant the separable competitor arbitrary adaptive choices of signal dot loads and output POVMs under 1610 A, with classical feedback even within pairs, but no coherent storage between copies. Both use the same pair grouping. Distinguish statistical identifiability from physical access to the source before capture.

The maximal common phase invariant is X=zz*, since equality of nonzero outer products determines a vector up to one unit scalar, and zero is unique. It consists of the two squared magnitudes and the complex relative product, with determinant zero. It is a three-real-dimensional target away from zero; at a vanishing component no relative angle is defined. These are genuine two-copy observables: with B_j four times the matrix unit reading coherence z_j, B_j⊗B_k* has expectation X_jk and is invariant under simultaneous rotations. Its real and imaginary Hermitian parts need not commute. We reconstruct their expectations from classical records.

First work with the vacuum replacement of 1612 C. At fixed history a single signal record has probability density p₀(1+Re u* z) in aligned coordinates, where u in complex dimension two packs the four real central score components. This follows from affinity and p₀ is the central law, including settings. Positivity on the product disks implies |u₁|+|u₂|≤1. The same representation holds for the second conditional record with score v. Under an independent uniform common phase per pair the conditional pair likelihood relative to its central law is exactly

    1 + Re(u* X v)/2.

This remains true with within-pair feedback by multiplying conditional likelihoods before integrating. Uniform random nuisance is an admissible adverse phase law. Equivalently the Bell procedure privately adds one of four equally spaced common phase shifts to the first-side source on each pair and discards the shift. This cancels harmonics one and two for every external angle. It requires controllable relative increments only, independent of the unknown origin. On the physical thermal line the unknown constant propagation per slot also multiplies its bath mode. The gauge claim below uses the uniform phase experiment or the vacuum comparison; tiny cross-slot bath correlations are not assumed identically zero.

For the independent randomized Bell settings each score has central real covariance (G/4)I₄ by uniform coordinate choices and sign cancellation, G=Σ(C²+E²)/q in actual row notation of 1611. In particular at aligned input w, E u=(G/4)w. The Hermitian part of 16 u v*/G² is an unbiased estimator of X under vacuum replacement, by conditional independence before phase averaging. This proves global reconstruction on the quotient. For exact injectivity even on the thermal line, take a single pair marginal in the nonadaptive Bell design. The two first-rail bath modes are jointly gauge invariant under a common phase since their line conserves number and is independent of the other lines. Thus a common propagation phase on the bath drops out of this marginal. The private four-phase average leaves an affine map of X: the product source has degree two, and only constant and conjugate cross terms survive. No pair factorization is needed. Apply the same vacuum estimator and denote its physical expectation by M(X), using known physical coefficients. It is affine and independent of the other pairs by locality and nonselective tracing. At any physical X its distance from X in Frobenius norm is at most δ=32ε/G² by the 1612 trace comparison and ||u||,||v||≤1. Here ε=2·10^−9 and G>.008, so δ≤.001. For every unit rank-one projector P, both zero and P are admissible, hence the linear part differs from identity on P by at most 2δ. Spectral decomposition and Cauchy–Schwarz bound the operator error on the entire Hermitian space by 2√2δ<1. Therefore the affine map is invertible if the bath response is known. This identifies the quotient exactly in the pair marginal, without asserting independence of the full stream. In the uniformly randomized nuisance experiment, absolute rotations of z are indistinguishable by the same common input symmetry in vacuum. The maximal invariant here refers to the common rotation action and the twirled pair protocol.

If each copy has an independent fresh uniform angle instead, the averaged incident density is the central density even for a joint readout. This statement presumes the angle acts on the source alone before a common channel. For physical propagation of both source and bath the vacuum comparison gives approximate blindness within its trace tolerance. Absolute phases are not recovered.

## RP1613B · PROVED · A directional separable obstruction
Test all physical rays X=τww*, ||w||=1. The one-sided parameter at zero is τ, squared norm of z. The pair score is h=Re[(u*w)(w*v)]/2. For independent Bell records its second moment is G²/32 in every direction by isotropy. In detail, each complex projection has equal real and imaginary variances G/4 and zero cross covariance.

For separable signals write S for the [1603 C](../phase-1603-coherent-loading/FINAL-MEMO.md) trace ceiling and D for a ceiling on the largest eigenvalue of the central real information. With its notation,

    D=max(f²,fu,2v₂)/2,

where u in this formula is the scalar transverse coefficient, not the score vector. To verify it, rotate to each pure product loading axis, revealing mixtures. The squared Frobenius norm of an incident correlation derivative in a unit disk-coordinate direction is 1/2, unchanged by local rotations. The no-flip and one-flip quadratic forms have respective operator norms f² and fu. In the two-flip subspace XX,YY form one real Gram block, XY,YX another, with no real cross terms between blocks by imaginary phases. Each positive block has diagonal v₂ twice and hence norm at most 2v₂. Flip sets are orthogonal in the symmetric logarithmic derivative form. Applying the scalar effect inequality to each direction proves D even for arbitrary joint readout within one copy.

Average w uniformly on the complex unit sphere in dimension two. For H=(uv*+vu*)/4, h=w*Hw and

    E_w h²=[(Tr H)²+Tr H²]/6
       ≤ [||u||²||v||²+3(Re u*v)²]/48.

Diagonalize H and integrate the first squared coordinate uniformly on [0,1] (the normalized independent circular Gaussian construction gives a ratio of independent exponential variables). The inequality uses Re[(u*v)²]≤(Re u*v)². Given the first outcome, the second score has trace at most S and second moment along the real first-score direction at most D. Averaging the first record gives the bound S(S+3D)/48. Conditional scores have mean zero, so this bound adds over pairs for arbitrary feedback. At the null the history law is independent of w. Hence some single ray has total information no larger than the summed bound. This is a design-before-direction minimax statement, not domination for every ray after disclosing it to the designer.

## RP1613C · PROVED · Finite bounded comparison
To avoid assuming continuity of relative entropy under trace perturbations use the following bounded variational score for two whole-record laws P (center), Q (ray):

    B(P,Q)=sup_{|f|≤10} [E_P f − E_Q(exp f−1)].

It is at most D(P||Q) by pointwise maximization at log(dP/dQ) for equivalent laws. A change of at most ε in total variation in each law changes B by at most (20+22101)ε. For ideal vacuum records use τ=.4, so |τh|≤α=.2. For any separable policy the reverse log likelihood is the sum of −log(1+τh). Under P the linear terms vanish conditionally. The series remainder gives an upper bound on the worst-direction score of

    n τ² [1/2+α/(3(1−α))] S(S+3D)/48,   n=50000.

For the Bell design, the central score distribution is sign symmetric by interchanging load signs and complementary companion labels. Thus log divergence is at least n τ² G²/64 by averaging opposite scores. Let F be the total log likelihood log(dP/dQ). Independence and the identity (1+x)⁻¹=1−x+x²/(1+x) give

    E_P exp F ≤ exp[n τ² G²/(32(1−α))] < 2.

Clipping F at +10 loses at most E_P(F−10)₊≤2 exp(−10) in the variational objective. At −10 it loses at most exp(−10) from the Q term. Thus use a combined debit 3 exp(−10). This score compares separation of all rays from the origin after the design is fixed. It is neither an identification probability nor an error bound for estimating X.

## RP1613D · NUMERICAL · Transfer and scope
The [certificate](checks/local.py) bounds G below by L²/V by weighted Cauchy–Schwarz using the nominal 1611 scores and above by direct interval sums. It bounds S,D over the same full transfer boxes. Apply 1612 C with ε=2·10^−9 to each record law, including any classical feedback. Bell randomization removes any externally fixed pair phase in the vacuum comparison. The separable upper bound uses the allowed independent random pair phase as a worst nuisance distribution. It need not bound every deterministic phase-aware design.

[Results](experiments/local.txt) give the following outward bounds for the worst-ray bounded score. Higher is better.

| Nominal transmission | Bell lower | Separable upper |
|---|---:|---:|
| .080 | .007860 | .007516 |
| .110 | .032681 | .029591 |

The ideal central information ratios exceed 1.278 and 1.303 respectively. Next bound reconstruction risk with correlated thermal slots and quantify the loss when the two phases drift apart. The current comparison presumes calibrated row coefficients and the stated common-phase promise. It does not replace the absolute-coordinate task or close any gate.
