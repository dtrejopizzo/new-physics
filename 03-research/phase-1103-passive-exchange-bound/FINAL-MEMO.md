# CLOSED · Two-electron exchange cannot replace coherent readout on FTS5

## Record check

[1085 SRL2](../phase-1085-schmidt-register-law/FINAL-MEMO.md) bounds register-first protocols. A joint interferometer need not measure either input first. [1070](../phase-1070-passive-covariance-martingale/FINAL-MEMO.md) uses a different source. The mixed permutation terms below are essential. [Screen](bibliography/) incomplete. [Checks](checks/) exercise a small exact example.

## PEX1 · NO-GO · Fixed arrays

Use precisely [1084 FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md), M=ceil(nδ²)→∞, δ→0, D=ceil(√M). Encode rails times environment in one electron A and the D-dimensional register in a second electron B on orthogonal input modes via a tensor b ↦ a wedge b (normalized determinant). Allow any fixed number-preserving one-body isometry on the combined inputs with vacuum extensions, followed by individual occupations and arbitrary classical processing, including independent randomization of the network. The improvement over the restricted optimum in summed quadratic risk is at most

    O(δ² + δ D^(−1/4)) = o(δ),    τ=δ²/256, t=δ/128.

In contrast [1086 RQM1](../phase-1086-reverse-quantum-message/FINAL-MEMO.md) achieves order δ with coherent conditional operations on the same encoded input. Even an unbounded number of empty output ports cannot implement that payoff. The restricted baseline itself is available in the ideal array class by the four-vector tetrahedral frame on each environmental sector of A and direct counting of B.

## Post-design failed estimate · OPEN for arbitrary reports

Refine all outputs including losses to a pair i<j. Pulled-back output vectors have components h_i on the head of a fixed rail, z_i in the selected M tails of another fixed rail, and y_i in B. Each family separately resolves identity by isometry, in particular their total squared norms are 1,M,D respectively. The pair effect on the encoded space is the outer product of A_i tensor y_j − A_j tensor y_i with itself, where A_i denotes the entire A component. This follows by expanding the two-by-two determinant. Thus one rail matrix unit of the head-to-tail coupling V has diagonal pair element

    ⟨z_i ⊗ y_j − z_j ⊗ y_i, V(h_i y_j − h_j y_i)⟩.

For fixed j, the direct coefficient without h_i has squared sum over i at most D ||y_j||⁴/M by the z frame and Parseval on U_k/√D applied to the rank-one projector dyad y_j y_j*. Cauchy–Schwarz against h_i and summation over j costs D√(D/M).

For fixed i the exchanged coefficients ⟨z_j ⊗ y_i,V y_j⟩ require a different estimate. Put w_j=(I ⊗ ⟨y_i|)V y_j with tail factor written first here, i.e. w_j has entries ⟨y_i,U_k y_j⟩/√M. The map y_j ↦ w_j has rank at most D and squared Hilbert–Schmidt norm ||y_i||² by unitarity. Project z_j onto its range. Their summed projected squared norm is at most D and Σ_j ||w_j||²=||y_i||². This alone costs D after summing against |h_i| and is insufficient.

## PEX2 · PROVED · Baseline rigidity repairs the estimate

Use h_i now for the whole head three-vector. Take deterministic reports x_ij=x_ji in the cube after refining classical seeds, assigning any value to i=j. Define x_i to be the three expectations of S_l in normalized h_i (zero for a zero vector). Put P=4c²/3 and L(x)=P I + |x|² I − 2Σ x_l S_l as in RQM2. Then ||L||≤9 and

    h_i* L(x) h_i ≥ ||h_i||² |x−x_i|²

by completing the square and the rail payoff bound. For the product mean W₀ of SRL2 the payoff deficit g≥0 is the sum of nonnegative sector slacks by [1081](../phase-1081-noisy-record-margin/FINAL-MEMO.md). In particular it dominates a/(6D) times the ordered sum of L(x_ij) on h_i ⊗ y_j − h_j ⊗ y_i, a=3/4. Expanding both squares, the absolute interference before normalization is at most

    18 Σ_ij ||h_i|| ||h_j|| |⟨y_i,y_j⟩| ≤ 54 √D

since the frame Gram projection has squared Hilbert–Schmidt norm D. Therefore

    E = Σ_ij ||h_i||² ||y_j||² |x_ij−x_i|² ≤ 3Dg/a + 27√D.

Now use the Jordan payoff Tr W H from 1081. The diagonal tail change costs ≤18τ by SRL2. For the off-diagonal write Z_i for the full selected rail-tail component and F_ij=Z_i ⊗ y_j − Z_j ⊗ y_i. Write V with tail first, and C=C_23. The contribution is

    (2t/(3D)) Re Σ_ij ⟨F_ij, (R(x_ij) ⊗ V)(h_i ⊗ y_j)⟩,
    R(x)=Σ_l x_l (S_l C + C S_l) − |x|² C.

Indeed expand the head determinant and exchange indices in its second term to remove the ordered-pair half. R has Lipschitz constant at most 6 in Euclidean distance by ||S_l||=1/8 and ||C||=1. Split off the expression with x_i. Summing in j contracts the direct term with Σ y_j y_j*=I, so it need not vanish individually. The exchange term contracts with Σ y_j Z_j*=0 by orthogonal input columns. The direct term also vanishes when all U_k are traceless, but an identity Weyl is allowed. Accordingly retain the direct remainder as follows.

The direct remainder inside the sum is Σ_i ⟨Z_i,R(x_i)h_i ⊗ u⟩ where u_k=Tr U_k/√M. Parseval gives ||u||≤D/√M. By the Z frame the squared sum of norms of projections onto rails tensor span(u) is at most three. Thus this remainder is ≤27 D/√M by Cauchy–Schwarz and ||R||≤9. For the difference use the isometry I₃ ⊗ V. The squared sum of lengths of F_ij projected onto its range is 6D by the complete unordered determinant POVM on the selected sector. Cauchy–Schwarz therefore bounds the difference by 6√(6D E). Altogether gain is at most

    −g + 18τ + O(t/√M + t √g + t D^(−1/4)).

Absorb the square root of g by completing the square. This proves PEX1 uniformly, including randomization. Countably many outputs follow by the same square summability, or continuous frame densities by replacing sums with integrals and using the finite input frame identities.

## PEX3 · PROVED · Continuum scope

For each finite input choose disjoint smooth normalized energy bumps inside a common fixed positive band above a sharp sea, one per rail-environment and register basis mode. Orthogonality makes the one-per-bank wedge encoding isometric with bounded excitation energy. Any fixed one-body isometry into detected and missed modes with empty auxiliary inputs is covered, including a finite time restriction Q via f ↦ (Qf,(I−Q)f) followed by mode counts and forgetting missed outcomes. This represents excess particles with an inert sea. A time gate mixing occupied negative energies into detected modes is outside that assumption. No compact temporal support or uniform capture efficiency is asserted.

## Next decision · OPEN

Can occupied auxiliary orbitals, especially a filled sea coupled through a finite aperture, invalidate the cancellation? The proof uses exactly two active electrons. It does not price source synthesis, establish a universal ceiling or resolve continuous tomography. Priority remains open.
A first local replay lacked int.bit_count. The portable check counts ones in the binary string instead.
