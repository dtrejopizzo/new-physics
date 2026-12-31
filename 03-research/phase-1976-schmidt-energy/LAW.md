# Two-copy energy and thermal information loss
## Record check
[Design](DESIGN.md), [priority screen](bibliography/), [1975 A–E](../phase-1975-thermal-roof/LAW.md), [1973 C](../phase-1973-lacunary-converse/LAW.md). The energy is an auxiliary positive quadratic form. Neither a physical second input nor an extra memory resource is assumed.

## SE1976A · PROVED · Linear optimization
Use the n-spin prefix of 1975, R=(1−p)/p>1, s=√R, w_j=2^(−j), B=Σ w_j |0〉〈1|_j. Identify matrices M with vectors on output ⊗ conjugate input by their entries in the energy basis. The Hilbert norm is Hilbert–Schmidt. Set

    D M=M B−s B M,    G M=B* M−s M B*,
    H=D*D+G*G,        E(M)=〈M,H M〉.

Here the stars on superoperators denote Hilbert adjoints. In particular ||G M||₂=||D(M*)||₂. Minimize Tr(H Ω) over bipartite densities of Schmidt number ≤d with input marginal ρ transpose, the thermal product from 1975. Call the answer J_n(d). Equivalently Ω is a mixture of normalized matrices of rank ≤d with mean M*M equal to ρ. This follows from the definition of Schmidt number and singular value decomposition. Compactness follows from the finite-dimensional convex hull of the compact rank-constrained unit sphere image. The same bounds below also hold with output marginal additionally fixed to ρ.

    F_n(d)/2 ≤ J_n(d) ≤ R F_n(d).

Thus for any d and any n, the two-copy optimization is linear in Ω with convex constraints. Schmidt number membership remains a substantive constraint. The proof does not assume tractability.

## SE1976B · PROVED · Canonical direction
For A=M*M denote its eigenvalues by x_i² with x_i≥0. Write f=f_X+f_Y of 1975. Since H_X=B/s+sB* and H_Y=−i(B/s−sB*), adding both squared defects cancels their cross terms. The raising part is the negative adjoint of the lowering defect before multiplication by its phase. Consequently in the A basis

    f(A)=(2/R) Σ |B_ij|² (x_i²−R x_j²)²/(x_i²+x_j²).

Zero denominators contribute zero throughout. For M=√A the energy is 2Σ |B_ij|²(x_i−s x_j)². Since (x_i+s x_j)²≥x_i²+x_j², E(√A)≤R f(A). The canonical mixture has both prescribed marginals, which proves the upper bound.

## SE1976C · PROVED · Arbitrary amplitudes
Write M=U diag(x) V*, completing both singular bases arbitrarily. Put b=(V* B V)_ij and c=(U* B U)_ij. The two squared terms of E, writing the second as ||D(M*)||₂², contribute

    |x_i b−s x_j c|² + |x_i c−s x_j b|²
       ≥ |b|² (x_i²−R x_j²)²/(x_i²+R x_j²).

Complete the square in c. The omitted square has coefficient x_i²+R x_j² and center 2s x_i x_j b/(x_i²+R x_j²). This relaxation ignores all compatibility constraints on c, so it applies to every left singular basis. Since x_i²+R x_j²≤R(x_i²+x_j²), summing gives E(M)≥f(M*M)/2. Average and use the input marginal. This proves A even when individual matrices are neither positive nor normal.

## SE1976D · PROVED · Exact zero and finite rank obstruction
The kernel is spanned by √ρ. Indeed D and G annihilate √ρ by the thermal ratio. Their commutator is s times right multiplication minus left multiplication by Z=Σ w_j² Z_j (expand using [B,B*]=Z). Thus a null matrix commutes with Z, whose distinct energies follow from first-difference domination in 1973C. For a diagonal matrix D M=0 gives m_zero=s m_one across every single-site edge. Cube connectivity proves the claim.

Let g_n be the smallest positive eigenvalue of H and P_d the sum of the d largest thermal probabilities (one for d≥2^n). For unit M of rank ≤d, project onto its output range L. Cauchy–Schwarz gives |〈√ρ,M〉|²≤Tr(Lρ)≤P_d by summing diagonal weights in [0,1] of total ≤d. Therefore

    J_n(d) ≥ g_n(1−P_d).

In particular exact zero requires and suffices for d≥2^n. This is a prefix result. An explicit upper control on g_n is (1+R)·2·4^(−n): take √ρ on earlier sites and diag(√p,−√(1−p)) on the last. This unit vector is orthogonal to √ρ. Both residuals have norm w_n √(1+R) by direct substitution. A uniform positive gap is impossible.

## SE1976E · PROVED · Infinite-source transfer and limitation
For fixed d under the signal assumptions of 1975A, put a=(1−γ)²/392, b=8(1+γ)², γ=419/517 and t_n=√2·2^(−n). Then

    a λ² max(0,√(J_n(d)/R)−t_n)² ≤ Δ_d ≤ b λ² (2 J_n(d)+t_n²).

Apply A and the corrected truncation inequalities of 1975C. In particular limsup J_n≤R F(d) and liminf J_n≥F(d)/2, so either envelope has the same power exponents as Δ_d at fixed p and λ. No convergence of J_n is presumed. The rank obstruction of D alone cannot yield a positive lower bound by this transfer in the limit n→∞ because its gap vanishes. A stronger witness must charge many scales or use the marginal directly.

## SE1976F · NUMERICAL · Controls
[Integer checks](checks/control.py) test the completed square for independent complex entries via separate real coordinates, singular cases, the one-site thermal ratio and orthogonal excitation. [Output](experiments/control.txt). Finite controls only.
