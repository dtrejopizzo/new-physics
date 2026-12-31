# Irreducibility and essential labels at fixed Fisher budgets
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SA1856B–C](../phase-1856-star-allocation/ALLOCATION.md), [matrix coordinates](../phase-1860-tilted-columns/TILT.md), [ED1868B](../phase-1868-extra-directions/LAW.md).

## AC1869A · PROVED · Bottom compression
For unrestricted quadratic reports in a finite diagonal star write P>0 for the common block and Q_j>0 for bottom blocks before joint normalization. Let A_j be bottom score columns, so ω_j=A_j A_j*, M=Σ Tr ω_j and U=T−M=Σ Tr P A_j Q_j⁻¹ A_j*. Any such data give a local star by the symmetrized velocity construction TC1860A. For invertible allocations E in SA1856B (2), substituting X times the normalized bottom square root as trial H gives loss infimum over E,H of

    Σ [ ||H_j−A_j||₂² + Tr P (H_j−A_j) Q_j⁻¹ (H_j−A_j)*
        + Tr (E_j⁻¹−I) H_j H_j* ].

Here the norm is Hilbert–Schmidt. The factor normalizing all densities cancels in the middle term. Use this expression also as a rectangular auxiliary optimization. For N common rows and at least N bottom columns take an isometry V_j from N coordinates into the columns whose range contains ran A_j*. Replace A_j by A_j V_j and Q_j by (V_j* Q_j⁻¹ V_j)⁻¹. This keeps ω_j and every contribution to U exactly. The square problem is the restriction H_j=K_j V_j* of the displayed optimization, so loss cannot decrease. In particular there is no need to assume that the row support reduces Q_j.

For concatenated columns with weights √(1−δ), √δ and block diagonal bottom densities, splitting H with the same weights gives the convex combination of the two costs at common E. Its infimum is at least the convex combination of separate infima. Compression therefore realizes at least that much loss in a square model when the two components use the same P.

## AC1869B · PROVED · Balanced essential labels
Fix d≥2, m=M−L>0, 0<L<(d−1)m and T>M. Put x=√(L/((d−1)m)). Start with any finite matrix star of loss C at these budgets. There are finite faithful stars at exactly these budgets, for every 0<δ<1 except possibly finitely many, with

    loss ≥ (1−δ)C+δL,
    success lost by forbidding any h labels ≥ δ(1−x) h m/d,   1≤h<d.

The success is unnormalized bottom classifier mass. Each direction has mass M/d, separate gain T/d and correct mass m/d. The unique optimal classifier is projective with equal nonzero ranks. All score densities are invertible and their common commutant is scalar.

First dilate an optimal classifier p_j using the isometry ξ ↦ (√p_j ξ)_j. Embed P on its range, add a positive scalar on the complement, pad bottom blocks by identities and scores by zeros. The coordinate projections now achieve m, optimal by compression. The loss stays C. In A, compress H to old rows and columns and E to old rows. The term Tr E⁻¹HH* cannot increase since minimizing the inverse quadratic over discarded rows gives the compressed inverse quadratic by the Schur complement. The remaining linear score, constant and P,Q terms after expansion cannot increase the cost under compression (the linear and constant terms stay fixed). Conversely extend old allocations uniformly on unused rows with zero trials. This argument uses the quadratic expression independently of state normalization.

Take a direct sum over all permutations of the labels, scaling scores by the inverse square root of the number of permutations. Keep block diagonal P,Q. The classifier e_j is the permuted direct sum. Compression onto flags proves optimality. Loss is unchanged by the same quadratic compression argument applied to each diagonal block, dropping off-diagonal P,Q costs, with direct sums for the converse. This gives equal masses, gains and correct masses as claimed.

On these same rows choose Y>0 with Tr e_j Y=m/d. Choose each diagonal block with simple positive spectrum and choose all entries between distinct blocks nonzero in their eigenbases, sufficiently small for positivity. Set B_j=xI+(1−x)e_j and τ_j=B_j Y B_j. Each has trace M/d. For J=Σ e_j Y e_j a dual upper bound on success is Γ=xY+(1−x)J, of trace m. Indeed for q_j=I−e_j,

    Γ−τ_j=(1−x) q_j (xY+J) q_j.

Hence e_j attains m. For any classifier b_j the deficit is at least (1−x)Σ_i Tr e_i Y e_i (I−b_i) by dropping the positive Y term. This proves the deletion estimate for the seed and uniqueness, since zero deficit forces b_i to be identity on e_i and zero on every other sector. Use score columns √τ_j with a scalar bottom Q_j chosen so Tr P τ_j / Q_j equals U/d (division here by the scalar). Thus the same P works. Seed loss is at least L by SA1856C.

Mix the balanced model and seed by A and compress. The classifier densities are exactly (1−δ)ω_j+δτ_j, with ω now denoting the balanced data. Both components optimize at e and neither can outperform it. Thus uniqueness, exact budgets and the deletion estimate follow. Any unitary commuting with every mixed density preserves the unique optimizer, hence commutes with e. At δ=1 such a unitary therefore commutes with Y by undoing B_j. Simple diagonal blocks and nonzero connecting entries force a single phase. The joint commutator map on traceless matrices at δ=1 is injective (a nonscalar commutant would contain a nonscalar unitary). A full rank minor is a nonzero polynomial in δ. Outside its finite root set the mixed densities likewise generate the full matrix algebra.

## AC1869C · PROVED · Consequences and limits
Sending δ to zero proves equality of finite matrix suprema with and without all the structural restrictions in B, with no prescribed uniform deletion margin. At fixed positive slack the deletion price can be kept uniform. For example in ED1868B let G=m[1−t²/(t+2x)]>0. Take an approximant with C>L+U+G/2. For generic δ between G/[4(2U+G)] and G/[2(2U+G)] the new loss exceeds L+U+G/4. Deleting one label costs at least (1−x)mG/[4d(2U+G)]. Thus the separation survives with no exact classical block decomposition of the score ensemble. For d≥3 no optimal decision can use just two labels.

The qualifier about the commutant is exact. Small perturbations may still hide almost reducing flags. Label deletion concerns classification, not the independent removal of a Fisher tangent. This does not prove harmonic sharpness for d≥3, finite approximation of arbitrary factors, or physical realizability.
