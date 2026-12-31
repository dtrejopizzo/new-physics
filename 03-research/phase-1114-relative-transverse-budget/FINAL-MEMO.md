# CLOSED · Keep the transverse columns

## Record check

Reopen [1113-2](../phase-1113-multiscale-odds-filter/FINAL-MEMO.md). Instead of deleting directions independently in each spectral interval, keep all tail directions in the filter and charge their coupling to the other banks. [Screen](bibliography/) incomplete. [Checks](checks/) test scalar and matrix estimates.

## RTB1114A · PROVED · Two sufficient budgets

Use 1113 notation including l=log(2+D), η l→0, A=F_TT, α=min spec A and F=G(I−G)⁻¹. Write X=(P_H+P_B)F|_T and P_j for the spectral projections of A on [2^j,2^(j+1)). Assume either

    l ||X A⁻¹|| → 0,     or     Σ_j 2^(−j) ||X P_j||_HS / √M → 0.

No count of occupied scales is needed. Linear optimal source coherence contrast still requires S=Ω(M) and R=Ω(log(1/δ)). The matched fixed-band order is attainable. These are sufficient conditions, not asserted necessary. They allow spectra with all M modes on distinct scales. Neither covers arbitrary transverse mixing.

## RTB1114B · PROVED · Exact factorization

Keep B₀ from 1113B with u=√(η/l), so ||F|_B₀||≤u/D and its discarded dimension is o(D). Write J₀ for exterior inclusion of T ⊗ B₀. For Y=W or any D_i in the truncated dephased model of [1112](../phase-1112-extensive-noise-filter/FINAL-MEMO.md),

    D Y J₀ = (a_Y J₀ + E_Y)(A ⊗ I) + L_Y(X ⊗ I),
    ||E_Y||=O(η+u),       ||L_Y||=O(1),

where a_W=a₀ from 1112 and a_Di=0. The coefficient D on the left is the register dimension.

To verify the second term use the exact odds formula of 1113C. At fixed h (or absent h) and register basis b let U contain the occupied columns, N=I+F, C=I−pU*NU and B_b=F+pNU C⁻¹ U*N. On x∈T,

    B_b x = A x + R_b Xx,       R_b z = z + p N U C⁻¹ U* z.

All R_b are uniformly bounded since ||F||=o(1). The Ax part of the exterior product gives the first term exactly by the averaged second-factor estimate of 1113C; that calculation uses only y∈B₀. For the remaining part, on y∈B₀ write

    det(C) B_b y = p N U adj(C) U* y + O_op(u/D).

Indeed Fy and (N−I)y are both this small. After summing over b (the factor D cancels averaging), the errors cost O(u) in tensor operator norm even with R_b on the first factor. The leading term before applying fixed N to the second output has form

    Σ_b R_b ⊗ (c |b⟩ + d_b |h⟩) ⟨b|,

where c is bounded and d_b=p²⟨h,Fb⟩, with the h term absent for register alone. The b outputs are orthogonal, giving norm at most |c| sup ||R_b||. The h outputs cost at most ||d||₂ sup ||R_b|| by Cauchy–Schwarz on the input blocks, and ||d||₂≤p²||F||. Exterior multiplication, the vacuum determinant factor and the finite rail combinations preserve uniform bounds. This proves the factorization including all higher orders in G.

## RTB1114C · PROVED · Trace cost

Use V₀=(I ⊗ P_B₀)V and Z of 1113D with A'=A ⊗ I, a=α. Only o(D) squared Hilbert–Schmidt mass is removed. We need ||(X ⊗ I) Z||₁=o(αD). Under the first budget this follows immediately by factoring through A'Z and applying the threshold-mask bound of 1113D.

For the second, write V_s=exp(−sA')V₀. Then ||V_s||_HS≤√D and

    ||(X ⊗ I)V_s||_HS ≤ √(D/M) ||X exp(−sA)||_HS

by the tail partial trace of VV* and right tensor compression. More explicitly, V₀ is a projection on the output register commuting with the operators on T, hence it only reduces the squared norm. Integrating the product of these Hilbert–Schmidt estimates in Z gives

    ||(X ⊗ I) Z||₁ ≤ (2αD/√M) Σ_j 2^(−j) ||X P_j||_HS.

Here the triangle inequality splits the exponential by the P_j and integration costs at most 2^(−j) on each. Thus B yields exactly the trace errors o(α) of 1113D since (η+u)l→0. The same valid attenuation, dephased deficit and coherent pairing give α=O(δ) for linear contrast. The interpolation and restricted Fourier arguments of 1109B and 1107 MAC2 give the two conclusions as in 1113D.

## RTB1114D · PROVED · Stress family and failure of the budgets

Let λ_j=2^(−M−j), 1≤j≤M, and choose A diagonal with these entries. Let v be a unit vector with nonzero components throughout H and B. Take X=v c* A, with c_j=1 on the first floor(M^(1/3)) directions and 1/M elsewhere. On H plus B take the remaining diagonal block of F to be 4λ₁ I. The Schur complement there is at least 2λ₁ I since Σ λ_j |c_j|²≤2λ₁. In fact F≥diag(A/2,0) by the same estimate, and F is bounded below by a constant times λ_M I: subtract λ_M I/4 and use (A−λ_M I/4)⁻¹≤(4/3)A⁻¹. Its trace is O(D λ₁). The second budget costs at most (M^(1/3)+1)/√M, while the first fails. All M scales are occupied and all tail directions couple to the same vector. No proper spectral subset of the tail is decoupled from H. Taking c_j=1 throughout instead preserves positivity but defeats both budgets. That failure concerns the estimates only.

To realize these matrices, set G=F(I+F)⁻¹. Its minimum eigenvalue is at least a constant times λ_M and its maximum tends to zero. Use the interval construction of 1112D with k=ceil(8(K+log(1/δ))) and the enlarged carrier of 1109E. Its initial sea compression ≤4^(−k) lies below every target eigenvalue. In the additional negative-frequency directions of 1112D mix each pair to its target using squared weight (target−initial)/(additional−initial). These weights are o(1), retaining band compression ≥1/4. Rotate the equalized frames to obtain G. This construction prices the aperture but not implementation bandwidth. The example verifies admissibility of the hypotheses; matching gain for the class already follows from the scalar example of 1112D.

## Next decision · OPEN

Can a filter incorporate the common leakage vector for c_j=1 on every scale without paying the sum of its absolute contributions? This stress family has transverse rank one despite the failure of both budgets. Priority, hardware and unrestricted supplies remain open.
