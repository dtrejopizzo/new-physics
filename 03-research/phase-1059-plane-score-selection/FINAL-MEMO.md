# CLOSED · A selection rule for preliminary plane measurements

## Record check

[Design](DESIGN.md), [search](bibliography/), [check](checks/selection.py), [receipt](experiments/selection.txt). Reopen [1058](../phase-1058-conditional-first-direction/FINAL-MEMO.md) route 2. Distinguish permission to choose a coherent realization from a prescribed destructive instrument. The first integer check failed on unavailable int.bit_count and now counts binary digits instead. Priority OPEN.

## PSS1059A · PROVED · Exact completion criterion

Let ρ have support P in finite dimension and L be a symmetric logarithmic derivative at the nominal point. A preliminary finite POVM admits a coherent realization followed by a full pointwise Fisher readout with unrestricted later access exactly when every effect F satisfies

    P[F,L]P = 0,
    x in ran P and √F x=0 imply √F Lx=0.

Indeed refine F into final effects E with real scores l. By [1054](../phase-1054-optimal-silent-skip/FINAL-MEMO.md) equality requires √E L P=l √E P, also on null leaves. Summing P E L P gives a Hermitian compression, and the kernel condition follows from positivity. Conversely on ran(√F P) set T √F x=√F Lx for support vectors x. The kernel condition makes this well defined. The commutator condition makes the compression Hermitian. Complete to a self-adjoint block matrix by taking the adjoint of the off-diagonal block and zero on the complementary diagonal. Its spectral measurement after √F gives leaf equality by construction. When ρ,L,F preserve charge the construction is sectorwise. This concerns attainable refinements, not arbitrary implementations with unobserved loss.

## PSS1059B · PROVED · Weighted normal ordering for any finite bank

Use the projected electronic family of [1055](../phase-1055-collective-hole-bound/FINAL-MEMO.md), 0<d<1, with memory phases z_i t for real known slopes z_i. Work at zero. Use the charge-preserving plane basis of normally ordered words W_IJ with creation list I and reversed annihilation list J of equal length, no repetition within each list. The orbital list is (s_i,m_i) per cell, m_i=(s_i+u_i)/√2. This list is independent but not orthogonal. For each occurrence of m_i in either list add z_i to w_IJ. Occurrences in opposite lists add with the same sign.

    P[W_IJ,L]P = (i/2) w_IJ P W_IJ P.

To verify this use L the second quantization of the Hermitian exchange c_i to i√3 z_i b_i/2 and its adjoint, where c_i=(√2 s_i+a_i)/√3, a_i=(u_i+j′_i)/√2 and b_i=(u_i−j′_i)/√2. This is the score by the same occupied-to-empty derivative as CHB1055A with the respective multipliers. For a normal word the compression replaces every orbital by its projection onto the occupied bank span(s_i,a_i): annihilators of empty directions hit the support on the right and creators hit it on the left. The commutator is a derivation preserving normal order. Writing l for the one-body operator, [creation(f),L] is creation(−l f), and [annihilation(f),L] is annihilation(l f), antilinear in its argument. The occupied projection of l s_i vanishes, while that of l m_i is −i z_i/2 times the occupied projection of m_i. This proves the same factor for both lists.

The projected orbital list remains a basis since u_i projects to a_i/√2. Consequently the compressed words are independent: in each degree they act on the corresponding particle sector as outer products of exterior basis vectors, with higher degrees vanishing there. Induct from vacuum upwards. The word count equals the sum of squared sector dimensions, so both lists give bases of their charge-preserving algebras.

Thus every positive definite plane POVM is completable exactly when each effect uses only weight-zero words. Singular effects also need PSS1059A's kernel test. For example the binary sharp test of n(s_i) uses only zero weights, but I−n(s_i) kills the support vector s_i and does not kill Ls_i for nonzero slope. Any strictly positive binary softening by mixing with a fair coin passes both tests. Conversely n(m_i) at nonzero slope fails even after nontrivial softening. Balanced double occupation n(m₊)n(m₋) passes the linear condition at opposite slopes.

For two cells the integer check evaluates all 70 words on every equal-charge support matrix element, using unnormalized orbitals and the real action of 2L/i on support. The zero-weight dimensions are 26 for (1,−1), 6 for (1,1), and 14 for (1,−2). They count linear dimensions, not numbers of POVMs. For all strictly positive slopes the allowed words contain only s orbitals. Thus retaining a possible common-phase readout restricts even a preliminary measurement intended primarily for differential phase. Separate completions for two tangents do not guarantee simultaneous attainment by one final record.

## PSS1059C · PROVED · A finite optimization for silent stopping

For the opposite pair fix a finite menu of first directions j and nested stopping supports R_j ≤ B_j as in CFD1058A with B_j L P=0. Require the orientation to be chosen before a possible plane stop and require the union of stops to lie in B_j. The supremal expected saving for exact full score under these rules is the semidefinite maximum

    maximize Σ_j Tr ρ (U_j+V_j)
    subject to Σ_j F_j=I,  0 ≤ U_j ≤ V_j ≤ F_j,
    F_j plane and weight-zero, U_j plane supported on R_j,
    V_j accessible after j and supported on B_j.

All effects preserve charge. U is the double stop and V the inclusive stop. Necessity follows by grouping leaves and PSS1059A. Compactness gives a maximum of the relaxed constraints. Mix each F_j with a small uniform identity component and scale U,V by the complementary factor. Now F_j and H_j=F_j−V_j are strictly positive. Implement the nested effects as in CFD1058A. Since V_j L P=0, the residual H_j passes the commutator test and admits the full refinement of PSS1059A after both directions are granted. Taking the mixing to zero proves the supremum statement. This also handles a boundary optimizer failing the kernel test. The optimum value for unrestricted orientations and informative stopping remains open.

These results characterize finite projected tangent preservation. They do not transfer Fisher continuity to the thermal experiment. The next test is whether preserving a common-phase option obstructs balanced early stopping at fixed resources.

## PSS1059D · NO-GO · Stopping before both grants while preserving two options

The common-phase option already excludes any nonzero plane-only terminal effect for a measurement also preserving differential information. Indeed a terminal effect for the differential protocol that is marked as stopped before the later choice must be part of the shared preliminary record. By PSF1057A its support requires both memory occupations. By the common-phase selection rule it acts on s modes alone. No nonzero such effect has this support. Tensor any nonzero range vector on the s bank with the u vacuum. Its normalized memory occupation expectation in either slot is at most 1/2, contradicting the required value one. This argument applies to the shared stop flag even if its later classical decoding changes. It does not forbid a preliminary record that defers the decision to stop until the phase task is disclosed. The remaining question is the optimal one-grant probability with both options retained.
