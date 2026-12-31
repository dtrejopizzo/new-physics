# CLOSED · A balanced plane test before either partner is opened

## Record check

[Design](DESIGN.md), [search](bibliography/), [certificate](checks/plane.py), [receipt](experiments/plane.txt). Reopen [1055](../phase-1055-collective-hole-bound/FINAL-MEMO.md) route 2. The symmetric-first theorem still holds. Here a pair can finish without opening either partner. Filter and rank chosen during analysis. Priority OPEN.

## PFS1056A · PROVED · Two orthogonal silent events

Use the balanced, known-midpoint signed path of [1053](../phase-1053-adaptive-pair-compression/FINAL-MEMO.md). First use the projected product reference at zero with 0<d<1. In the notation of [1054](../phase-1054-optimal-silent-skip/FINAL-MEMO.md) each label has m=(√3 c+b)/2, c occupied with probability d and b empty. Let P denote support and use the full second-quantized score L of CHB1055A, with norm at most two on the pair (two one-body positive eigenvalues √3/2 and their negatives).

For one label with positive sign the local score sends c to i√3 b/2 and vanishes on the other occupied orbital f. Thus on support

    n(m) L_local P = (i/2) n(m) P.

Indeed n(m) projects the one-particle c,b sector onto m, and the independent f factor is untouched. The opposite label has the opposite sign. The projection B₀=n(m₊)n(m₋) is also n(m_S)n(m_D) by invariance of double occupancy under the symmetric/antisymmetric rotation. Consequently B₀ L P=0. It requires only plane access. Its probability p₀=(3d/4)² is phase independent because both memory occupations are invariant.

With just the symmetric partner added define

    B₁ = n(c_S) (I−n(b_S)) (I−n(m_D)).

The three factors commute. This projection is orthogonal to B₀ by the D factor. On support L replaces c_S by b_D or c_D by b_S. The first two factors thus kill L P even before applying the last factor. The nominal probability p₁=d(1−3d/4) follows from independence in the rotated basis. No antisymmetric partner is needed to evaluate m_D.

## PFS1056B · PROVED · Continuing score and asymptotic cost

Choose 0<e<1. First use the binary filter with skip Kraus √(1−e) B₀ and continuing Kraus I−(1−√e)B₀. Only on continuation open the symmetric partner and apply the same filter with B₁. Open the antisymmetric partner only on the second continuation. Orthogonality makes the two skip effects (1−e)B_i and the net continuing Kraus

    K=I−(1−√e)(B₀+B₁).

This is a sequential implementation, not an advance test of a hidden partner. Report zero for either skip. Otherwise measure the self-adjoint charge-preserving observable A=K⁻¹ L K⁻¹. Since K L P=L P, the first moment operator is KAK=L and the second is KA²K=L K⁻² L, with support expectation equal to that of L². Equivalently A K P=K L P, so the spectral outcomes obey score equality as in OSS1054A. The nominal information is exactly 3d/2 per pair before capping. Invertibility is essential. No endpoint filter e=0 is used.

At zero the mean number of grants per pair is 2−(1−e)(2p₀+p₁). For d=4/5 the saving coefficient is 26/25. Thus any fixed fraction above 12/25 of N=2n directions suffices for vanishing absolute projected deficit. Choose e fixed so the mean lies strictly below the cap per pair. Bounded independent costs in [0,2] have exponentially small overflow probability by applying the centered exponential argument of APC1053C to costs divided by two (tilted variance at most 1/4). Execute first filters, then check whether all required first grants fit before opening them, and likewise for the second grants. Abort if necessary. This is a coarsening of the uncapped tree only on overflow. Its lost nominal information is at most (2n/e)² times overflow probability by the spectral norm bound. The polynomial factor is harmless for fixed e.

Combining with CHB1055B brackets the unrestricted asymptotic infimum for vanishing absolute deficit between 20 and 48 percent. No fixed finite cap below N gives exact equality. The improvement over the symmetric-first infimum uses the changed timing, not any change in d.

## PFS1056C · PROVED · Strict finite comparison on the thermal stream

Return to the actual [1052](../phase-1052-mixed-bank-frontier/FINAL-MEMO.md) comparison with n=50000, Gaussian scale h=0.005 truncated at ±0.1 rad, e=1/25 and hard rank 53000 for both classes. The second projection is real. Its unweighted probability is even and changes by at most 2t² because the pair generator has norm one. Hence the projected mean grant cost stays below the cap per pair by at least 49/1250 on the whole prior support. Conditional on t the pair costs are independent, so overflow probability is at most exp(−n(49/1250)²/2)<10^−14.

For the uncapped sum the first moment operator per pair has norm at most two and is imaginary. Its third derivative in expectation is bounded by 16. The second moment operator is real with norm at most 4/e, hence second derivative bounded by 16/e. The variance bound uses the moment operator, not the square of the largest possible outcome. Thus the summed mean differs from Jt by at most (16n/6)|t|³ and its variance is at most J+(8n/e)t² with J=60000. Divide by J+40000 and clip to the prior interval. Use zero on abort. The check integrates the MBF1052B bounds and adds 1600h² times the overflow probability. The fresh projected information ceiling is 363600/7. Transfer each risk through the RCF1051D whole-input distance 10^−30 without a thermal independence assumption.

In rad² the stored risk is below 0.000010033001 and every admissible mixed fresh risk is above 0.000010876320, more than seven percent reduction. The receipt reports the saving coefficient, uniform margin, fresh information and outward risk bounds in trillionths. This result assumes coherent storage, ideal filters, known midpoint and the specified prior. It neither prices actuator bandwidth nor rules out a more efficient collective tree. Next determine whether more general plane outcomes can improve on the balanced double skip.
