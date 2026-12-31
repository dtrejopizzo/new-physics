# CLOSED · Dual stability with exchanging register modes

## Record check

Reopen [1138-2](../phase-1138-tetrahedral-dual-rigidity/FINAL-MEMO.md) with a growing exceptional register. Unlike [1132B](../phase-1132-sparse-tilt-obstruction/FINAL-MEMO.md), do not require a reducing head cluster or a relative occupation threshold. [Checks](checks/) and [search](bibliography/) are separate.

## FDS1139A · PROVED · Exact resolved sectors

Use 1138A but require only a subspace B₀ of register B, dimension D−k with k=o(D), reducing G. On the complement allow arbitrary mixing between B₁=B minus B₀ and all first ports. Let F denote full collected odds, η=Tr F=o(1). Diagonalize on B₀ with odds f_j. On the complement write F_c for odds, N=I+F_c, H for the head inclusion, P for the B₁ projection. Retain indices j with D f_j≤√η, losing at most D√η indices. The truncated dephased experiment reduces by each B₀ occupation and total number. Select the sectors with j alone on B₀ and one complementary particle.

Scale each such sector by D/d where d=det(I−G). Put t_r=1−p(1+f_r) on B₀ and

    l_j=p(1+f_j)² + f_j Σ_{r in B₀} t_r = p+o(1).

For a complementary incident orthonormal list U let T_U=I−pU*NU and define

    K(U)=det(T_U) F_c + p NU adj(T_U) U*N,    K(empty)=F_c.

For an optional unit head h the exact scaled conditional output is

    l_j K(h) + f_j Σ_{b in B₁ basis} K(h,b).

Indeed register input r in B₀ contributes t_r f_j plus the extra p(1+f_j)² when r=j by the one-count determinant update. Input b in B₁ leaves the B₀ count to the sea. Conditional product structure follows from the reducing split and the uniform register mixture. Head inputs are averaged linearly with the retained weights of 1138A. No coherent comparison is pinched here.

## FDS1139B · PROVED · Relative errors

Write W,D_i for the scaled mean and scores in one retained sector. Put m=a+b_abs for total retained mass (a=3/4 and b_abs the absent weight of 1135B), T_H=I−pH*NH and

    λ_j=l_j + f_j Σ_{b in B₁ basis} (1−p b*Nb),
    U=√(paλ_j/3) NH,    V=N P N.

Uniformly in retained sectors,

    W=β_j F_c+UU*+p f_j θ V+E,
    D_i=c U C_i U*+E_i,     θ=b_abs+a Tr(T_H)/3.

Here β_j is the mean coefficient of F_c from the determinants in A, bounded above and away from zero since l_j→p, all determinants stay positive and k f_j=o(1). For W₀=β_j F_c+UU*+p f_j θ V one has

    −Cη W₀ ≤ E,E_i ≤ Cη W₀.

Indeed the diagonal cofactors of each pair are t_b and t_h. The first contributes the displayed head terms, and the second gives θ for the mean and O(η) for scores since absence and presence separately have zero signed mass. Signed determinant coefficients are O(η) by the same cancellation at F_c=0 and bounded total weights. Mixed cofactors for either moment are p² f_j times

    N H A H* N P N + its adjoint,

where A is the bounded head moment on three rails. Since ||H*NP||≤η, their quadratic forms are bounded by Cη f_j ||H*Nx|| ||PNx|| on x, giving the claim by the two displayed positive updates. In particular W≥c₀ gI for g=min spec G, Tr W=O(1), U*U→κI with κ=p²a/3, and ||W−UU*||=o(1). Also W≥(1−O(η))UU*. All errors remain in the exact optimization.

## FDS1139C · PROVED · Stability of four contacts

Let Λ be the exact optimal dual of this scaled sector, as in 1137A. For real reports x, z=||x||², put

    A(x)=Λ+zW−2Σ x_i E_i,    K(x)=[U*A(x)⁻¹U]⁻¹.

On any fixed compact annulus away from zero A(x)≥c W eventually. The exact reduced constraint is K(x)≥2c Σ x_i C_i by constrained minimization. Define K₀(z) using Λ+zW instead. On the annulus K(x)−K₀(z)=O(η) with two derivatives. To verify boundedness first note that the optimum trace has limsup ≤3κr²: for every POVM the score errors cost O(η Tr W) on the cube, while the remaining objective is majorized by r²UU*/(1−O(η)) using W≥(1−O(η))UU* and the angular bound. Here r=2c/√3. Thus K₀ is bounded by testing J=U(U*U)⁻¹. Conjugate A by W^(−1/2). Its inverse in those coordinates and the inverse without errors are bounded by constants on the annulus. Their difference through two derivatives is O(η) by the resolvent identity, since the conjugated perturbation and derivatives are O(η). Sandwich by W^(−1/2)U of bounded norm and invert the three-by-three compression, uniformly separated from singularity by the K₀ bound. This proves the derivative estimate.

For clarity, K₀(z)−zI need not increase exactly. Instead K₀(z)−(1−Cη)zI increases by the same variational argument as 1138B. Its upper bound is J*ΛJ+o(1) on compact positive intervals. At the four reports rn the exact constraints imply the same limiting inequalities as 1138B since K−K₀=o(1). The frame trace forces J*ΛJ→r²I and K₀(r²)→2r²I. Monotonicity then gives K₀(z)→(z+r²)I for z≥r². The holomorphic kernel comparison of 1138B applies unchanged to K₀, giving convergence with two derivatives for all compact positive intervals. Consequently the exact reduced minimum eigenvalue has the four uniformly curved neighborhoods of 1138C. Uniformity over j follows by applying this argument to any sequence of retained indices.

## FDS1139D · PROVED · Aggregate before comparing preparations

Suppose positive linear contrast with upper edge o(log(1/δ)). As in 1138D, g=δ^{o(1)}, M=D²=O(log(1/δ)), and near optimizers have truncated deficit O(δ). Thus the sum of scaled sector deficits is O(Dδ), since d→1. For ε≤z≤3 the normalized slack proof of 1138D applies with A(x) in place of A_z and the exact reduced minimum eigenvalue. The contact subspaces are ran(A(x)⁻¹U). Transport from x to y by A(y)⁻¹A(x) has error O_ε(||x−y||/g) by B. With s=√δ the integrated perpendicular trace outside the four center ranges per sector, summed over retained j, is bounded by

    O_ε(Dδ/(gs) + Dδ/g + s D(M+3+k)/g²)=o(D).

This uses the trace of the compressed POVMs and does not require each scaled deficit to be small separately. Each sector has at most twelve center dimensions. Project their first-port components into the selected tail and take the span over all j. Its dimension is at most 12D, so by the first marginal the normalized informative mass captured is ≤12D/M. Indeed projection of each tail column onto its sector centers is bounded by projection onto this common tail span. The missing register indices cost at most k/D+√η by the other marginal. Hence q≤ε+o(1) by splitting the informative isometry into retained and omitted parts and using bounded reports (equivalently apply the triangle inequality to the square root of the second moment). Let ε decrease to zero. The coherent increment bound of [1109D](../phase-1109-false-tail-floor/FINAL-MEMO.md) contradicts linear contrast.

Thus S=Ω(M) and R_edge=Ω(log(1/δ)) by [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) and the contradiction above. The assumption concerns an invariant subspace, not just the rank of a cross block. For example k=floor(√D) arbitrary register coordinates can mix with the entire first bank while all remaining register modes have odds D⁻³. Choosing distinct complementary eigenvalues between D⁻³ and 2D⁻³ and a full Fourier eigenbasis gives no complementary eigenvector confined to the register, with dilution and the leakage floor of 1112D satisfied.

## Next decision · OPEN

A positive fraction of unsupported register coordinates can retain order-one informative mass. Determine whether several reducing blocks containing both first and register modes can replace pure register flags. Extensive irreducible exchange, hardware and priority remain open.
