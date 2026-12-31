# CLOSED · A uniform obstruction to passive saturation
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1455-2](../phase-1455-phase-free/FINAL-MEMO.md) for the same uniformly redrawn common phase, continuum emitter and 32 collected modes. Work after disclosure of any one question. The common rotation diagonalizing G is passive and can be absorbed into the receiver. Information means scalar Fisher information at t=0. No restriction on the number of classical outcomes.

## PG1456A · PROVED · A loss identity on decomposable branches
Write ρ for the central density, L for the symmetric logarithmic derivative on its support, extended by zero. For any rank-one refinement with vectors ψ including their weights, let x be each real likelihood score. Then

    F_full − F_record = Σψ ||√ρ (L−x)ψ||².

Expand the square using Re〈ψ,ρLψ〉=〈ψ,ρ'ψ〉 and completeness. For a zero-probability branch take x=0. Refinement never lowers information by conditional averaging of scores. Integrals work identically.

Allow passive number-preserving networks with arbitrary finite Slater ancillas or independent classical mixtures of them, individual occupation projections, classical feedback, recycling and discards. Refine random settings, discarded modes and terminal outputs down to complete occupation words. On each branch place its chosen ancillas at the start, leaving untouched wires aside until needed. Pull a final word backwards. Passive transformations preserve wedges. An empty projection applies a one-particle projection to every factor. An occupied projection contracts with that orbital then wedges it back. Contraction preserves decomposability by choosing an occupied basis in which at most one vector overlaps the contracted orbital. Finally contract the fixed input ancilla determinant and project to system modes. Thus every nonzero effect vector is a single Slater vector of fixed number. This argument also covers branches ending in different particle numbers. Unresolved coherent projections onto degenerate total counts and non-Slater ancillary resources are outside the class.

## PG1456B · PROVED · A minor inequality compatible with the null space
Take m even, m≥4, with m/2 sites of each eigenvalue sign. Choose n sites of one sign σ, 2≤n≤m/2. Restrict an n-particle effect to those 2n orbitals by projecting every orbital. Denote by U_k the normalized equal superposition of one electron per site with k signal and n−k bypass occupations, in site order. Write u_k for its amplitude, x_i for each single replacement of bypass by signal at site i and v for the component of x orthogonal to the constant vector. Let H be the sum of squared amplitudes of words with one doubly occupied site, one vacant site and all others bypass.

Using the bypass determinant as reference, let X_ij be the signed coefficient replacing bypass j by signal i in slot j. Then X_ii=x_i and off-diagonal entries contribute exactly H. For i<j, the corresponding two-replacement coefficient y_ij satisfies

    u₀ y_ij = x_i x_j − X_ij X_ji.

For a nonsingular bypass minor divide by its determinant and write the occupied plane as a graph over the bypass coordinates. The relation follows from a two-row minor. Polynomial continuity covers singular minors. Sum over pairs and use Σx_i=√n u₁ and Σx_i²=u₁²+Σv_i², without conjugation. Triangle and twice-product bounds give

    (n−1)|u₁|² ≤ ||v||² + ceil(√binom(n,2)) (|u₀|²+|u₂|²) + H.

Only the symmetric k=2 amplitude enters. Uncontrolled amplitudes in zero-weight sectors therefore cannot remove this constraint.

## PG1456C · NO-GO · Even arbitrarily large finite passive networks leave a gap
The following are actual central probabilities and scores, not conditional on the chosen sites. In the [1455 B](../phase-1455-phase-free/FINAL-MEMO.md) notation put

    r=(n−k)/n, a=(11−12r+4r²)/5, A_k=2(m−n)/5+na,
    w_k=(2/5)^(m−n) binom(n,k) (1/5)^k (2/5)^(n−k)/m,
    P_k=w_k A_k, t_k=1−2m/(5A_k).

Each U_k is a simultaneous central and score eigenvector with eigenvalues P_k and σt_k. Indeed equal signs kill the cross vector and the source outside contributes the opposite signed sum. The k=1 orthogonal complement has probability eigenvalue 4w₁/(5n) and score σ, since the tangent equals σ times the central matrix there. Every word in H has probability eigenvalue D=(4/25)(2/5)^(m−1)/m and score σ: the double identifies the source, and all other occupants are bypass only. These subspaces reduce both operators by local charge and total bypass number. No assumption about other score degeneracies is needed.

In summing over all same-sign sets, a double word in H occurs m/2−n+1 times, one choice of missing site. The single-occupation subspaces occur once. Allocate D divided by that multiplicity. Define

    C=min(4w₁/(5n), D/(m/2−n+1), P₀/h, P₂/h),
    h=ceil(√binom(n,2)), Y=(n−1)C,
    Δ=min(t₁−t₀,t₂−t₁,1−t₁)>0.

Strict order follows since a decreases on [0,1] as r increases. For one branch its allocated loss includes P₁|u₁|²(σt₁−x)². By B the other listed components have combined allocated weight at least Y|u₁|². Their scores lie at distance at least Δ from σt₁. Replace all of them by whichever listed alternative is closest to x, then minimize this two-point quadratic in x. The resulting lower bound is

    |u₁|² P₁ Y Δ²/(P₁+Y).

Completeness sums |u₁|² to one per chosen set. Different n lie in orthogonal number sectors. For m=16 the [rational sum](experiments/local.txt) over n=2,...,8 with multiplicity 2 binom(8,n) gives

    F_full − F_passive > 42333 / 10^12.

This is uniform over finite circuits and hence over their supremum. For the continuous prior divide the information gap by nine to bound the deficit of the optimal quadratic score. The obstruction also holds with a disclosed question before processing. It does not estimate the actual size of the optimal passive loss sharply. The [1455 counts](../phase-1455-phase-free/FINAL-MEMO.md) remain feasible. Next test a number-preserving interaction that resolves the obstructed superpositions and price its benefit relative to passive counting. All gates OPEN.
