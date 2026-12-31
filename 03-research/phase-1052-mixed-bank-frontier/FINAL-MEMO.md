# CLOSED · A fresh coherent receiver reverses the charge-filter ranking

## Record check

[Design](DESIGN.md), [search](bibliography/), [certificate](checks/mixed.py), [output](experiments/mixed.txt). Reopen [1051](../phase-1051-retrospective-charge-filter/FINAL-MEMO.md) route 2. Keep its balanced signed path, common thermal extension, loss, known midpoint and rank budget. Distinguish the filter that discards failures and overflow from arbitrary stored operations. Priority OPEN.

## MBF1052A · PROVED · Projected fresh information frontier

Use N even with equal label banks and Z the diagonal matrix of their signs. Access all planes and a k-dimensional partner subspace W with projection Q in slot coordinates. At zero rotate the slot basis simultaneously on the three mode banks so W is coordinate. In the projected product reference this leaves independent full triples on W and planes elsewhere. The phase generator on the memory bank becomes the matrix Z expressed in this basis. Compression commutes with the phase because all memory modes remain accessible.

For a number-conserving Gaussian state diagonal in orbitals with occupations a_i, a one-body generator H gives symmetric score information

    Σ_{i<j} 4 |H_ij|² (a_i−a_j)²/(a_i+a_j−2a_i a_j).

Take zero for zero denominator. Indeed in occupation basis the derivative connects only configurations exchanging i and j. The two probabilities are a_i(1−a_j) and a_j(1−a_i) times the same spectator probability. Twice the commutator derivative matrix element divided by their probability sum solves the symmetric score equation. The spectator factor cancels leaving the same fermionic exchange sign, hence a second-quantized one-body score with entries bounded by 2|H_ij|. Summing squared score expectations gives the formula including singular support. Measurement of its spectral projections attains the local information by the score equation, and Cauchy–Schwarz gives the upper bound for every record.

Write P=2/7 and T=3/5 for a plane and triple. In a triple the memory weights on occupations 4/5 and 0 are 3/4 and 1/4. In a plane the weights on 4/5 and 2/5 are both 1/2. Diagonalize the two within-bank compressions of Z by separate rotations inside W and its complement. A cross entry of unit modulus contributes

    C = (3/8)·4(2/5)²/(14/25) + (1/8)·4(4/5+2/5) = 36/35.

Writing s for the squared Hilbert–Schmidt norm of QZ(I−Q), the two diagonal blocks have squared norms k−s and N−k−s by Z²=I. Thus

    J(W)= kT+(N−k)P + s/7,     s ≤ min(k,N−k).

The bound follows from rank and contraction. Attain it by pairing min(k,N−k) opposite labels and granting the symmetric partner direction in each pair. Grant every remaining partner when k>N/2 and none otherwise. Each symmetric vector maps to the orthogonal antisymmetric vector under Z. Equality requires and suffices that the smaller side map entirely into the other under Z, by equality of the squared singular values to one. The information is independent of t by unitary transport, although its attaining score measurement can depend on the nominal phase.

This is also the projected optimum over [1050](../phase-1050-adaptive-partner-access/FINAL-MEMO.md) fresh feedback trees. Sum block information as in APA1050B using each actual granted marginal. On each path the sum of the minima is at most the minimum of the sums, and the envelope increases on both sides of half rank. A single balanced block attains it. This does not optimize retrospective access.

## MBF1052B · PROVED · A strict three-way comparison on the actual stream

Use N=100000 and k=93600. Estimate t by unrestricted squared loss for the centered normal prior of scale h truncated to ±20h. Clip to that interval. Compare the following projected information bounds:

* Fresh within labels, J₀=405920/7 by 1051.
* The 1051 filter keeping the first k successful triples and only the flags otherwise, J₁=524000/9 as upper bound. Its flag law is independent of phase and each retained triple has information (131/225)/(117/125) by unitary transport. Conditioning on flags permits even collective decoding of these retained triples. Mean information is at least J₁−39(131/225)/(117/125).
* The mixed fresh construction, J₂=412320/7 with 6400 paired cells and 87200 single triples.

For any record with information bounded by J in prior mean, write v=h². Integration by parts against the joint density gives the expectation of (estimate minus t) times joint score equal to one plus the endpoint term. The absolute boundary contribution is at most 80 exp(−200), since each density endpoint is below exp(−200)/h and the error is at most 40h. As 80 exp(−200)<40·10^−80, the expectation is at least 1−40·10^−80. Joint score variance is at most J+1/v by centering the conditional score. Cauchy–Schwarz gives the lower risk used in the check. For arbitrary quantum readout it suffices to bin the clipped estimate and pass to the limit by uniform approximation.

For upper bounds use A the sum of local zero-phase score outcomes and estimate by clipping bA with b=1/(J+1/v). Condition on all flags for the filter. The cells are independent and their total score variance at zero is j≤J with mean at least the corresponding minimum above. Single-cell score norm is at most one by 1051. For a mixed pair the generator has one-body squared Hilbert–Schmidt norm two, so the one-body score has squared norm at most eight in that metric. Its trace is zero and the accessible space has five orbitals. The second-quantized norm is half the sum of absolute eigenvalues, at most √40/2<4.

With r singles and u pairs set L=(r+32u)/6 and V=(r+64u)/2, using N singles as an upper bound for the filter. Each local mean is odd in t because in the real source basis (rephasing the partner) conjugation reverses phase and negates the imaginary score. Second moments are even. The generator diameters are one and two, so iterated commutators give

    |E_t A−jt| ≤ L |t|³,     Var_t A ≤ j+V t².

Here moments are conditional on flags. Use the local second moments to upper bound the sum of variances. Integration by parts gives prior second moment at least v(1−40·10^−80) and even moments of orders two, four and six bounded above by v, 3v² and 15v³. Consequently

    E[t A] ≥ E[j] v(1−40·10^−80) − 3 L v²,
    E[A²] ≤ J + Vv + J²v + 6JL v² + 15L² v³.

Substitute into v−2b E[t A]+b² E[A²]. Clipping cannot increase risk. Transfer each upper and lower certificate by 1600v·10^−30 using RCF1051D on the entire thermal input, without a Fisher continuity assumption.

At h=0.005 radians the filter beats every fresh within-label strategy by more than 10^−8 rad², while the mixed fresh receiver beats even optimal decoding of the specified filter by more than 6·10^−8 rad². Both orderings also hold at the original Gaussian scale 2·10^−10 with gaps above 10^−37 rad². The receipt lists h, the three information bounds and both lower gaps scaled by 10^40 and rounded down.

## Scope

The timing advantage is sensitive to the allowed coherent mixing. A stored receiver free to skip the filter can always copy the fresh construction. The unresolved comparison is optimized stored versus optimized fresh with mixed directions. No calibration of the midpoint, broadband hardware synthesis, or novelty claim follows.
