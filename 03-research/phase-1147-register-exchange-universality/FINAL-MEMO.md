# CLOSED · Leading frontier under arbitrary register exchange

## Record check

Reopen [1146-2](../phase-1146-fourth-direction-frontier/FINAL-MEMO.md) without comparing full noisy experiments. Use [FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) partial densities. [Checks](checks/) test finite coefficient identities. [Search](bibliography/) incomplete.

## REU1147A · PROVED · Statement

Use 1146A including dilution and M=D². Only require the three-dimensional head to reduce G. Its internal covariance is arbitrary. On the remaining space E=T⊕R (selected tails and register) allow arbitrary exchange. Put F=G_E(I−G_E)⁻¹, N=I+F, L=F_TT, where subscripts denote compressions. With A,B,r,b,t,V as in 1146, define

    Φ(L)=max_{||Y||≤1} [At Re Tr(V*Y)−B Tr Y*(L tensor I_R)Y]/D.

Then Δ=Φ(L)+o(t). Equivalently one may use the odds of the compressed tail covariance alone. Thus the clean-fraction criterion of 1146C holds for that covariance, regardless of how strongly the register mixes with tails. The statement is additive at scale t, without relative control of smaller gains.

## REU1147B · PROVED · Full exterior price and attainment

Use J(x tensor y)=x wedge y on E, and V_e=JV using the ordered inclusion. Let W₂ be the truncated dephased mean with head vacuum and two E particles. Write d=det(I−G_E), m₀ for the head vacuum mass, and t̄ for the register average of 1−p⟨j,Nj⟩. Exactly,

    W₂=m₀ d [t̄ ∧²F + (p/D) J(F tensor N P_R N)J*].

Indeed the register input is uniform and independent of the head after truncation. Expand the rank-one update for each j as in 1127A. We have d→1 and m₀→1−ap. Signed moments on this sector equal z_i W₂ for a constant vector z=o(1), since residual head vacuum gives traceless scores and the residual error tends to zero.

For a near-optimal record compress the fourth character of 1146A to this entire exterior sector, obtaining a contraction Y_e. Its overlap with V_e gives the same linear response. On the shrinking vertex balls the squared distance to z is at least (r−o(1))². Constant-report completion on this reducing sector therefore charges at least (r−o(1))² Tr Y_e*W₂Y_e.

Conversely every contraction Y_e can be used with the exact dephased optimum on the one-head, one-E sector. Here are the details for a non-scalar head, added after the initial scalar design. The sector moments factor into one-head moments times a common positive E one-count state. The latter need not commute with P_R. An optimal head-only POVM tensored with identity is optimal by partial expectation. Dilate it by an isometry L_h into a report space with multipliers x_i. As dilution tends to zero, its normalized head experiment tends to the tracial tetrahedral one, so the three columns l_j obey 1146A's ball alignment in ordinary norm. The vector w₀ equal to v_1 l_1 on each vertex ball and zero elsewhere has norm tending to one and is asymptotically orthogonal to all l_j. Indeed the four ball masses of l_1 tend to 1/4 by the three pair orthogonalities and normalization (the three nonconstant sign characters sum to zero in expectation). Project w₀ off the three columns and normalize to obtain w. Then for complementary i,j,k,

    ⟨w,x_ij l_k⟩=b+o(1),     ⟨w,||x−z||² w⟩=r²+o(1).

Keep L_h tensor I_E on the one-head sector in question. Map a vector u in the head-vacuum two-particle sector to w tensor Y_e* u in the register part of the dilation, plus (I−Y_e Y_e*)^(1/2)u in a separate summand reporting z. These images are orthogonal to the head images and preserve norms. The resulting POVM is even since both sectors have total count two. Its head compression is unchanged, with exact vacuum regret (r²+o(1)) Tr Y_e*W₂Y_e. Other sectors retain their optima. The captured cross follows from the displayed complementary moments and 1146A. Taking Y_e=0 already gives Δ≥−o(t). Hence for near optimizers and for maximizers below the charged trace is O(t). We obtain

    Δ=max_{||Y_e||≤1} [At Re Tr(V_e*Y_e)/D − r² Tr Y_e*W₂Y_e]+o(t).

## REU1147C · PROVED · Uniform finite-rank stability

If 0≤S≤L and rank(L−S)≤D then Φ(S)−Φ(L)=o(t), uniformly in both spectra. To prove it scale by t and write K=B L/t or B S/t. The normalized maximum has dual

    inf_{Λ>0} [Tr Λ + (A²/4) Σ_j ⟨Vq_j, ((K+λ_j I)⁻¹ tensor I_R)Vq_j⟩]/D

for Λ on the input register with orthonormal eigenvectors q_j and eigenvalues λ_j. Indeed introduce Λ≥0 for Y*Y≤I and maximize the unconstrained column quadratics. There is no gap: the concave value as a function of the positive definite right side of the constraint has a supporting functional at I, positive by monotonicity, yielding this multiplier by homogeneity of the constraint perturbation (equivalently insert Y*Y+εI into the supporting inequality and let ε decrease). Adding εI to a semidefinite multiplier raises its dual value by at most ε after normalization.

Fix ε>0. Round all eigenvalues upward to a mesh of step ε starting at ε, increasing the normalized dual by at most ε since inverse terms decrease. For each fixed mesh point λ≤1/ε the resolvent difference is positive, rank ≤D by the inverse identity, and norm ≤1/ε. Summing over the columns assigned this point is bounded after division by D by the full marginal trace, at most D/(Mε). All larger eigenvalues together cost at most ε by isometry. Thus evaluating the S dual at rounded near minimizers for L gives a difference bounded by O(ε+1/(Dε³)); take D large then ε small. This works even when the perturbation is much larger than t.

## REU1147D · PROVED · Sandwich

For the upper bound let S=L−F_TR F_RR⁻¹ F_RT. Positivity gives F≥S⊕0 by completing the square (strict positivity by interval leakage). Define

    Y=(P_T tensor P_R N)J*Y_e

with target T tensor R. Its norm is ≤1+O(||F||) since the unperturbed ordered projection of J* is contractive. Its overlap divided by D differs from that of Y_e with V_e by O(||F||). The positive second term of W₂ charges at least m₀dp/D times Tr Y*(S tensor I)Y. Rescaling Y to a contraction costs o(t) in the response and decreases this penalty. Therefore Δ≤Φ(S)+o(t)=Φ(L)+o(t) by C.

For the lower bound take an optimizer Y of Φ(L). Project its register output onto Gd, the spectral space of F_RR below ε_D/D with ε_D=√(Tr F). This loses o(D) register directions by trace, hence o(t) in response by the second marginal of V, and cannot increase cost. Write Y₀ for the resulting map, Z=JY₀ and E₀=Tr Y₀*(L tensor I)Y₀=O(Dt). On this ordered domain J*Z=Y₀−swap(Y₀). Thus

    Tr Z*(∧²F)Z ≤ 2(ε_D/D) E₀,

by the tensor square formula and the squared triangle inequality. For the other term apply F^(1/2) tensor P_R N to J*Z. The direct part has squared HS norm ≤(1+||F||)² E₀. The swapped part has squared norm ≤(ε_D/D)||F|| E₀ since P_T F P_R F P_T≤||F|| L on tails. The triangle inequality gives a total ≤(1+o(1)) E₀. Substitution into B gives Δ≥Φ(L)−o(t).

Finally the odds of G_TT equal L−F_TR(I+F_RR)⁻¹F_RT by block inversion of I+F. This correction has rank ≤D, so C proves A. The scalar transition 4/39 persists for isotropic compressed tail odds.

## Next decision · OPEN

When the head itself exchanges with the rest, the constant-report sector need not reduce. Determine whether an approximate fourth-character completion can be made relative to the actual optimal head-tail dual. This theorem does not settle the fully shared Fourier ladder of 1145. Hardware and priority remain open.
