# Single-revival risk for arbitrary calibrated jitter
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [JX2428F](../phase-2428-jitter-pencil/LAW.md) by testing all occupation outputs and quantitative approximate rejection. Keep AP2423's full capped shell class, 0<s<1/2, separate pilots, clean passive alternatives and preassigned schedules. Each joint trial selects four arbitrary orthonormal modes including possible empty auxiliaries, loads them passively, applies exactly the JP2427D revival and reads all occupations directly. No post-pulse orbital mixing. Jitter δ is iid independent of input with known law μ on [−1/20,1/20]. No realized labels.

## JL2429A · PROVED · Quadratic residual
Write τ=min E(δ²+Aδ+B)² over real coefficients. This vanishes exactly for support size at most two by finite-dimensional projection. A minimizing polynomial has roots a,b in the interval: for larger supports it is orthogonal to 1 and δ, and if it had fewer than two interior sign changes, multiplying by the product of those linear sign-change factors would give a constant-sign function nonzero on positive mass, a contradiction. For one atom choose a second distinct node in the interval. Also
    E ∏_{i<j}(δ_i−δ_j)² = 6 Var(δ) τ
for three independent draws: write the Vandermonde determinant with columns 1, centered variable and residual polynomial. Expanding its square leaves six identical terms by orthogonality.

## JL2429B · PROVED · Upper bound
Load the JX2428B basis for nodes a,b. The pulled-back left output vector ψ(δ) has second derivative norm ≤(3π/2)² by its integrated generator. Projection onto the two forbidden distinguished-clique entries vanishes at both nodes, hence has norm ≤(3π/2)² |(δ−a)(δ−b)|/2 by the scalar interpolation remainder applied to a real unit functional attaining the norm at δ. The JX2428C cross margin still holds: use the node a to control the ideal forbidden entries and the projector distance for every δ.

After phase averaging, the split block is bounded as a quadratic form by twice the partner split projector plus a constant times τ times the distinguished split projector, by squared triangle. JX2428D bounds the first part and same-rail terms by O(D) in projected second moment. SN2425B bounds the second by O(τ D^(3/2)). The cross coefficient is known and bounded away from zero. Thus the same independent reconstruction and cutoffs as SN2425B with g=1 and e replaced by τ give upper order
    min(1, U + (τ/X)^q),   X=Nb², q=4s/(8s+3),
where b in X denotes the visibility floor, not the second interpolation node, and U is FM2424E's three-term expression. The extra (1/X)^(2s/(4s+1)) is absorbed by U for X≥1. Use zero for small budgets.

## JL2429C · PROVED · Spectral floor for every active double cell
Use flavor-ordered two-site matrices as in RV2407B. The two same-flavor outputs are stationary determinants. Each of the other four pulled-back double cells lies in a fixed three-space W. For a site pair the space is spanned by symmetric and antisymmetric site pairs and the symmetric separated vector. For a separated cell of opposite flavors it is spanned by both separated combinations and the symmetric pair. These are symmetric two-by-two coefficient matrices in the first case and matrices with equal diagonals in the second, equivalent by swapping the second flavor's site labels.

For each active cell, up to common phase and a fixed invertible linear map in W its coordinates are
    (exp(iθ), exp(−iθ), exp(±iθ/2)), θ=π(1+δ).
Indeed JX2428F gives the site case. For a separated input to the inverse evolution the two symmetric coordinates are i√3 sin θ/2 and cos θ−i sin θ/2 (here the factors multiplying sin θ are i√3/2 and −i/2), and the dark separated coordinate is ±exp(−iθ/2) after removing the common phase. All coefficients are independent of μ.

The absolute three-column determinant at three draws is comparable to the absolute real Vandermonde. To see this put z=exp(iθ/2). Multiplying by unit phases gives powers 0,1,4 or 0,3,4, interchanged by inversion and a common power. For 0,1,4 direct expansion gives the ordinary z Vandermonde times Σ_{i≤j} z_i z_j. Its six terms lie within angle π/20 of −1, and chord differences are comparable to real differences by the sine bound. Consequently the determinant of the averaged cell effect E on W is at least c Var(δ) τ by A and determinant expansion (the expected squared absolute determinant of three iid columns is six times the determinant of their second moment). The second eigenvalue in decreasing order is at most C Var(δ) by projecting off the vector at the mean and using the derivative bound. The first is at most one. Hence
    I_W ≥ E ≥ c' τ I_W
on W with absolute constants, including the trivial singular case.

## JL2429D · PROVED · Mixed-sector geometry after arbitrary compression
For any unit h in the four-mode space, contractions of W span at least two dimensions. In the symmetric matrix representation project the contractions to the opposite flavor from any nonzero flavor component of h. Symmetric matrices acting on a fixed nonzero two-vector fill the two-dimensional space (solve for the diagonal and off-diagonal entries). This also works after the flavor-site swap. Therefore for an orthonormal basis w_i of W the positive operator K_h=Σ |ι_h w_i⟩⟨ι_h w_i| on h-perp has second largest eigenvalue uniformly bounded below by some c>0 by compactness and continuity. Choose a top two-plane P there.

Use the AP2423A first transfer. Let Hh be the retained projection of the distinguished orbital, H its norm. Write G for the compression of the opposite clique one-body projector. The projected split single mass tested by E is at least
    c τ H² tr(K_h G)/m
by C and the input single weights, summing squared overlaps with h wedged with each projected clique orbital. The case H=0 has zero transfer. Here m is the clique mode count. For any unit w in W let u,v be its squared projections onto the original first-rail star and second-rail clique pair spaces. Then u≤H². Also v≤C tr(K_h G). Indeed write w=h∧y+w₀ with y=ι_h w and w₀ in the exterior square of h-perp. The projected squared norm of h∧y into the clique is at most ⟨y,Gy⟩≤tr(K_h G) by Cauchy on the basis coefficients. Every term of w₀ in a basis adapted to P has at least one factor in P since its complement in h-perp has dimension one. Its projected squared norm is thus at most 3 tr(PG) by Cauchy on the three basis wedges, bounded by 3 tr(K_h G)/c. Squared triangle finishes the estimate. This argument allows nonorthogonal projections of orbitals from opposite rails.

## JL2429E · PROVED · All-output lower bound
Use the AP2423 sign experiment and its sign-mixture baseline. For each active two-click cell diagonalize E within W. For one transfer, each unit eigenvector contributes mean squared change at most C b²t⁴ uv/(DL) before weighting, by independent random signs. By D the baseline of the whole cell is at least c τ uv/m for every such vector. Convexity with eigenweights summing to one and squared triangle for the reverse transfer give expected chi-square contribution O(b²t⁴/(τ D^(3/2))). This uses the total-two restriction of the cell: higher incident sectors add nonnegative baseline and have no sign change. Null factors yield zero numerator. Stationary determinant cells obey AP2423B. For zero or one retained particle the pulled-back measurement is a vacuum or one-body basis measurement, so AP2423C applies using the corresponding passive basis on the same retained space for each fixed jitter, then convexity over jitter. Three and four clicks have no change.

Thus for τ>0 take D the ceiling of a sufficiently large constant times max(1,(X/τ)^(1/(4s+3/2))) in AP2423C's sign test. Its total divergence is small and the lower order is min(1,(τ/X)^q). The unrestricted FM2424E lower bound U applies also at τ=0. Together with B this proves matching minimax order min(1,U+(τ/X)^q), uniformly in μ for X>0. At zero budget use the constant lower bound.

## JL2429F · PROVED · Consequences
Every fixed law with at least three support points restores passive order for this single revival. Two-point laws recover ideal order. For uniform jitter on [−a,a], the residual polynomial is δ²−a²/3, giving τ=4a⁴/45. At s=1/8, b=N^(−1/4), M=N and a=a₀ N^(−α) with fixed 0<a₀≤1/20 and α≥0, the risk decay exponent is min(1/14,1/16+α/2). The ideal exponent returns at α≥1/56. Constants may matter at finite budgets. This does not constrain multiple pulses, post-pulse mixing, unknown jitter calibration or general joint instruments.

## JL2429G · NUMERICAL · Controls
[Checks](checks/control.py) verify the determinant factorization, residual identity and example threshold on finite exact grids.
