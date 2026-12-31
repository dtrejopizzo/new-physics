# CLOSED · Relative control of the exact two-occupation columns

## Record check

Reopen [1124-2](../phase-1124-inverse-exchange-lift/FINAL-MEMO.md). Combine the exact occupation formula of [1113C](../phase-1113-multiscale-odds-filter/FINAL-MEMO.md) with the physical exchange columns of [1122B](../phase-1122-broken-level-orientations/FINAL-MEMO.md). [Checks](checks/) test finite identities. [Screen](bibliography/) incomplete. No priority claim.

## RER1125A · PROVED · Uniform statement

Use 1124 notation, M=D², with positive diagonal tail A of maximum λ. Write F for the one-particle odds, G=F(I+F)⁻¹, and l=log(2+D). Assume

    F = [ A      A Y* ],     YAY* ≤ 2λ I,   ||Y||_HS = O(D),
        [ YA     4λ I ]
    Tr G=o(1),              Dλ l=o(1).

There is no additional lower cutoff on min spec A. In the equalized collector, positive optimal source coherence contrast Ω(δ) requires S=Ω(M) and R=Ω(log(1/δ)) for every FTS5 orientation. At a fixed positive band the order M+log(1/δ) is attainable within the class by the scalar construction of [1112D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md) with tail odds λ and remaining odds 4λ (choose λ between the initial leakage and its exponentially small square root). This is an existence statement across designs. It does not give a sufficient capture time for every fixed source.

## RER1125B · PROVED · Exact remainder on the physical sum

Retain the same truncated dephased operators O=W,D_i as in 1122B, omitting selected diagonal mass O(δ²) uniformly. Let J include the physical sum (T⊗B) ⊕ ∧²B and put A'=A⊗I. Define U:T→T⊕H⊕B by Ux=x+Yx. For K,H as in 1122B the column identity is

    O J = (a_O J K + L_O H)/D + [ E₁ (U⊗I) A', E₂ ],
    ||E₁|| ≤ Cλ,      ||E₂|| ≤ Cλ².

Here a_W stays positive and bounded, a_Di=0, and L_O are bounded. Constants do not depend on the smallest occupation. In particular E₁ is bounded before composition with U.

To verify, take the occupied input projection P on a register vector b with or without a head vector h. Write s=rank P, r=p/(1−p), p=1/4 and N₀=I+F. The collected covariance is G+pP. Since PFP=4λP, its exact two-electron density is

    d_s ∧² B_P,    d_s=det(I−G)(1−p−4pλ)^s,
    B_P=F+γ N₀ P N₀,     γ=p/(1−p−4pλ).

This follows by finite-rank inversion and diagonalizing the covariance as in 1113C. In particular ||F||=O(λ) by block positivity and γ=r+O(λ). On tail x and register y,

    B_P x=(I+γ N₀ P) UA x,      B_P y=r P y+O_op(λ)y.

The first multiplier differs from I+rP by O(λ), independently of U. Replacing the determinant by det(I−G)(1−p)^s costs another O(λ) multiplying the same input factor. The retained term before this scalar is r(I+rP)Fx wedge P y. It equals the first exterior variation of 1122B since the extra component along b vanishes when wedged with P y. On the two-register domain use B_P=rP+(I+rP)F(I+rP)+O_op(λ²). The zeroth wedge vanishes there, and the determinant error multiplies an O(λ) map. Thus the remaining error there is O_op(λ²). All estimates use bounded exterior multiplication on tensor products, not just estimates on individual simple tensors. Summing the retained terms over b gives the columns of 1122B. Averaging the errors and taking the bounded signed rail combinations preserves both bounds. This identity accounts for every order of the occupation density.

## RER1125C · PROVED · Transport through the inverse

On the low sector of 1124B use its lift L, with components L_T,L_B, and Schur complement S_c. Put N(x⊗y)=Y_B A x wedge y. The exact identities

    A'L_T=A'+N* S_c⁻¹ N,     L_B=−S_c⁻¹ N

show why an absolute estimate loses information. Indeed ||(U⊗I)N*||=O(λ), since the first factor before antisymmetric expansion is U A Y_B*, whose two blocks have norms O(λ) by YAY*≤2λI and A≤λI. Also ||S_c⁻¹||≤1/(4λ), and N factors through (Y_B⊗I)A'. Consequently for any test Z on low columns,

    ||[E₁(U⊗I)A',E₂] L Z||₁
      ≤ Cλ ( ||(U⊗I)A' Z||₁ + ||(Y_B⊗I)A' Z||₁ ).

No inverse of a small tail eigenvalue occurs on the right.

For the Lyapunov test Z of 1124C with smallest scale a=min spec A, each norm is O(a D l). In detail, A'Z/(2a) is the average of threshold masks of V₁V₁*. At each threshold the Fourier integral of [1120B](../phase-1120-distributed-register-coupling/FINAL-MEMO.md) uses unitaries on the tail only and scalar kernel of L¹ norm O(l). For either first factor B₁=U,Y_B and any such phase unitary R₁,

    ||(B₁ R₁ ⊗ I)V₁||_HS ≤ √(D/M) ||B₁||_HS = O(√D).

This uses the partial density bound after the independent tail and register projections of 1124C. Pair with ||V₁||_HS≤√D. Hence the transported remainder costs O(λ a D l)=o(a), including multiplication on the right by the bounded low-domain adjoint lift.

## RER1125D · PROVED · Both tests on one record

In the low test every other term in 1124B–D is unchanged: the Schur bound, ||L−I₀||=O(D⁻²) on low columns, reversed-order cancellation and ordered kernel estimates use only the relative hypotheses of A. In particular ||H L Z||₁=o(aD). Part C replaces the sole use of the absolute remainder. For the high test of 1124E use the same rounded pieces, deleting the YA-sensitive directions in each. On the retained range (U⊗I)A' acts just as the included A', since YA kills the first factor. Thus the high error costs at most Cλ ||A'Z_h||₁=O(λ a_h D l)=o(a_h), by factoring through the rounded diagonal with relative error O(l⁻²). Here a_h≥a/2 is the smallest rounded high scale. The high test uses no two-register columns.

The two tests therefore give lower bounds c a q_l²−o(a) and c' a_h q_h²−o(a_h) on the same truncated dephased deficit, with absent sectors ignored. The coherent increment remains bounded by C t(√q_l+√q_h)+o(t) as in 1124E. Consequently an Ω(δ) contrast forces a=O(δ). Now [1109B](../phase-1109-false-tail-floor/FINAL-MEMO.md) applies directly to the least tail mode because F≥G and all active modes have fixed band overlap. This gives the R necessity, and [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) gives S.

## RER1125E · PROVED · Outside the previous cutoff

Take λ=2^(−D), a_j=λ 2^(−3j) for D levels indexed from zero, repeated D times each. Use Y_B and Y_H of 1121E (one half the identity per level and one half the jth coordinate into a common head direction). Then ||Y||_HS=O(D), YAY*≤(1/2)Σ a_j I≤λI and Tr G=O(Dλ). The top level still gives every register singular strength at least λ/2. Yet a/λ²=2^(3−2D) tends to zero. Even discarding o(M) eigenvalues cannot raise the minimum to the old cutoff. The interval realization of 1112D applies since F≥diag(A/2,2λI) and initial leakage 4^(−k) with k≥8M is eventually below the smallest prescribed sea eigenvalue. Thus the extension is nonempty for strong relative exchange and every source orientation.

## Next decision · OPEN

The unresolved logarithm in Dλ log(2+D) comes from bounding the exact error through a general triangular multiplier. Test whether the common background part can instead enter a positive generator. Non-scalar register odds, non-dilute noise, implementation and priority remain open.
