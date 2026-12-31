# Escape of actual bottom score mass
## Record check
[Design](DESIGN.md), [screen](bibliography/), [dual identity](../phase-1870-residual-test/LAW.md), [metric and filter](../phase-1871-spectral-bins/LAW.md). All norms below are trace norms except explicitly marked operator norms and Hilbert–Schmidt norms.

## SS1872A · PROVED · One-sided transport lemma
Consider a sequence of finite matrices of possibly increasing size. Write S_P(X)=P^(−1/2) X P^(1/2), P>0. Suppose X and S_P(X) have uniformly bounded trace norms and S_P(X) is o(1) in trace norm from positive matrices. Suppose H is Hermitian with

    ||H−T X T⁻¹||₁=o(1),    ||T||∞, ||T⁻¹||∞ ≤ B,

and X has tight right tails: for every η>0 there exists a fixed N such that eventually some union of N moving unit log intervals of P, projection Π, has ||X(I−Π)||₁≤η. Then Tr H₋ tends to zero. No rate in N is assumed.

Put P'=TPT*, X'=T X T⁻¹. The scaled X' is unitarily conjugate to the scaled X via P'^(−1/2) T P^(1/2). Fix η and its N, then fix a buffer w>1. Enlarge the selected input intervals on both sides by 2w. Let F be the output spectral projection of log P' on this enlarged union. The complementary intervals I have count at most N+1. Denote their output projections by G_I and the projections of their w-enlargements by J_I. These larger intervals are disjoint since each intervening selected component has length at least 4w+1. Endpoints may be assigned to F. By SB1871A on the compression to F,

    Tr (F H F)₋ = o(1)

for fixed N,w, since the union occupies at most N(4+ceil(4w)) unit bins. Compression commutes with the output similarity.

For I=(a,b), the selected input splits into projections Π_low below a−2w and Π_high above b+2w, omitting empty sides for infinite endpoints. On the near rectangle G_I X' J_I the low contribution is bounded by B ||X||₁ exp(−w/2), because

    ||Π_low T⁻¹ J_I||∞ ≤ exp(−w/2)

by factoring through the unitary P^(−1/2) T⁻¹ P'^(1/2). The high contribution is bounded by B ||S_P(X)||₁ exp(−w) using

    G_I T X Π_high = G_I P'^(1/2) (P'^(−1/2) T P^(1/2)) S_P(X) P^(−1/2) Π_high.

The omitted contributions are rectangles of the SAME matrix T X(I−Π)T⁻¹. The sum of their norms is at most B²η by disjoint row and column pinching (average simultaneous independent signs on corresponding sectors). This avoids a factor N on the tail.

For the remaining columns above b+w the whole G_I X' block has trace norm at most exp(−w/2)||S_P(X)||₁ by the output similarity. For columns below a−w use the adjoint rectangle of H and the same estimate in reverse block order. Replacing X' by H costs o(1) per rectangle. Thus with a constant C depending only on B and the two uniform norm bounds,

    ||(I−F) H||₁ ≤ B²η + C(N+1) exp(−w/2) + o(1).

The norm of H−F H F is at most twice this by Hermiticity. Negative trace mass is trace-norm Lipschitz by its variational formula. First take limsup, then w to infinity at fixed N, then η to zero. This proves the lemma even for arbitrarily separated moving intervals.

## SS1872B · PROVED · A necessary condition for sharpness
Fix d≥2 and the interior budgets with z<1 of SB1871. Consider any sequence of faithful finite stars with C approaching kH (here H denotes the harmonic budget). For each define a probability distribution on log P by

    μ(I)=Σ_j ||1_I(log P) A_j||₂² / M,

where the norm is Hilbert–Schmidt. No subsequence can have uniformly tight mass on a bounded number of moving bins at each tolerance. An escaping fraction can be extracted as specified below.

Suppose instead such a tight subsequence exists. Dilation in RT1870 preserves μ up to common translation because added rows carry no score. Use X_j=W_j A_j* from that proof. Their trace norms are bounded since Σ||W_j||₂²≤2dT+2M. Their right tails are bounded in sum by √((2dT+2M) M μ(outside)) by Schwarz. The scaled products are o(1) from (1−k)(G_j A_j)(G_j A_j)* of bounded summed trace by the last square in RT1870A. By SB1871C the products differ by o(1) in ordinary trace norm from R_j=(zI−B_j)Y B_j for a common trace-m seed.

Apply A with identity transport to Σ X_j and the Hermitian Σ R_j. Its negative trace tends to zero. The positive inverse repair of SB1871A therefore changes Y by o(1) in trace norm, independently of any bin count. Add a strictly positive scalar matrix of trace tending to zero. The repaired products R'_j still approximate X_j. Now apply A separately with the uniformly bounded changes of metric T_j of SB1871B and Hermitian H_j=T_j R'_j T_j⁻¹. Each negative trace tends to zero. Their sum is at least α(1−z)m>0 by SB1871B, a contradiction.

More precisely let t_i(N) be the least fraction outside N unit intervals at step i. We do not interchange the limits in N and i. Instead first pass to any diagonal subsequence on which t_i(N) converges for every integer N. The decreasing limiting profile has strictly positive limit, since a zero limit would give the prohibited tightness. Thus every approaching sequence contains a subsequence with a fixed escaping fraction. This argument makes no uniform numerical claim across profiles.

## SS1872C · PROVED · Entropy consequence
For any choice of unit grid shifts the Shannon entropy in nats of the binned μ tends to infinity. Otherwise a bounded-entropy subsequence has tail outside its N largest bins at most entropy divided by log(N+1), since each omitted probability is at most 1/(N+1). This gives tightness. The statement also holds for the infimum over shifts by taking approximate minimizers. Empty reference levels cannot help. High entropy alone is not sufficient: tensor any fixed finite star with a faithful diagonal independent state having 2^j levels at each j=1,…,k with individual weights 2^(−j)/k. The score log spectrum convolves with its log-weight law by product scores. Any unit interval has probability at most 2/k, so entropy diverges, while the slice argument of [1858](../phase-1858-quantum-gap/GAP.md) leaves the strictly suboptimal loss unchanged. This is a necessary condition in the given representation, not a device bandwidth or thermodynamic entropy bound.
