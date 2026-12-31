# CLOSED · Fresh tangent rank of a streaming interface

## Record check

[669-1](../phase-669-persistent-memory/FINAL-MEMO.md) charges a purification environment. We instead use the real dimension of the outgoing observable algebra. [Search limits](bibliography/README.md). The variational formulation and saturation example were selected during analysis. [Checks](checks/tangent.py), [receipt](experiments/tangent.txt) test small Pauli bases and computational readout only. The initial use of int.bit_count failed on the local interpreter and was replaced by binary string counting.

## ITR1 · PROVED · Variational chain bound without a faithful memory assumption

For a positive normal functional ω, possibly subnormalized, and a real self-adjoint normal tangent h define the directional information

    F(ω,h)=sup over bounded self-adjoint A of 2h(A)−ω(A²).

Allow infinity. For a differentiable probability vector this is the classical Fisher information by scalar maximization (zero weights have zero two-sided derivative). For a classical density use bounded truncations of the score and monotone convergence. For a finite direct sum the functional adds over blocks. Normal unital completely positive pullbacks contract it: the square of the pulled-back observable is bounded by the pullback of its square by applying two-positivity to the block Gram matrix of I,A and taking the Schur complement. For a parameter vector sum F over coordinate tangents. The sum is invariant under real orthogonal changes of coordinates, since one can rotate the entire tuple of trial observables bijectively and preserve both summed terms.

Take an arbitrary old von Neumann algebra with path ω, and append an independent pure input ψ with horizontal derivative v (inner product with ψ zero, obtainable by a phase choice at the point). For any bounded joint self-adjoint observable write its first column in a basis starting with ψ as (B,C₁,C₂,...). The base second moment is ω(B²)+Σω(C_j* C_j), by normality. The joint derivative is h(B)+2 Re Σ conjugate(v_j) ω(C_j). Hence

    F_joint ≤ F(ω,h)+4 ω(I) ‖v‖².

Indeed each additional variational term is bounded by 4|v_j|² ω(I) by completing the square in C_j. The argument uses a separable fresh space and no trace on the old algebra. The inequality is sharp by choosing the finite column entries 2v_j I with their adjoint row and approximating v by finite truncations. It does not require an inverse density.

Now let a parameter-independent channel act on the joint input. At this point let L map real parameter directions to the outgoing derivative **with the old functional held fixed**. Choose a real orthonormal parameter basis diagonalizing L's kernel decomposition. In the kernel the outgoing derivative equals that for a frozen fresh input, so it costs at most the old directional F by contraction. On its orthogonal complement use the joint bound above. If J sends directions to horizontal fresh derivatives, the outgoing summed information obeys

    F_out ≤ F_old + 4 ω(I) ‖J P‖²_HS
          ≤ F_old + 4 ω(I) ‖J‖²_op rank_R(L),

where P projects onto the orthogonal complement of ker L and the source of J is real. Base choices can depend on the node and parameter point because both summed functionals are invariant there. This is an upper bound on accessible tangents, with no assumption of simultaneous measurement of the maximizing observables. In particular allowing a type III old algebra poses no rank or trace requirement on that algebra. The useful finite rank must come from the fresh model or the output.

## ITR2 · PROVED · Quadratic quantum charge

Use PMI1's binary interface of dimension S, including all private carry. Each public history has an unnormalized old state of mass equal to its probability. The outgoing algebra at a node is M_S ⊕ M_S. Fresh derivatives have zero total mass, so rank_R(L)≤2S²−1. For a classical carry the corresponding bound is 2S−1. More generally a finite direct sum of matrix blocks of sizes s_j costs at most Σ s_j²−1 directions. Summing ITR1 over histories uses the direct sum identity, so old information telescopes without a hidden branch probability term. Terminal measurement contracts the result.

Apply the long-copy replacement of [PMI3](../phase-669-persistent-memory/FINAL-MEMO.md) on its smooth late cube. Short slots now have no fresh derivatives, long slots have ‖J‖≤2 and expected count O(Z/d). Pad to the deterministic handling-time cap. With B=2S²−1 the transcript Fisher trace is O(BZ/d), including arbitrary final measurements, since the initial memory is independent. This replaces the cubic estimate of PMI4.

For B≤Z^(1/4) take d=ceil((BZ)^(1/5)). The cube width h=c/(2d^(3/2)) gives product cosine-squared prior Fisher trace dπ²/h². Each target first-column derivative is ≥1/2, so integration by parts and Cauchy–Schwarz as in PMI5 give risk at least a constant times d²/(BZ/d+d⁴). Replacement costs o(d^(−2)). For larger B apply the collective bound [CLC1](../phase-668-collective-clock/FINAL-MEMO.md). Consequently the squared HS minimax risk is bounded below in order by

    max{Z^(−1/2), (S² Z)^(−2/5)}.

Reaching O(Z^(−1/2)) requires at least (log₂ Z)/8−O(1) qubits, improving the prior coefficient 1/12. The classical implementation still suffices with (log₂ Z)/4+O(1). This is not a matching quantum minimax law.

## ITR3 · PROVED · Saturation of the local charge and a readout obstruction

Let S be a power of two and n=2S. On the two blocks choose the Hermitian basis I or Z on the public bit tensored with all Pauli strings on the memory. Exclude the global identity and call the remaining matrices H_j. Tensor trace orthogonality gives Tr(H_i H_j)=n δ_ij. For real parameters near zero prepare the vectorization of

    (I+Σ z_j H_j)/√(n(1+‖z‖²)).

The fresh derivatives at zero are orthonormal and horizontal. Discard the second vectorization factor and dephase the public bit. The output at zero is I/n with derivatives 2H_j/n, since tracing the second factor multiplies the matrix by its adjoint. Each variational optimum is A=2H_j by completing the square, giving summed F exactly 4(2S²−1) with trivial old information. Thus a linear-in-S replacement in ITR1 for all such quantum outputs is impossible.

For any immediate POVM on the output take block-diagonal effects E (pinching preserves probabilities). Each nonzero effect contributes to classical Fisher trace

    4 Σ_j Tr(E H_j)²/(n Tr E)
      = 4[Tr(E²)/Tr E − Tr E/n] ≤ 4(1−1/n) Tr E.

This follows by expanding E in the complete basis and using positivity. Integration gives at most 4(n−1), attained by rank-one computational readout. For S=8 the exact quantum and classical traces are 508 and 60 respectively. This gap concerns one local experiment, not the full adaptive risk.

The input example also fits a finite collection of smooth orthogonal orbitals in a positive band by isometrically identifying the vectorization basis with those orbitals. For a fixed moment budget with slack one can choose the base vector smooth with derivative norm below M and the remaining orthogonal directions smooth, then restrict the neighborhood by continuity. This observation gives no uniform neighborhood in S or finite-aperture implementation. The example only tests the granted whole-copy interface step.

## OPEN

Can a sequence of binary instruments turn the hidden noncommuting tangent information into classical evidence before memory is overwritten? A bound on eventual classical extraction or an explicit coherent protocol is needed. No novelty or hardware claim follows.
