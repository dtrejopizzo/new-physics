# A necessary and sufficient residual test
## Record check
[Design](DESIGN.md), [screen](bibliography/), [allocation](../phase-1856-star-allocation/ALLOCATION.md), [harmonic bound](../phase-1857-fixed-budget/BUDGET.md), [pricing](../phase-1864-modular-escape/ENDPOINT.md), [compression](../phase-1869-active-classifier/LAW.md).

## RT1870A · PROVED · Exact dual gap
Use finite faithful d-edge stars with unrestricted local quadratic reports. Fix d=n+1≥2, m=M−L>0, 0<L<nm and T>M. Set

    r=√(L/(nm)), s=1+nr, H=ms²−M, k=T/(T+H), z=ks,
    U=T−M, b=(1−k)U=m[zs−(1+nr²)].

Use AC1869A coordinates. A projective optimal classifier e_j may be assumed after the dilation there (AC1869B). Put B_j=rI+(1−r)e_j, E_j=B_j/s. Write G_j(X)=P^(1/2) X Q_j^(−1/2), a positive invertible operator on Hilbert–Schmidt space. Let v_j=A_j+G_j² A_j. Then F=T−C is the minimum of

    Tr D + Σ ||G_j⁻¹(v_j−Z_j)||₂²,   D ≥ Z_j Z_j* for every j.

Indeed at fixed invertible allocation N the expanded loss in AC1869A gives gain Σ⟨v_j,(N_j⁻¹+G_j²)⁻¹v_j⟩ with left action of N_j. Splitting v_j into Z_j and its remainder turns this into the minimum of Σ Tr N_j Z_j Z_j* plus the residual squares above, by completing squares. The latter minimum extends continuously to all allocations by the strictly positive residual Hessian. Its maximum exists and equals F by density. At a maximizing allocation the unique minimizing Z yields a supporting linear objective maximized there: the directional derivative is Σ Tr δN_j Z_j Z_j* by continuity of the minimizer and the two trial inequalities. The linear maximum equals min Tr D under the displayed constraints by finite SDP duality (uniform allocation and sufficiently large scalar D are strictly feasible). Conversely every feasible pair bounds all allocations. This proves attainment of the dual.

For any minimizing pair put W_j=Z_j−A_j. Completing squares at trial kA_j and allocation E gives exactly

    F−kT = Σ Tr E_j(D−Z_j Z_j*)
          + Σ ||E_j^(1/2) Z_j−k E_j^(−1/2) A_j||₂²
          + Σ ||G_j⁻¹ W_j−(1−k)G_j A_j||₂².

Indeed Σ⟨A_j,E_j⁻¹ A_j⟩=s(m+L/r)=ms². The trial gain is 2kT−k²(ms²+U)=kT. Each term is nonnegative.

## RT1870B · PROVED · Necessity with two distinct norms
Vary matrix size, positive definite P, a projection partition e, and Y≥0 with Tr Y=m. Define

    R_j=(zI−B_j)Y B_j,    S(X)=P^(−1/2) X P^(1/2),
    δ=inf Σ [ 2||J_j||₁ + ||S(R_j+J_j)||₁ ] − b,

where the infimum includes arbitrary complex correction matrices J_j and all data just listed. Since Σ Tr R_j=b, the objective after subtraction dominates Σ||J_j||₁. No conditioning constraint is imposed.

If sup C=kH, take an approaching sequence. A gives Σ||D−Z_j Z_j*||₁→0 since E_j≥(r/s)I, and A_j−B_j Z_j/z tends to zero in Hilbert–Schmidt norm. All A_j,Z_j are uniformly bounded in that norm by M and the dual cost. Consequently

    M = (1+nr²) Tr D/z² + o(1),

by Σ B_j²=(1+nr²)I. Thus Y=m D/Tr D is eventually defined and differs from D/z² by o(1) in trace norm. By Hilbert–Schmidt product estimates J_j=W_j A_j*−R_j tends to zero in trace norm. Crucially, no similarity is applied to this error alone. Instead

    S(R_j+J_j)=(G_j⁻¹ W_j)(G_j A_j)*.

The last square in A and Σ||G_j A_j||₂²=U give summed trace norms at most (1−k)U+o(1). Hence δ=0.

## RT1870C · PROVED · Sufficiency by simultaneous repair
If δ=0 choose approaching data. Then Σ||J_j||₁→0 and the similarity norms sum to b+o(1). Start with A_j=B_j√Y, Z_j=z√Y. Append columns a_j,w_j to A_j,W_j with w_j a_j*=J_j and both squared Hilbert–Schmidt norms ||J_j||₁ by singular value splitting. Define

    C_j=a_j a_j*,    Y₀=Σ B_j⁻¹ C_j B_j⁻¹.

Append the root of B_j Y₀ B_j−C_j with W zero. The resulting score covariances are B_j(Y+Y₀)B_j. All added dual covariances D_j have total trace o(1) since Tr Y₀≤r⁻² Σ||J_j||₁ and ||a_j+w_j||₂²≤4||J_j||₁. Add zero scores with dual roots of Σ_i D_i−D_j. Rescale every column by √(m/Tr(Y+Y₀)). Products are now R_j+J_j times the common squared scale, tending to one as a scale factor. The shared dual trace tends to z²m. For the normalized seed the classifier succeeds with m by the pinching dual of AC1869B (positivity suffices). Hence M,L are exact.

Use ME1864Y on the rectangular columns with U fixed exactly, giving residual charge tending to b²/U. Its argument is blockwise for any finite d. The upper bound on rectangular gain follows by the square completion of A, so

    limsup F ≤ z²m+U−2b+b²/U=kT.

Compress by AC1869A, preserving budgets and only decreasing F. Thus δ=0 iff the harmonic bound is the finite matrix supremum. This does not exchange an infinite-dimensional optimum with finite approximants.

## RT1870D · PROVED · A test without seeds or corrections
For fixed size, P and e define the compact convex set of matrices K by

    ||K||∞≤2,   ||P^(−1/2) K P^(1/2)||∞≤1.

Then δ equals the infimum over size, P and e of

    m max_{K_j in this set} λ_min( Re Σ B_j K_j (zI−B_j) ) − b,

where Re is Hermitian part. Indeed the correction infimum is the norm whose unit ball is the convex hull of the two norm balls for 2||·||₁ and ||S(·)||₁. Its support representation under Re Tr K X uses the intersection of the two polar balls displayed above. Minimax for compact convex sets interchanges the normalized seed and independent contractions. Minimizing against Y gives the least eigenvalue. The identity tuple returns b before subtraction. Replacing 2 by 1 would lose the correction estimate in B.

Thus a uniform strictly positive improvement over the identity for every P and partition is equivalent to a strict finite matrix gap. The binary chain and the scalar threshold give zero by B and the prior constructions. For d≥3 strictly below threshold the sign of the infimum remains OPEN. A positive result for a fixed P or a fixed dimension cannot establish uniform improvement. No physical bandwidth bound or novelty conclusion follows.
