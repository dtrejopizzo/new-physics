# Two scales and the harmonic endpoint
## Record check
[Design](DESIGN.md), [screen](bibliography/), [dual covariance test](../phase-1860-tilted-columns/TILT.md), [budget bound](../phase-1857-fixed-budget/BUDGET.md). Reopen 1860-4 with a single block, then test exact equality without reflection symmetry. All budgets are M=5, L=1 and T=6.

## RL1861A · PROVED · A single faithful family
Use TC1860A conventions with P=diag(1,N), N≥4, h=3(1+N)/(4N²), r=1/2−h. Both bottom blocks have masses N² and 1/r. Before reflection the two score columns are

    a=(√3/2,√3/2),    b=(1,0).

Here √3/2 means (√3)/2. The second edge reflects both vectors by J=diag(1,−1). The total squared norm is 5. The bottom density difference has off-diagonal entries 3/2 and zero diagonal, so L=1. The total top cost is 2(h+r)=1. Every finite instance is faithful, with local velocities specified by symmetrization as in TC1860A. There is no classical flag.

Use dual columns a and z=(l,−3/(4l)), l>0, reflected on edge two. The common covariance is diagonal since the off-diagonal entries cancel. Thus for the optimal shared gain

    F_N ≤ 3/2 + l² + 9/(16l²) + 2h + 2(1+r−l)²/r + 9/(8l²Nr).

In particular N=10000 and l=5/4 give F_N<92/25 by direct substitution (h<1/10000, r>4999/10000, 1+r−l≤1/4). Hence C_N>58/25=2.32 at a finite scale ratio.

## RL1861B · PROVED · Matching optimal limit
Take E with diagonal entries 1/2 and real off-diagonal s in (0,1/2), and I−E=JEJ. The normalized branch optimization of [1858](../phase-1858-quantum-gap/GAP.md) applied column by column achieves

    2 Σ_i v_i* (E⁻¹+R_i)⁻¹ v_i,

where R₁=P/N², R₂=rP and v_i=(I+R_i) times the corresponding score column. This is an achievable lower bound on F_N. For fixed s the first term including its factor two tends to 3(1/2+s) by norm continuity. In the second term the lower diagonal of E⁻¹+R₂ grows as Nr, its off-diagonal stays fixed and the upper diagonal tends to 1/w+1/2 with w=1/2−2s². Schur complementation therefore gives limiting total

    3(1/2+s) + (9/2) w/(1+w/2).

All errors are O(1/N) for fixed interior s and fixed l, since the displayed inverses have denominators bounded away from zero after dividing the lower row by N.

Choose l the unique positive root of 5l−6−9/(16l³)=0. Strict monotonicity and opposite signs at 5/4 and 13/10 locate it. Put s=3/(8l²). Then l(1+w/2)=3/2. With these choices the upper and lower limits coincide. Indeed the first limiting optimized trial is E a. For the second, E z=(wl,0) and 3/2−l=wl/2. Thus the limiting optimized trial is E z, and the two square completions in TC1860A have zero limiting slack. Equivalently substitute the two identities into the limiting total above to obtain

    lim C_N = 6 − [3/2+l²+9/(16l²)+4(3/2−l)²].

The bracket is strictly convex and minimized at l. Its value is strictly below its value 1469/400 at 5/4. Hence sup C > 931/400. This is a limit of optima within the given family.

## RL1861C · PROVED · No faithful finite matrix star attains 12/5
Drop reflection symmetry. Use normalized density blocks P,Q_j>0, ideal matrices A_j of [BF1859A](../phase-1859-binary-fidelity/FIDELITY.md) and ω_j=A_j A_j*. Choose a Helstrom projection for the two bottom weights, with symmetry S equal to twice the projection minus I. Set E₁=(3I+S)/6, E₂=(3I−S)/6. The inverse-allocation trial of [SA1856B](../phase-1856-star-allocation/ALLOCATION.md) at X_j=k A_j, k=3/5, costs

    (1−k)² T + k² Σ Tr (E_j⁻¹−I)ω_j = (1−k)² 6 + k² 4 = 12/5.

Indeed the classifier has correct mass 4 and incorrect mass 1. If equality holds the trial minimizes jointly. Both allocations are interior. First variations of the inverse term in opposite Hermitian directions give

    E₁⁻¹ ω₁ E₁⁻¹ = E₂⁻¹ ω₂ E₂⁻¹ = Y₀.

Write Y=Y₀/36, so ω_j=(3I±S)Y(3I±S). First variation in X_j gives

    P A_j Q_j⁻¹ = D_j A_j,    D_j=(k E_j⁻¹−I)/(1−k)=(7I∓9S)/8.

Consequently K_j=D_j ω_j=P A_j Q_j⁻¹ A_j* is similar to a positive matrix by the same similarity P^(−1/2) on the left and P^(1/2) on the right. Therefore H=K₁+K₂ and G=K₁−K₂ satisfy

    Tr H²−Tr G²=4 Tr K₁K₂ ≥ 0

by positivity after similarity. Direct expansion gives instead

    H=9Y−5SYS,     G=3YS−15SY,
    Y=(9H+5SHS)/56,     G=−(15SH+6HS)/7.

Thus H is Hermitian and positive by its spectrum, with trace 1 by the top cost. Squaring G yields

    Tr G² = [261 Tr(SHSH)+180 Tr H²]/49 > Tr H²,

since SHS and H are positive and H is nonzero. This contradiction excludes equality in every finite dimension. It applies to finite direct sums by block embedding and pinching.

For bounded dimension and a common strictly positive lower eigenvalue bound on all normalized density blocks the feasible data are compact (score norms are bounded and the constraints continuous). The optimal loss is upper semicontinuous by the infimum formula over fixed invertible allocations and trials. Hence any nonempty such family has a strict uniform gap on its closure. This argument gives no uniform margin when the dimension grows or eigenvalues collapse, and does not exclude an infinite-algebra equality case.
