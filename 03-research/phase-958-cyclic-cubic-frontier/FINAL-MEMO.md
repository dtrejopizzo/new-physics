# CLOSED · A volume law for the cubic recovery coefficient

## Record check

[957-2](../phase-957-matched-frame-skewness/FINAL-MEMO.md) left a higher-memory gap. The change is to use [GMR1](../phase-953-general-modular-recovery/FINAL-MEMO.md) before the measurement comparison. [Design](DESIGN.md), [metadata](bibliography/). Standard Haagerup Hölder and cyclic pairing as in 953. Independent priority and upstream audit pending.

## CCF1 · PROVED · Statement

Use the finite spin list, fixed faithful memory and threshold root frontier R(t) of [956](../phase-956-anisotropic-recovery-curvature/FINAL-MEMO.md). For real Euclidean unit vectors u_j form the three rows

    L_i = Σ_j w_j n_ji u_j,    i=1,2,3.

Let V be the maximal sum of squared row lengths. On that maximizing face let D be the largest volume √det[(L_i·L_k)]. These maxima exist by Gram compactness. Then as t decreases to zero,

    R(t) = 1/2 + 3 t²/(16 V) − 6 D t³/(32 V³) + o(t³).

The squared frontier has the same two nonconstant coefficients through order three and constant 1/4. A visible qubit suffices for the matching adverse instances. The full hidden memory and number of assignments are not bounded by this statement.

## CCF2 · PROVED · A cyclic tangent

For each state take optimal sign symmetries U_j in the accessible memory as in 942. Write B_i=Σ_j w_j n_ji U_j and S=Σ_i σ_i tensor B_i. Let d be the accessible product reference density in Haagerup notation and h the memory density, so d=(I/2) tensor h. For a=1/2 and b=t/(4V) with 0<t≤V/2, put Y=aI+bS≥0. The common channel of 953 gives

    f ≥ (3/2) φ(Y) − 2 Tr[(d^(1/6) Y d^(1/6))³].

Indeed take the Hölder pairing of T from GMR1 with d^(1/6) Y d^(1/6). Apply scalar Young to their norms with exponents 3/2 and 3, equivalently (3/2)xy≤x^(3/2)/2+2y³ for nonnegative numbers. Here φ is the restricted signal and the domination constant is four.

Define on real combinations of the symmetries

    k(A,A)=Tr(h^(1/3) A h^(2/3) A)=||h^(1/6) A h^(1/3)||₂²,
    τ(A,B,C)=Im Tr(h^(1/3) A h^(1/3) B h^(1/3) C).

Polarize k over the reals. Each U_j has norm at most one in k by Hölder on the two positive powers with a unitary conjugation. The form τ is alternating by cyclicity and adjunction. It satisfies

    |τ(A,B,C)| ≤ √k(A,A) ||B||∞ √k(C,C)

by pairing h^(1/6) A h^(1/3) with B h^(1/3) C h^(1/6) in L₂. Thus it descends to the Gram quotient in every argument, even in limits with null vectors and bounded coefficients.

The cubic trace in the tangent is a³+3ab² v+b³ m, where

    v=Σ_i k(B_i,B_i),    m=−6 τ(B_1,B_2,B_3).

The linear term vanishes by the trusted trace. The quadratic terms coincide by cyclic permutation. The normalized trace of three Pauli matrices is i times the alternating symbol, giving the sign and factor six. These are sandwiched moments. The raw third moment for a nontracial reference need not be cyclic in the memory letters. Putting L(t)=1/2+3t²/(16V) yields

    f ≥ L(t) + 3 b² (V−v) − 2 b³ m.

## CCF3 · PROVED · Dimension bound and the limit

The Gram matrix G of the U_j in k is real positive semidefinite with diagonal at most one. The maximum of v over such matrices is V. Adding the missing diagonal increases v by Σ_j w_j²(1−G_jj), so every maximizing diagonal is identically one.

In any maximizing real representation all u_j lie in the span of the three rows. Indeed fixing the other vectors, the variable part on the unit sphere is twice the inner product with c_j=Σ_{l≠j} w_j w_l (n_j·n_l)u_l. At the maximum c_j is a nonnegative multiple of u_j, including zero. Hence Σ_i w_j n_ji L_i=w_j² u_j+c_j is a strictly positive multiple of u_j. This proves the rank claim and permits computing D with three real coordinates.

For any sequence with v→V, extract a subsequence of Gram matrices and all finitely many τ entries converging simultaneously. This is possible because the entries have modulus at most one. The limit form descends by CCF2: for a fixed linear combination in the middle its operator norm is bounded by the sum of absolute coefficients, and a null argument can be moved to the outside. In the limiting Euclidean space the form vanishes in ranks below three. In rank three take one orthonormal axis equal to u_1 and complete it to a basis. In the middle slot u_1 has a representative of operator norm one along the entire sequence. Thus CCF2 bounds the absolute value on this orthonormal triple by one. Alternation now bounds the value on the three rows by their volume, proving limsup m≤6D.

For clarity the error control is uniform over all memory algebras. Put δ(e)=sup (m−6D)_+ over v≥V−e. The compactness argument gives δ(e)→0. Since |m|≤6 by the row bounds, for V−v≥4b the positive quadratic penalty covers the entire adverse term. Otherwise use δ(4b). Hence

    R(t) ≥ L(t) − 2 b³ [6D+δ(4b)].

No sequence of distinct memories can invalidate this one-sided limit. No effective rate for δ is claimed.

## CCF4 · PROVED · Matching spectrum and controls

Choose maximizing three-coordinate vectors attaining D and orient them so the row determinant is −D. On the visible qubit use U_j=u_j·σ with tracial memory. Then v=V and m=6D by Pauli multiplication. The score is locally Bell diagonal by signed singular value decomposition. For eigenvalues s_i take proportions (1+t s_i/V)/4. These are nonnegative in the stated range and give score t. The permutation converse and strict-slack rational approximation of ARC2 apply. The Taylor estimate of MSS3 gives

    R(t) ≤ L(t) − 6 D t³/(32 V³) + t⁴/(12 V³).

Together these inequalities prove CCF1.

For design A of 957 the tilted pair must collapse so D=0. For B the three row lengths at the maximum are forced by the unique quadratic maximizer. Hadamard bounds D by their product and the perpendicular construction attains it. Thus D=√(217/450) (2/15)(1/10), giving the previously undetermined coefficient exactly. For isotropic lists the sum of squared lengths is 1/3, so D≤1/27 by arithmetic-geometric mean and the choice u_j=n_j attains it. The cubic coefficient is −3/16, as in the expansion of IQR1 for d=2.

## Limits

This answers the dimension question for the minimax cubic correction, not for the entire frontier or raw nontracial moments. Next determine whether optimizing the cyclic tangent at finite b near zero reduces to qubit scores, or whether a rank increase away from the maximizing face matters. No novelty or device claim follows.
