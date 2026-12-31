# CLOSED · Distributed register exchange

## Record check

Reopen [1119-2](../phase-1119-full-register-wedge/FINAL-MEMO.md). The exchange term has two factors. We retain both through the [1116C](../phase-1116-weyl-row-filter/FINAL-MEMO.md) Fourier estimate before taking norms. [Search](bibliography/) incomplete. [Checks](checks/) cover finite strength identities. Priority open.

## DRC1120A · PROVED · Removing concentration in the trace-limited class

Keep the odds model and equalized collector of 1119, with λ=max spec A, scalar head and register block 4λI, column norms of Y at most one, Dλ→0 and only o(M) eigenvalues of A below D³λ². Allow arbitrary rank. Assume YAY*≤2λI and Tr A=o(Dλ/log(2+D)). This includes the original Tr A≤2λ case with **no** further upper-tail concentration condition. The norm of F is O(λ) by block positivity and Tr G=o(1). Linear source coherence contrast requires S=Ω(M) and R=Ω(log(1/δ)).

More generally the proof needs Tr G=o(1) and

    ||A Y_B*||₁ log(2+D) = o(Dλ)

in place of the trace bound on A. Indeed the trace norm is at most Σ_j λ_j ||Y_B e_j||≤Tr A. Here input tail coordinates are the stated eigenbasis. These conditions allow uniform singular strength, not arbitrary magnitude relative to the register diagonal.

## DRC1120B · PROVED · Projected exchange

Write l=log(2+D), C=A Y_B*, and z=l ||C||₁/(Dλ). Remove the first ceil(D√z) right singular directions of C from B, or none when C=0. On the remaining B₀, ||C|_B₀||≤λ√z/l by ordering. This loses o(D) directions. For equal singular values one can keep the entire register since then ||C||=λz/l.

Use K, K₊, a, V₁, J and Z of 1119C with this B₀. All interlacing, rank-three and prefix estimates there only require the retained dimensions, the column cap and the Schur inequality. In particular the first partial density of V₁V₁* is bounded by (D/M)I on the retained space: the initial density is (D/M)P_T, second-factor projection only decreases it and first-factor contraction preserves the bound. The Schur formula also gives

    ||P_B K⁻¹||_HS ≤ (√D+√M)/(6λ).

Let A'=K₊ tensor I. By the exact exchange identity 1119B the additional term to estimate before the exterior contraction is

    [(P_B K⁻¹) tensor C|_B₀] A' Z.

The inverse acts on the retained first factor by inclusion. As in [1113D](../phase-1113-multiscale-odds-filter/FINAL-MEMO.md), A'Z/(2a) is an average of threshold masks of V₁V₁*. Each mask is an integral of L V₁V₁* R with diagonal unitaries L,R and kernel L¹ norm O(l). Crucially L can be taken as L₁ tensor I: sort the first-factor eigenvalue lists only and use identical phase for every register coordinate within each block. Consequently

    ||[(P_B K⁻¹ L₁) tensor C|_B₀] V₁||_HS
      ≤ ||C|_B₀|| √(D/M) ||P_B K⁻¹||_HS
      ≤ O(√D ||C|_B₀||/λ).

Multiplying by ||V₁* R||_HS≤√D, integrating and restoring the factor 2a bounds the displayed exchange trace norm by O(aD l ||C|_B₀||/λ)=o(aD). The exterior map has norm at most √2. This replaces the worst-direction bound of 1119C without assuming the inverse commutes with the phases.

## DRC1120C · PROVED · Decision

The first variation in 1119B is unchanged, the absolute error after filtering is O(Dλ²)=o(a), and the new exchange error divided by D is o(a). Thus the normalized exterior variation of 1119D still gives dephased deficit ≥c a q²−o(a), with q the normalized retained second moment. The coherent increment is at most O(t√q)+o(t) by dilution and the o(D) squared range loss. Linear contrast forces a=O(δ). Since a≥D³λ², the interpolation estimate of [1109B](../phase-1109-false-tail-floor/FINAL-MEMO.md) applied to any tail eigenmode gives R=Ω(log(1/δ)). The independent [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) gives S=Ω(M).

## DRC1120D · PROVED · Equal-strength example

Take M=D², D≥4 and λ=2^(−M). One tail eigenvalue λ has zero Y column. The next D eigenvalues are λ/(2D) with Y columns in the register directions b_i scaled by d_i≤1. The remaining N=M−D−1 eigenvalues are λ u_j, u_j=D^(−3)2^(−j/2) for 1≤j≤N. Each of these columns is (h+b₁)/√2 with h a fixed unit head vector. Choose d_i=1 except

    d₁² = 1 − 2D² Σ_j u_j².

This is positive since Σ u_j²≤D^(−6). Direct summation gives C*C=(λ/(2D))² I_B. Every register direction is equally coupled and no deletion of fewer than D directions reduces the operator norm. The trace of A is below 2λ since Σ u_j≤3/D³. The smallest eigenvalue exceeds D³λ² eventually. The construction of [1114D](../phase-1114-relative-transverse-budget/FINAL-MEMO.md) applies: subtracting one quarter the smallest tail eigenvalue from F preserves positivity by the same Schur estimate, and the targeted eigenvalues of G are above the initial exponential leakage and tend uniformly to zero.

For this example the unfiltered relative map in 1119C need not tend to zero even after removing o(D) register directions. To see this take a unit first input x uniform on the N final tail coordinates and zero elsewhere. Then P_B K⁻¹ x=−J_c⁻¹ b₁ √(N/2), where J_c=8λI−Y_B A Y_B*≤8λI. For every retained unit register y the vector Cy is in T, orthogonal to that register output. The norm of their exterior product is therefore at least √(N/2)/(16D), bounded away from zero. This tests the full inverse before the cutoff (here all of K eventually survives, since K≥diag(A/2,4λI) by quadratic completion using Y_B A Y_B*≤2λI). The improvement comes from how the informative columns populate directions, not from deleting the interaction.

## Next decision · OPEN

Test the scale ||C|| comparable with λ on a positive fraction of the register. That scale is excluded by the current trace budget but compatible with YAY*≤2λI when Tr A is of order Dλ. Determine whether the exchange term must then be incorporated in the generator itself. Device and priority gates remain open.
