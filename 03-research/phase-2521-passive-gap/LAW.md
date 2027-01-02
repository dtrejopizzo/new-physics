# A strict passive loss in the eighth-order coefficient
## Correction · 2027-01-01
[PS2529A–B](../phase-2529-paid-scores/LAW.md) supersedes the weight-only tangent for the eighth-order comparison. Impose t₄=0 as well as t₂=0 by moving the interior atoms. Two A exchanges fit at eight and the additional block then has zero derivative. The coefficient and bounds are unchanged under the unknown-law model.

## Record check
[Design](DESIGN.md), [screen](bibliography/), [JA2520](../phase-2520-joint-angles/LAW.md), [SP2492](../phase-2492-shared-phase/LAW.md), [SS2512](../phase-2512-shared-standard/LAW.md).

## PG2521A · CONDITIONAL · Scope
Take the iid JA2520D example with fixed s and η tending to zero. Set nominal phases to zero, w=1/6, b=a=.99, z=b², m_j=(cos(js)+cos(2js))/2. The laws of both reference drift and rail jitter are nuisance as in JA2520B. The passive class uses one number-preserving one-body unitary on the eight rails followed by complete occupation readout, with known random setting allowed. No mixing across bundles. Compare local Fisher information per trial. All matrices act everywhere on finite spaces. Work in the occupation basis with complete even blocks in local order.

## PG2521B · PROVED · Constrained tangents
At this real density the real and imaginary Hermitian tangents are orthogonal for the score metric (complex conjugation is an isometry). Only the imaginary parts matter for the mean. Write m'_j=i t_j for those parts, t_0=0 and t_{−j}=−t_j. Gauge the jitter first moment real and denote the speed of arg(b² conjugate(a)) by q. A pure q variation is available independently: perturb the uniform part of the jitter density by a small sine of twice the phase, leaving b unchanged. Use PS2529B for t₁=−m₁, t₂=t₄=0. Together with unit mean speed this kills all derivatives below eight for any q, by the opposite exchanges. Higher sectors cost O(η⁹) above eight for each such fixed path by the same diagonal domination proof (the sine tilt has bounded relative derivative).

Conversely any sequence with total score norm squared O(η⁸) must have t₁+m₁=O(η), t₂=O(η²). Project onto the two-string cross B,C exchange with all other rails empty at six and the cross vacuum,A exchange at four. Their imaginary entries divided by η⁶ and η⁴ respectively are w²p₀⁶ z(t₁+m₁) and w²p₀⁶ |a|²t₂, with p₀ the single-rail vacuum probability tending to one. Their diagonal weights have the corresponding orders, so the perpendicular quadrature bounds force the estimates. This applies to linear combinations of scores as well.

## PG2521C · PROVED · Exact coefficient
With these constraints imposed exactly, all remaining derivatives at eight come from two specified B,C rails and species, with strings
    X = CC,   Y_j = BB A_j  (j one of the six other rails).
Indeed changing the number of A labels requires two more C labels against two B labels, exhausting eight. Without this change, two opposite C exchanges in each direction would require twelve particles. A single opposite pair and an opposite A pair cost ten. RETRACTED (2027-01-01): “Only one A exchange pair can fit.” Two fit and their derivative vanishes under the corrected constraint above. Thus other derivatives vanish. Partial strings cannot transition. The seven strings constitute a whole block since losing a differing occupied orbital kills the coherence.

Let k count signal slots in the specified pair, g_j indicate a signal rail j and d_j=k−2g_j. Divide by η⁸ and take the limit. The real block R and derivative iD with D real skew are
    R_XX=w²,  R_jj=w³,
    R_Xj=w³ z a m_{d_j},   R_jl=w⁴ |a|² · m_{2(g_j−g_l)}  (j≠l),
    D_Xj=w³ z a [(k+q)m_{d_j}+t_{d_j}],   D_jl=0.
Here the A swap factor is simply |a|². These products follow from two B,C coherences and one A coherence, or two A coherences with unchanged B labels. Other rails contribute vacuum factors tending to one. The scaled density is strictly positive on the allowed strings by the .01⁸ diagonal floor. For a block solve
    R K + K R = 2D,   K real skew,
and define F_k(q)=sum D_ij K_ij over ordered entries. This is exactly the score norm squared by tracing iD against iK. The nuisance q stays bounded in any near-minimizing sequence by the X,Y entry at k=0,g=0 (nonzero slope and positive limiting weights). Hence subsequences and continuity of these finite inverses give the lower limit from these blocks alone. Fixed feasible paths from B give the reverse bound.

Exchanging groups sends k to 2−k, d to −d and q to −2−q, negating D after permutation. The weighted sum is strictly convex in q by the nonzero slope above. Its unique minimum is at −1. Thus
    Jμ = η⁸ C(s) + o(η⁸),    C(s)=48 F_0(−1)+64 F_1(−1).
The multiplicities are four species assignments times 6,16,6 rail pairs. Positivity follows already from k=0. This finite inverse formula is for fixed s, not uniform at a collapsing arc. For the single mean objective the efficient score spectral measurement attains the local information: its centered outcome divided by Jμ has unit mean response, zero nuisance response and variance 1/Jμ by projection. This assumes nominal local design, not a free calibration procedure.

## PG2521D · NO-GO · Passive equality
Take the fixed least-leading-cost path of B with q=−1. On the eight-particle sector let R,D now include every supported string, scaled as in C. At the limit R is positive definite on that support: each allowed string is a subset of a possible incident string with a positive leading diagonal, and uniform jitter gives the same floor. Unsupported rows vanish identically. The score L=iK is zero outside the seven-string blocks by block diagonality. For any readout determinant project it to support, obtaining v. Its Fisher contribution is (v* iD v)²/(v* R v), zero at v=0. It is bounded by v* L R L v, with equality for v≠0 only if Lv is a real scalar times v, by real Cauchy and invertibility.

No such projected determinant can have a nonzero eigenvalue. Within a block a nonzero eigenvector component must involve both X and at least one Y_j. To see this, permutations within each group of remaining rails fix R and D, so K acts only on the three-dimensional space of X and the two uniform group vectors (D vanishes on the orthogonal complement and the score equation is unique). A nonzero eigenvector supported only on X is impossible by skew symmetry. One supported only on the two group vectors would have independent real and imaginary parts spanning that plane, forcing both X couplings of K to vanish. In that case the group-group equation would force the remaining skew matrix to vanish by positive definiteness, a contradiction.

If the determinant minor on X is nonzero, use its eight rows as a basis of the occupied columns' row space. For any orbital of A_j, each replacement of a single X row by that orbital produces a supported string with one partial C, one complete C and one partial A. Its diagonal is positive from the incident CC A_j with four losses. Its score is zero because it belongs to no active block. A nonzero eigenvalue forces every such minor to vanish. By row expansion the A_j row is zero, contradicting a nonzero Y_j minor. This argument uses projection only after taking minors.

The limiting eight-sector Fisher sum is continuous on the compact unitary group, including zero projections since each term is bounded by a constant times ||v||². The same bound and positive floor give joint continuity at η=0 after scaling. Completeness sums the Cauchy bounds to C(s)>0, so equality would require a nonzero eigenvalue for some output. Compactness therefore gives a strict gap uniform over settings, retained by randomization. Lower sectors vanish along the chosen path and higher ones cost O(η⁹). Minimizing over nuisance can only reduce passive information. Hence the limsup of optimal passive efficient information divided by η⁸ is strictly below C(s). This does not quantify the gap or bound arbitrary coherent multi-bundle networks.

## PG2521E · NUMERICAL · Check
[Exact arithmetic](checks/control.py) uses tan(s/2)=1/10, requiring h≥2s. It solves the full skew systems at fixed q and checks exchange symmetry and curvature. No claim of experimental feasibility or priority.
