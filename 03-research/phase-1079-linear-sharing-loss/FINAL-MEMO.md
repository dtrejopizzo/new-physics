# CLOSED · A measurement switch gives linear shared loss

## Record check

[1078 SMT2–3](../phase-1078-shared-modular-transfer/FINAL-MEMO.md) gave a linear upper bound and a quadratic example. Here a biased mean places the restricted experiment at a tie. The signal is a continuous circle with a faithful mean and the ambient algebra is a factor. [Search](bibliography/) incomplete. [Checks](checks/) test rational identities only.

## LSL1 · PROVED · All POVMs and a continuous phase

Let M=M₄ on flag and spin, N=I⊗M₂. Write X,Z for spin Pauli matrices. Fix

    m=3/5, b=1/16, a=1/20, a²=b²(1−m²), 0<d≤1/10.

Use W block diagonal with flag h=±1 blocks (I+z_h Z)/4, z_h=m+hd. For uniform θ on the circle take targets cos θ, sin θ and states

    ρ_θ = W + cos θ {W,S} + sin θ {W,T},
    S=a X,   T=b(Z−m I)

with common spin operators and anticommutators. Trace is one because both scores have zero global mean. Relative to W the two perturbations have norms bounded by 2a/√(1−0.7²) and 2b(1+m), respectively, by diagonal multiplication. Their sum is below one. Thus all states are faithful. Integration gives Jordan first moments {W,S}/2 and {W,T}/2. By [824](../phase-824-bayes-restriction/FINAL-MEMO.md) the separate scores in both algebras are exactly S,T, so L=0. Their expectations in the family are a² cos θ and b²(1−m²) sin θ, respectively, hence even the restricted family identifies the phase from repeated data.

For any common classical record the optimal estimates are posterior means. In one block with mean spin bias z the explained square equals the squared conditional prior mean b²(z−m)² plus the explained square of the centered targets. A spin POVM has density I+n·σ relative to its normalized trace measure ν with |n|≤1 and ∫n dν=0. From the Jordan moments the posterior deviations from conditional means are

    a n_x/(1+z n_z),   b(1−z²)n_z/(1+z n_z).

The probability density is 1+z n_z. Therefore the centered contribution is at most

    max(a²,b²(1−z²)) ∫ [n_x²+(1−z²)n_z²]/(1+z n_z) dν
    ≤ max(a²,b²(1−z²)) ∫ (1−z n_z) dν.

The last integral equals one. The winning X or Z projective measurement attains the bound. For N use z=m. For M dephase each effect in the flag without changing probabilities and refine by the flag, which cannot increase optimal risk. Conditional spin optima therefore give the exact full optimum. High bias chooses X and low bias Z. In particular

    J(N)=a²,
    J(N)−J(M)=b² d² + [b²(1−(m−d)²)−a²]/2
              = b²(m d + d²/2).

Both separate explained squares equal a². The optimal total risk difference equals the same gap since L=0. Loss of the bias-dependent choice contributes the linear term. The flag's own posterior contribution is only quadratic.

## LSL2 · PROVED · Complete defect and sharp exponent

Use [1074 QMR1](../phase-1074-qubit-resolvent/FINAL-MEMO.md). At reference ratio s>0 the graph coordinates of [1075 CSA1](../phase-1075-coherent-scale-obstruction/FINAL-MEMO.md) are orthogonal by matrix entry. The accessible graph uses equal entries in the two diagonal flag blocks. Off-flag entries never mix in, and spin diagonal entries have identical polarizer. For the upper spin transition set

    g_h=1+z_h+s(1−z_h),   g=(g_+ + g_−)/2.

Graph weights are proportional to g_h and polarizers are 2s(1−z_h)/g_h−1. The off-block norm is their absolute difference times √(g_+g_−)/(2g), hence

    e(s)=4sd / [g √(g²−d²(1−s)²)].

The reverse uses reciprocal ratio. Thus ε=sup e(s). Since |1−s|/g≤1/(1−m) and 4s/g² is maximized at (1+m)/(1−m) by the arithmetic-geometric mean inequality,

    d/(1−m²) ≤ ε ≤ d/[(1−m²) √(1−d²/(1−m)²)] ≤ 2d.

Consequently the ratio of gap to ε tends to b² m(1−m²)=3/2000. This is an example coefficient, not the universal optimum.

For any two targets in [−1,1] with L=0, [1078 SMT2](../phase-1078-shared-modular-transfer/FINAL-MEMO.md) gives gap ≤4Kε by factoring the square difference and bounding each penalty by two (zero estimator). At defect budget δ≤1/5 choose d=δ/2. The worst gap is between b²mδ/2 and 4Kδ. This settles the exponent uniformly over arbitrary faithful inclusions. For r≥2 repeat the two targets floor(r/2) times and pad with a zero if odd. Posterior estimation duplicates each optimum on the same record, so the per-coordinate worst gap is also of linear order uniformly in r. This replication does not establish a lower bound for r independent parameters.

## LSL3 · PROVED · Scope of realization

Tensoring both algebras with a common σ-finite type III factor in a fixed faithful normal state preserves risks by slicing effects and lifting POVMs. The supremal defect is unchanged by the spectral fibre argument of [1075 CSA3](../phase-1075-coherent-scale-obstruction/FINAL-MEMO.md): each fibre replaces s by s/μ, and the supremum can be taken over countably many positive rational s by continuity, commuting with essential supremum. This supplies factor examples, with the statistical variation still finite dimensional.

For ideal one-electron kinematics choose any four orthonormal orbitals on a bounded interval and identify their one-particle span with the two labels. The optimizing basis consists of the two high-flag symmetric and antisymmetric combinations and the two original low-flag rails. A number-preserving basis rotation followed by compatible occupations realizes its projectors on this sector, because exactly one count is present. Restricted X or Z readout discards the flag and uses the same basis in both blocks. This is a subspace encoding. No simultaneous strict time and positive-energy support, finite slew, background preparation or macroscopic advantage is inferred.

## Next decision

Test whether the first-order term persists for a uniquely optimal restricted measurement with a quantitative stability margin. Priority OPEN.
