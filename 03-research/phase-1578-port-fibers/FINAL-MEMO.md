# CLOSED · When the bath can impersonate the source
## Record check
[Screen](bibliography/). DERIVED. Reopen [1577](../phase-1577-finite-split/FINAL-MEMO.md) for the full paired count law. No side record discloses the bath. Keep the ideal calibrated companion, common independent detection efficiency η>0, no dark counts, and known relative axes. Fix positive t,b with s=t+b≤1. Use fresh independent source and bath per slot. The bath word W has arbitrary fixed diagonal probabilities q on the six pairs. The source diagonal J is j₁₂=j₃₄=1/4 and jᵢₖ=1/8 otherwise, with complementary coherence z/4 as in [1553](../phase-1553-bath-pattern/FINAL-MEMO.md). This is a population identifiability theorem. It does not presume the earlier narrow transmission box. The moment order, asymmetric example and intervention are post-design.

## PF1578A · PROVED · Recovering the unordered port
Let Y_i count detected electrons in output pair i (signal and companion after balanced mixing). Put M=Σ E Y_i /2 and Q=Σ Pr(Y_i=2). Before loss the signal bits have conditional independent probabilities p_i=t J_i+b W_i where J_i,W_i denote occupation indicators. The companion diagonal is independently 12 or 34 with equal probability. Pair totals are diagonal before mixing, so coherence contributes nothing. Hence M=η(1+s), Q=η²s. The two roots of X²−MX+Q are η and ηs. Take the larger for η, including at equality. This is not a uniformly well-conditioned inversion near s=1.

Independent binomial thinning scales joint falling-factorial moments by η to the total order. In particular distinct-index moments of Y divided by that power are the mixed moments of signal plus companion occupations. Expand the product and subtract all terms involving at least one companion bit, recursively in increasing order, since the companion law is known. This gives every multilinear moment of p (and the complete diagonal signal law by inclusion-exclusion). Let μ_i=E p_i and m_ik=E p_i p_k. Then

    Σ_{i<k} m_ik = s²+tb.

Indeed Σ p_i=2s and E Σ p_i²=2t²+2b²+2tb because E|J∩W|=1. Thus the unordered pair {t,b} is known. For either labelling set w_i=(μ_i−t/2)/b and recover

    q_ik = [m_ik − t² j_ik − tb(w_i+w_k)/2]/b².

The signed product along each axis has expectation η⁴t² z_axis/4 by [1573 A](../phase-1573-loss-sufficiency/FINAL-MEMO.md); its thinning proof is independent of q. Therefore each labelling gives at most one disk point. Conversely the multilinear moments and t²z determine all paired word probabilities: diagonal patterns give fair singly occupied output orientations and only the complementary four-pair coherence contributes a signed term. The same data already determine the collected four-mode signal density before the companion is applied.

## PF1578B · PROVED · Complete characterization of the ambiguity
If t=b there is no second labelling. For t≠b a distinct second solution exists exactly when all of the following hold:

* w₁=w₂ and w₃=w₄ (equal within each half, possibly different between halves).
* α=q₁₂+q₃₄=1/2.
* q'_ik=j_ik+(b/t)²(q_ik−j_ik)+b(t−b)(w_i+w_k−1)/(2t²) is nonnegative and z'=(t/b)²z lies in the disk.

Then the partner is (b,t,q',z',η). In particular a known ordering t<b or a purely split bath rules out ambiguity.

To prove necessity let l be the missing index of a triple. For any pair word the four spins 2W_i−1 have product one. Their triple product equals the missing spin. The centered source spins have zero means and zero distinct triple moments. Expanding the distinct triple moment of p_i−s/2 therefore gives

    (b³/4)(w_l−1/2) + t²b Σ_{i in triple} (w_i−1/2) E[(J_j−1/2)(J_k−1/2)],

with j,k the two remaining triple indices. Thus one must account for the mixed source covariance; retaining only the pure bath term would be incorrect. For this specific j, one same-half pair has centered covariance zero and the other two are −1/8. Writing d_i=μ_i−s/2 and l* for the partner of l in its half, the expression equals

    b² d_l/4 + t² (d_l+d_{l*})/8.

Consequently matching swapped triples requires d_l=d_{l*}, which allows a nonzero imbalance between halves.

Matching means gives w'_i=1/2+d_i/t. Matching second moments gives the displayed q' formula, whose entries sum to one and whose marginals are w' by summation. Finally all four signal sites can be occupied only when the two input pairs are complements. The fourth raw moment is t²b²(1+α)/8. The correction term in q' sums to zero over 12 and 34, hence α'=1/2+(b/t)²(α−1/2). Fourth-moment equality forces α=1/2. The steps reverse: these conditions match all moments through fourth order and the scaled coherence, proving sufficiency. The conditions permit nonuniform q even at equal half masses.

## PF1578C · NO-GO · Unlimited repetitions do not resolve the label
In pair order 12,13,14,23,24,34 take q=(1/4,1/5,1/20,1/20,1/5,1/4), t=.8, b=.1, z=1/64. Its partner has t=.1, b=.8, q'=j+(q−j)/64 and z'=1. The entire signal densities coincide, so even collective signal decoding with independent companions cannot distinguish them. Under squared disk loss the equal-prior lower bound is (63/64)²/4=3969/16384 at every sample size by completing the square. This pair is outside the ordered port promise of 1577. It is a source attribution failure, not a violation of that guarantee.

## PF1578D · PROVED · A second source setting
Interchange source rails 2 and 3 before the port on a second ensemble while keeping bath, companion and instrument fixed. Only pair totals are needed in that setting. The source site means stay 1/2 while the source joint probability at 12 changes from 1/4 to 1/8. All terms involving companion bits and bath marginals cancel. Thus

    8 [E(Y₁Y₂)original − E(Y₁Y₂)permuted] = η² t².

This positive contrast labels t without a source-free shot or knowledge of q, even on the ambiguous family. Use A to recover η,b,q and z. The contrast directly measures a second-order transfer factor using a known diagonal change of the same source. It does require a reliable input permutation and a common background, and its relative precision deteriorates for weak signals.

## PF1578E · NUMERICAL · Independent word check
The [check](checks/local.py) generates all 256 outcomes directly using the occupancy mixture and independent thinning. At η=.9 it verifies the collision exactly and finds distinct intervention contrasts .5184 and .0081. A second example with unequal half occupancies tests the mixed third-moment correction. The control law is diagonal for this readout because the permuted source coherence no longer matches the companion charge difference. Next bound the finite cost of identifying the transfer factor, particularly under drift. Priority and all four gates OPEN.
