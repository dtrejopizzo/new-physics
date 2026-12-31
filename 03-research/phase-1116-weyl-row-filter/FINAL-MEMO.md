# CLOSED · Growing leakage rank and the orientation of the tail

## Record check

Reopen [1115-2](../phase-1115-ordered-leakage-cancellation/FINAL-MEMO.md) at B=M. Only the left half of each threshold mask needs prefix cancellation. The right half can be compared to the original Weyl rows using [1113D](../phase-1113-multiscale-odds-filter/FINAL-MEMO.md). [Screen](bibliography/) incomplete. [Checks](checks/) cover finite scalar and frame identities.

## WRF1116A · PROVED · Statement

Keep 1115 notation, η log(2+D)→0 and B=||Y||_HS²=O(M), Y=XA⁻¹, r=rank Y. Choose an orthonormal eigenbasis of A ordered by decreasing eigenvalue. For the original isometry V let V_k denote the kth register block row in that basis, and put

    χ = Σ_k ||V_k||_op²,     l=log(2+D).

If r l √(χ/M)→0, linear optimal source coherence contrast requires S=Ω(M) and R=Ω(log(1/δ)). In particular any order and phases of the normalized Weyl rows give χ=1 and allow r=o(D/l), including r proportional to √D. This is a sufficient condition, not a rank threshold. The orientation-free test in 1115 still applies independently.

## WRF1116B · PROVED · Left cancellation only

Since Σ V_k*V_k=I, 1≤χ≤D. Take μ=l√(M/χ) and form P as in 1115B. The deleted dimension divided by M is at most

    ρ = O(r/M + r/μ) = o(1/l²).

Indeed r l²/M→0 since r≤D+3. With register projection P_B₀ from 1113B put U=(I ⊗ P_B₀)V, U₁=(P ⊗ I)U and Δ=U₁−U. Partial traces give ||Δ||_HS²≤Dρ and ||U₁−V||_HS²=o(D). The first comparison keeps the same register projection on purpose, since its loss need not be o(1/l²).

For a threshold mask m from 1115C write m[·] for entrywise multiplication in tail blocks. We estimate (Y ⊗ I)m[U₁ U₁*]. First replace the right factor by U*. For each column block k the resulting matrix is

    [(Y C_k P ⊗ P_B₀)V] U_k*

with C_k a prefix. Its squared Hilbert–Schmidt norm is at most (Dμ/M)||V_k||_op² by 1115B and register contraction. Summing across columns and using rank ≤rD gives trace norm at most

    D √(r μ χ/M) = o(D).

No operator norm claim on individual projected rows is used.

## WRF1116C · PROVED · Cost of the asymmetric replacement

The error is (Y ⊗ I)m[U₁ Δ*]. Sort the two lists of M threshold coordinates exactly as in 1113D, breaking ties in favor of columns. Then m[U₁ Δ*] is an integral of

    (L_θ ⊗ I) U₁ Δ* (R_θ ⊗ I)

against a scalar kernel of normalized L¹ norm O(l). Indeed with diagonal phases given by positive row and negative column positions, the sum of exponentials of frequencies −2M through zero selects nonnegative position differences. Its modulus is bounded by min(2M+1,π/|θ|) on the centered period. For every θ,

    ||(Y L_θ P ⊗ P_B₀)V||_HS² ≤ (D/M)||Y L_θ P||_HS² ≤ DB/M.

Thus the error has trace norm ≤O(l D √(Bρ/M))=o(D), by the product inequality for two Hilbert–Schmidt factors. These estimates are uniform in the threshold. Averaging over thresholds consequently yields ||(X ⊗ I)Z||₁=o(αD) for the actual positive filter Z built from U₁ U₁* in 1115C. The asymmetric matrix is only an estimate, never a proposed measurement.

All hypotheses of the payoff argument in 1115D now hold: the retained range differs by o(√D) in Hilbert–Schmidt norm, longitudinal errors are o(α) by dilution, and the transverse estimate just proved supplies the remaining o(α). Therefore the dephased deficit for retained second moment q is at least cαq²−o(α) and the coherent increment at most O(t√q)+o(t). Linear contrast forces α=O(δ). The interpolation and tail aperture bounds of phases 1109 and 1107 give A.

## WRF1116D · PROVED · Orientation stress test

For M=D² the normalized Weyl rows are a Hilbert–Schmidt orthogonal basis with row squared Hilbert–Schmidt norm 1/D. A unitary change of tail basis can therefore turn them into all matrix units divided by √D. This yields χ=D. For unrestricted sums the triangle inequality gives the squared row ℓ¹ norm of the change-of-basis matrix divided by M. In particular mixing at most s Weyl rows per new row gives χ≤s. At r comparable with √D the test permits s=o(D/l²). The matrix-unit extreme lies outside this test. It is not evidence of an experimental bypass.

To see that the rank example is admissible, take the geometric A of [1114D](../phase-1114-relative-transverse-budget/FINAL-MEMO.md) in Weyl order. As columns of Y cycle through r distinct orthonormal vectors of H plus register (r≤min(D+3,M)), giving B=M. Set X=YA and use 4λ₁ I for the remaining odds block. The shifted Schur estimate there holds since Σ λ_j ||Y e_j||²≤2λ₁. Thus the same positive-band realization works, η l→0, and one may choose r=ceil(√D) or floor(D^(3/4)). This tests the necessity argument; fixed-band attainability for the class still follows from the scalar construction of 1112D.

## Next decision · OPEN

Can matrix-unit orientation actually saturate the loss in the mask estimate? Test disjoint input columns before treating the row sum as a physical cost. Full rank of order D, weaker dilution, unrestricted fixed supplies, hardware and priority remain open.
