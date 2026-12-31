# CLOSED · Scalar phase readout with overlapping Fourier labels

## Record check

[883](../phase-883-multiphase-energy-frontier/FINAL-MEMO.md) MPVF5 shows why a fixed lift fails. Optimize over the actual limiting lift and restrict the tests instead. See [search](bibliography/).

## AHMC1 · PROVED · Outer test without concentration of hidden observables

Use exactly MPVF1's synchronized positive compact kinetic packets, finite D, independent Haar phases per copy, deferred energy-invariant collective measurement and asymptotic TV factorization of the reported errors. Take distinct increasing integer scalar marks m, allowing repeated differences. After the ideal angle report add independent identically distributed symmetric circular noise with known cosine coefficients a_g, independent of everything else. Require TV factorization only AFTER this channel.

There exists a real PSD R with diagonal r satisfying the MPVF1 inequality for all skew K with upper entries k_g constant on each gap g=m_k−m_j and zero when a_g=0. Observed mean cosines are a_g times the sum of R_jk over the gap. Indeed take a convergent subsequence of real parts of averaged virtual marginals as in MPVF2. Distinct marks suffice for the product diagonal. Replace F by its convolution in T and take f=sum 2k_g sin(g e)/a_g over visible gaps so T(f)=Y=iK. The canonical Fourier rule gives the claimed sums.

Unlike MPVF2 the average of B=T(f²)−Y² need not concentrate. Center f and Y by the same local means. Write U=exp(itY_N) for the centered normalized sum as in MPVF2 and Bbar for the site average. The same contraction telescoping gives the classical centered characteristic function

    χ_N(t)=〈U exp(−t² Bbar/2)〉+O_t(N^−1/2).

Indeed the single-site expansions agree through second order, with B unchanged by centering. Pass to a subsequence where the average classical local variance tends to W. Product Taylor expansion and TV imply χ_N(t)→exp(−Wt²/2). Since Bbar is uniformly bounded positive, limsup (1−Re〈U〉)=O(t²) near zero. Thus replacing 〈U Bbar〉 by 〈Bbar〉 costs O(|t|) in limsup by state Cauchy–Schwarz. Expanding only the bounded damping factor now gives

    limsup_N (1−Re〈U〉) ≤ t² tr(R K Kᵀ)/2 + O(|t|³),

because subtracting the average B expectation from the classical variance leaves the average local quantum variance, bounded by the average second moment. This order of limits avoids assuming convergence of unbounded fluctuation moments. As 1−|〈U〉|² ≤ 2(1−Re〈U〉), the commutator argument and diagonal optimization of MPVF2 apply verbatim. The test is existential in a common R for all K since the marginal subsequence suffices and one can extract W separately for each K without changing R.

## AHMC2 · PROVED · Sharp disjoint transition law

Take uniform r=1/D. Suppose the L>0 edges of gap g have pairwise disjoint endpoints and identical signed threshold difference δ. Other gaps are unrestricted. The largest absolute average observed g cosine in the asymptotic closure is

    |a_g| sqrt[(2L/D)/(δ²/v + 2D/L)].

For zero transmission this follows immediately. Otherwise set k_g=1 only. Then K Kᵀ projects onto the endpoints, b=δ S for the sum S of edge entries, and the diagonal penalty is 2D times their sum of squares, at least 2D S²/L. This proves necessity.

Set all those entries equal to x=S/L and all others off diagonal to zero. The bound gives |x|≤1/D, hence positivity. For arbitrary skew tests, split into within-block and between-block parts for these pairs and remaining singletons. The latter contribute only a nonnegative separate squared norm to tr(R K Kᵀ) by block diagonality and do not enter b or d. For within-pair entries z the inequality becomes

    δ² x² (sum z)²/v ≤ (2/D−2D x²) sum z²,

exactly the stated constraint by Cauchy–Schwarz with constant z. MPVF3 supplies the inner construction: its normalized seed uses only distinct string characters for POVM normalization, so conjugate by scalar marks directly. The virtual product comparison gives product angle errors with the summed harmonics and TV convergence by contraction, preserved by independent noise. Either sign is available. This prices angular blur only, not hardware slew.

For m=0,...,D−1 and thresholds Δ m, every g≥ceil(D/2) below D qualifies with L=D−g and δ=Δg. For D=4, g=2 and v=Δ²>0 the ideal contrast is 1/√8. At infinite variance the limit is L/D before noise. For fixed nonzero δ it tends to zero as v decreases to zero. These are limits of the formula, with packet bands allowed to vary.

## OPEN

For lower gaps a shared vertex creates cross terms in K Kᵀ and cancellations in d. The general outer test may be loose. Joint optimization, physical time resolution, finite shot cost and priority remain open. No pillar closes.
