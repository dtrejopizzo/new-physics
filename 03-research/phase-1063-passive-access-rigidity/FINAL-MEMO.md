# CLOSED · Passive exact readout needs every partner

## Record check

[Design](DESIGN.md), [sources](bibliography/), [check](checks/commutator.py), [receipt](experiments/commutator.txt). Reopen [1062](../phase-1062-passive-readout-obstruction/FINAL-MEMO.md) route 1 by allowing arbitrary passive records. The proof uses the score of the common phase alone. Priority OPEN.

## PAR1063A · PROVED · A prefix identity

Use N projected triples at zero with independent occupations d in (0,1) on all s,a modes and vacuum b modes as in [1055](../phase-1055-collective-hole-bound/FINAL-MEMO.md). Apply the same phase to every memory. Grant the planes and any finite adaptive sequence of partner subspaces, with rank counted by their joint span along the realized path. Use passive number-conserving rotations, independent fixed-charge ancillary states, classical control and individual projective occupation counts. Classical mixtures and discarded outputs are allowed. Include the fixed projected spectator as an independent auxiliary. No coherent address, interacting gate or unresolved degenerate projection is free. All statements concern ordinary pointwise Fisher information including the null-leaf convention of OSS1054A.

If a record attains full common information 3Nd/4, retain all elementary outcomes. Refinement cannot lower information by score Cauchy–Schwarz and cannot exceed the full bound. Thus for every refined prefix effect F on the input,

    P[F,L]P=0,

by summing the leaf equalities of [1059](../phase-1059-plane-score-selection/FINAL-MEMO.md). One can instead keep auxiliaries explicitly with P extended by their support and L by identity on auxiliaries. For independent mixed resources the same argument applies on the joint support or after conditioning on a pure preparation. Unused modes can be retained without measurement. Fresh modes can be supplied initially with no interaction before their grant. On a fixed finite path only a finite span of ancillary directions is needed after pulling back the counted orbitals; any independent spectator restriction on that span can be used.

Fix a positive-probability terminal path and a unit partner direction D orthogonal to every grant on that path. Rotate slot indices to put D on one axis, which preserves both the projected state and the common score. On this axis abbreviate a=a_D, b=b_D, s=s_D, u=(a+b)/√2, j′=(a−b)/√2. The one-body score sends a to i b/2 and s to i b/√2, with Hermitian reverse entries. The rest acts on other axes. On the path pull all passive rotations through the projectors to the output end. Each count now projects onto occupation or vacancy of an input orbital v orthogonal to j′. This is ordinary unitary conjugation in a fixed sequence of chosen branches, without conditioning the parameter. Destructive counts can leave the measured mode unused and reset using fresh modes. At any prefix the pulled-back Kraus product C consists of the preceding projections in time order, with the latest on the left. The child effect for an occupied next count is C* n(v) C. Both children obey the prefix identity, even if one is null.

Suppose all earlier counted directions avoid u. Then C acts only on the remaining factors outside a,b. Write v=αu+w with w outside a,b. For an operator Y take the difference of its diagonal blocks in the local a,b states |10⟩ and |00⟩, in that order, leaving the other modes uncontracted. Denote this difference by Δ. Then

    Δ [C* n(v) C, L] = |α|² [C*C,L_rest]/2 + i |α|² C*C/2,

where L_rest excludes the terms coupling a or s to b on this axis.

To verify, order a,b first. The rest-only count term has identical diagonal blocks and its commutator with a term changing b has zero diagonal. The mixed count terms change local particle number by one, so only the coupling between s and b could contribute. Contracting b with b† in the b vacuum leaves the same rest operator for either a occupancy: the two local parity signs cancel. A mixed term involving a instead leaves an unmatched b. Equivalently these products have even local degree after the b contraction and contain no a operators. The u count term has block difference 1/2, and its commutator with the a,b exchange has difference i/2 by the two-by-two matrices. The s,b coupling has odd local degree against this term. The [integer check](checks/commutator.py) tests the bare local count kernels, including both mixed orientations. The reasoning with C uses only its even parity and absence of a,b.

## PAR1063B · PROVED · Induction and obstruction

Compress the identity to the remaining support. Both local inputs occur on support because 0<d<1. The left side vanishes by the child test. The first term on the right vanishes by the parent test on local vacuum. The remaining positive operator C*C has nonzero support compression since the prefix has positive probability. Hence α=0. Starting at C=I proves that every counted direction of this path avoids u as well as j′. This does not assume that D was known before the path was chosen.

The terminal effect therefore acts trivially on a,b. But the hidden annihilator argument CHB1055A for the common sign matrix I forces the effect to annihilate every support vector with c_D empty. This includes the local vacuum of s,a,b and the one-particle state f_D perpendicular to c_D in span(s,a), tensored with arbitrary remaining support vectors. Since f_D has a nonzero s coefficient, triviality on a,b forces annihilation of both occupations of s on the remaining support. The effect has zero probability, a contradiction.

Consequently every positive-probability refined path of a fully informative passive common-phase record grants rank N. This excludes any positive probability of a one-grant stop on the projected pair for any such classical record, even if only common phase is sought. Conversely at full access measure the single-arm quadratic scores by passive orbital diagonalization and individual counts. The two label scores commute on distinct triples and their sums and differences are recovered classically. This saturates both nominal scores. The argument does not require a particular sign POVM or its decomposition.

## PAR1063C · CONDITIONAL · Resource comparison

Under the projected two-arm rules at d=4/5, [1061](../phase-1061-joint-classical-phase-record/FINAL-MEMO.md) and [1060](../phase-1060-shared-one-grant/FINAL-MEMO.md) give optimal mean rank 1.64 for full joint information with unrestricted coherent filters. The passive minimum is exactly 2. The density-phase construction of 1062 is one sufficient extension. The obstruction concerns the single-mode count architecture, including adaptive classical coarse graining. A coherent projection preserving superpositions among distinct count strings need not obey it.

The positive-path proof is exact. It does not give a uniform gap for arbitrarily long weak passive protocols, a finite thermal error gap against all such protocols, or an interaction time lower bound. The next issue is whether the prefix identity has a stable aggregate version at bounded or unbounded measurement depth.
