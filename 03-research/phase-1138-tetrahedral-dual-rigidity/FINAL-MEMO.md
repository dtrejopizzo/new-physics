# CLOSED · Tetrahedral rigidity for coupled first ports

## Record check

Reopen [1137-2](../phase-1137-dual-radius-localization/FINAL-MEMO.md) without rail sign symmetry. Keep the angular equality calculation of [1136A](../phase-1136-radial-spectral-cone/FINAL-MEMO.md). [Checks](checks/) cover finite curvature identities. [Search](bibliography/) incomplete.

## TDR1138A · PROVED · Centered finite-rank experiment

Take the matched [1109](../phase-1109-false-tail-floor/FINAL-MEMO.md) equalized experiment with arbitrary FTS5 orientation and dilute collected sea Tr G=o(1). Assume only that register B reduces G. The first ports may have arbitrary complex correlations and arbitrary positive spectrum. Use the [1135B](../phase-1135-radial-record-factorization/FINAL-MEMO.md) truncation and one-first, one-register sector. The register still supplies the common factor R_B≥c₀ I/D. Let H embed the three heads, F be first-port odds, N=I+F, d=det(N)⁻¹, T=I₃−p H*NH, a,b the head and unselected weights. Put

    U=√(dpa/3) NH,   β=d(b+a Tr T/3),   W=βF+UU*,
    e_i=(dac/3) Tr(T C_i)/β,    B_i=c C_i−e_i I₃,

where i runs over the three pairs and c=1/8. By the rank-one update on an incident head Hz the first density is d[(z*Tz)F+p NHzz*H*N] for unit z. Linearity gives precisely W and signed moments D_i=e_i W+U B_i U*. In particular e=o(1), β is bounded above and away from zero, and U*U→κ I₃ with κ=pa/3>0. Translating reports to x=original report−e changes payoff by a constant and replaces the scores by U B_i U*. All real reports give the same optimum as the translated cube by clipping in original coordinates.

## TDR1138B · PROVED · Rigidity of the matrix dual

Use the supporting-functional argument of 1137A for the centered first experiment. Its optimum equals the minimum trace of Λ satisfying

    Λ+||x||²W ≥ 2 U B(x) U*,    B(x)=Σ x_i B_i

for every real x. Thus Λ≥0. For z>0 write

    A(z)=[U*(Λ+zW)⁻¹U]⁻¹,    J=U(U*U)⁻¹.

Minimizing the quadratic form of Λ+zW subject to U*v=y gives y*A(z)y by the normal equations, with minimizer (Λ+zW)⁻¹U A(z)y. Consequently the constraints at positive radius are exactly A(||x||²)≥2B(x). Also A(z)−zI is positive and increasing in Loewner order: its quadratic forms are infima of the increasing functions v*(Λ+zβF)v under that same constraint. Testing v=Jy gives

    A(z)−zI ≤ J*ΛJ + zβ J*FJ.

Let r=2c/√3. By 1136A, ||B(x)||≤(r+||e||)||x||. Hence (r+||e||)²UU* is dual feasible and limsup Tr Λ≤3κr² for any optimal sequence. Since J*J→I/κ, limsup Tr J*ΛJ≤3r². For the four unit vectors w=v/√3 of 1135A let n have components v_i v_j/√3. At x=rn the unit w attains eigenvalue r for c Σ n_i C_i, giving

    w*[A(r²)−r²I]w ≥ r²−o(1).

The four projectors sum to 4I/3. The trace bound and the preceding upper estimate imply equality in each limiting direction for J*ΛJ. In fact J*ΛJ→r²I: along any convergent subsequence with limit L, feasibility implies L+r²I−2rc Σ n_i C_i≥0 and this matrix has zero form on w. Thus Lw=r²w for every w, and they span. The positive difference between the upper estimate and A(r²)−r²I has vanishing trace by the same frame identity. Monotonicity now gives A(z)→(r²+z)I for every real z≥r².

This convergence holds with two derivatives on every compact positive interval. Indeed on Re z>0 the compressed inverse U*(Λ+zW)⁻¹U has strictly positive real part. On any compact set that real part dominates a fixed positive multiple of U*(Λ+W)⁻¹U by the kernel comparison of 1137B applied to W^(−1/2)ΛW^(−1/2). The latter is uniformly positive by the upper estimate for A(1). Thus A is holomorphic and locally uniformly bounded. Every subsequential analytic limit agrees on z≥r² and hence everywhere by the identity theorem. Cauchy estimates give the derivative claim.

## TDR1138C · PROVED · Four contact neighborhoods

On ε≤||x||²≤6 for fixed 0<ε<r²/2 consider the smallest eigenvalue f(x) of A(||x||²)−2B(x). Its nonnegative limit is r²+||x||²−2 λ_max(c Σ x_i C_i). By angular equality its only zeros are the four rn. There the top angular eigenvalue is simple, with other two eigenvalues −r/2 at unit n. The limiting Hessian of f is 2 radially and 4/3 in both tangent directions. Indeed for a unit tangent h, sign conjugation reduces to the all-positive vertex where Σ h_i=0 and ||Σ h_i C_i w||²=1/3. The first-order eigenvector correction divides the perpendicular perturbation by the gap 3r²/2 at rn, giving second derivative 2c²/(3·3r²/2)=1/3 for the top eigenvalue. Homogeneity makes mixed radial derivatives vanish.

On small fixed disjoint balls around these vertices the limiting eigenvalue stays simple. The implicit function theorem on the characteristic polynomial and B give uniform convergence of the first two derivatives there. Each ball therefore has an interior minimizer x_j and uniformly positive Hessian eventually. Since f≥0, f≤s implies distance O(√s) to one of these four centers for small s. Outside the balls compactness gives a fixed positive lower bound. This argument needs neither exact saturation nor analyticity at radius zero.

## TDR1138D · PROVED · Aperture consequence

For A_z=Λ+zW and S(x)=A_z−2UB(x)U*, normalized slack A_z^(−1/2) S(x) A_z^(−1/2) is identity off ran(A_z^(−1/2)U). On that range it is unitarily equivalent to A(z)^(−1/2)(A(z)−2B(x))A(z)^(−1/2), by the polar decomposition. Thus at z≥ε within the translated cube its minimum is ≥c_ε f(x), by B and compactness. The bound 6 covers the cube eventually. As in 1137C, with g=min spec G,

    S(x) ≥ c_ε g f(x) I,    S(x) ≥ c_ε g P_{ran(A_z⁻¹U) perpendicular}.

Suppose linear contrast with upper band edge o(log(1/δ)) along a subsequence. Then g=δ^{o(1)} by 1109B and M=D²=O(log(1/δ)) by [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md). Coherent near optimizers within o(δ) have truncated dephased deficit h=O(δ). The sector reduces, so its integrated slack against R_B is ≤h. Take s=√δ. On f>s and z≥ε the trace mass of the compressed POVM is O_ε(Dh/(gs)). Elsewhere on z≥ε, transport ran(A_z⁻¹U) to the nearest center radius squared y via A_y⁻¹ A_z. Its deviation from identity is O_ε(√s/g). Thus outside the span of the four center ranges tensored with the register, integrated perpendicular trace mass on this latter region is

    O_ε(Dh/g + s D(M+3)/g²)=o(D).

The span on first ports has dimension ≤12. The first marginal of V therefore puts at most 12/M normalized mass there. Splitting V as in 1137C bounds its normalized centered report second moment by ε+o(1). Let ε decrease to zero. The original second moment also tends to zero since e=o(1). The coherent increment is o(δ) by 1109D, a contradiction.

Accordingly linear matched contrast requires S=Ω(M), R_edge=Ω(log(1/δ)) for arbitrary first-port mixing with a reducing register. This is an asymptotic necessity for this source comparison. The four centers localize significant reports, without claiming that four outcomes implement the full optimal POVM.

## Next decision · OPEN

Allow register exchange. The signal update now occupies a growing two-particle space, so four angular neighborhoods alone may leave too many independent radial directions. Determine whether the register marginal or a matrix trace estimate controls that growth. Hardware, non-dilute seas and independent priority remain open.
