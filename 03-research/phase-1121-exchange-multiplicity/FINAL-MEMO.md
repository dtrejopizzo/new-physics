# CLOSED · Strong exchange with repeated tail levels

## Record check

Reopen [1120-2](../phase-1120-distributed-register-coupling/FINAL-MEMO.md). Keep the entire first variation, including the term that survives on two-register inputs in [1119B](../phase-1119-full-register-wedge/FINAL-MEMO.md). [Checks](checks/) concern finite identities. [Priority screen](bibliography/) incomplete.

## EXM1121A · PROVED · Regime

Use the equalized source contrast model with M=D². Write T=L⊗B₁, where L,B₁ and the register B₂ each have dimension D, with B₁ identified with B₂. Use the odds F of 1118, A=diag(a_j)⊗I, λ=max a_j, and

    Y_B = y* ⊗ I,     C=A Y_B* = c ⊗ I,    c_j=a_j y_j.

Keep YAY*≤2λI, the column norm cap, Tr G=o(1), and min a_j≥2D³λ². No smallness of ||C||/λ is required. We impose either of these two conditions:

* The partial trace of VV* over B₁ on L⊗B₂ has norm o(1).
* The maps Y_H restricted to each level of L vanish on a common subspace of B₁ of codimension o(D).

Then linear source coherence contrast requires S=Ω(M), R=Ω(log(1/δ)). This concerns strong relative exchange. Absolute noise still tends to zero. No generic multiplicity or orientation claim is made.

## EXM1121B · PROVED · Physical two-electron generator

On the orthogonal sum (T⊗B₂) ⊕ ∧²B₂ define the self-adjoint operator

    K = [ A ⊗ I      N*    ]
        [ N           8λ I  ],      N(x ⊗ b)=(C* x) wedge b.

The off-diagonal block in the reverse direction sends u wedge v to Cu ⊗ v − Cv ⊗ u. These are physical orthogonal sectors, with the first identified by x tensor b ↦ x wedge b. On their inclusion J the truncated dephased columns of [1112B](../phase-1112-extensive-noise-filter/FINAL-MEMO.md) obey

    D O J = a_O J K + L_O [(Y_H A ⊗ I),0] + O_op(Dλ²),

where O is W or any signed D_i, a_W stays positive and bounded, a_Di=0, and L_O are bounded. Indeed on T⊗B₂ use 1119B with x_B=0. On u wedge v its two contributions are Cu wedge v and u wedge Cv, plus 8λ u wedge v. Equivalently apply that tensor calculation to the antisymmetric lift (u tensor v−v tensor u)/2, of bounded norm. Thus the estimate is uniform on superpositions. Only the exchange part is included exactly here. The covariance expansion still has the displayed quadratic remainder.

Split B₁⊗B₂ by swap. In the symmetric sector K is diag(a_j) on L tensored with identity. In the antisymmetric sector, identifying normalized antisymmetric tensors with normalized exterior vectors, K is

    K₋ = [ diag(a_j)   √2 c ]
         [ √2 c*        8λ  ]

tensored with identity on antisymmetric pairs. This follows because the wedge map kills the symmetric part and multiplies normalized antisymmetric tensors by √2. Since Σ a_j |y_j|²≤2λ, completing the square gives K₋≥diag(diag(a_j)/2,0) and K₋ is strictly positive. More explicitly K₋≥diag(diag(a_j)/4, 8λ/3) by using three quarters of the upper diagonal and bounding the Schur cost by (8/3)Σ a_j |y_j|². Thus min spec K≥D³λ²/2.

## EXM1121C · PROVED · Remove only the head-sensitive pairs

Use one orthonormal level eigenbasis for each scalar matrix in B. For each eigenvector with tail coefficients z_j, define the head map on one register copy

    H_z u = Σ_j z_j a_j Y_H(e_j ⊗ u).

Keep only pairs in ker H_z tensor ker H_z within its swap sector. This projection commutes with swap within that level and reduces K. On the retained space the signed first-order columns vanish. The extra last coordinate of an antisymmetric eigenvector contributes no head term.

Embed V in the first physical sector. Under the first hypothesis, for each z the lost squared Hilbert–Schmidt mass is ≤3/D+3ε, where ε=||Tr_{B₁} VV*||. Indeed before swap projection, contraction by z* on L gives first and second one-particle densities bounded respectively by I/D and εI, using Tr_{B₂} VV*=I_T/D. The complement of the two kernels is bounded by the sum of the two one-factor bad projections, each of rank at most three on its own factor. This complement commutes with swap, so projecting to a swap sector only decreases the bound. Summing over 2D+1 scalar eigenvectors gives o(D).

Under the second hypothesis use the same common kernel subspace for every z. Before the split both register marginals equal I, by the partial traces of [1084 FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md). Loss on either factor is at most the common codimension. The common pair projection commutes with both swap and level changes, so the total loss is o(D) for any orientation. Denote the retained column map by V₁. In both cases ||V−V₁||_HS²=o(D).

## EXM1121D · PROVED · Decision

Let a=min spec K. On the physical sum use Z=2a∫₀^∞ exp(−sK)V₁V₁*exp(−sK) ds. This is a positive contraction of trace at most D, supported in the retained reducing space. For Z'=JZJ* one obtains

    ||{W,Z'}−2a_W a JV₁V₁*J*/D||₁ + Σ_i ||D_i Z'||₁ = O(Dλ²)=o(a).

Indeed {K,Z}=2a V₁V₁* and the head term vanishes on Z. As in 1112C, attenuate by I−sZ' and report zero on failure. With q=Tr(JV₁V₁*J*Q)/D the linear change is 2s a_W a q−s o(a), the quadratic cost at most O(s²a) by Tr W Z'²≤Tr W Z', and a small constant times q as s yields dephased deficit ≥c₀ a q²−o(a). The coherent increment is O(t√q)+o(t) by the retained column error, moment Cauchy–Schwarz and dilution as in 1119D. Therefore a=O(δ) is necessary for linear contrast. The lower bound in B and [1109B](../phase-1109-false-tail-floor/FINAL-MEMO.md) give R=Ω(log(1/δ)). [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) gives S=Ω(M).

## EXM1121E · PROVED · Equal strong singular directions

Let λ=2^(−D²), a_j=λ 2^(1−j), y_j=1/2. On level j let Y_H be one half a fixed unit head vector times the jth coordinate functional. Its kernels have trivial common intersection. The column cap holds and ||Y A Y*||≤Σ a_j/2≤λ. The trace and minimum conditions hold eventually. Every one of the D singular values of C equals ||c||≥λ/2, so no removal of o(D) register directions makes the 1120 remainder estimate small.

Choose V f_j=e_j tensor D^(−1/2) Σ_i e_i tensor e_{i+1} with cyclic indices. This matrix-unit orientation is allowed by [1116D](../phase-1116-weyl-row-filter/FINAL-MEMO.md). Both partial densities in C are I/D on the paired level and register. For D>2 the pair has zero swap expectation because a shift and its inverse have disjoint graphs. Thus both symmetry sectors carry half the mass. The positive-band realization follows from 1112D: F≥diag(A/2,2λI) by completing the square using YAY*≤λI. Its smallest eigenvalue after conversion to G exceeds the initial leakage 4^(−k) for k=ceil(8(K_ports+log(1/δ))), K_ports=M+3+D, and its maximum tends to zero. The prescribed compression and equalization therefore fit the same construction. This realizes the hypotheses, not a finite-shot hardware claim.

## Next decision · OPEN

Test sensitivity to lifting the repeated levels or replacing the register coupling by different matrices at each level. The split need not survive these changes. Strong absolute noise, hardware and priority remain open.
