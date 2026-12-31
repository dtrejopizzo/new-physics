# Vanishing cubic correction by propagating tangent errors
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1982 B–D](../phase-1982-exchange-curvature/LAW.md), [1983 D–E](../phase-1983-collective-coefficient/LAW.md), [1978 A](../phase-1978-dual-vacuum/LAW.md). The rotation uses one fresh spin at a time, without spacers. The gain comes from estimating the actual residual along this sequence. The refinement separating its leading diagonal and flip components was added after the initial norm recurrence.

## RM1984A · PROVED · Ordered expansion
In the infinite thermal experiment of 1983A take 0<b≤1/10, p=(1−b)/2, λ>0 with λ/p≤1/8 and 12λ(1−p)/p≤1. Let β₋ and β₊ be the lower and upper powers of optimal sign Shannon regret as coherent dimension grows with free classical labels. Then

    −1/6 ≤ liminf_{b↓0} (ln(2)(β₋−2)−b²)/b⁴
         ≤ limsup_{b↓0} (ln(2)(β₊−2)−b²)/b⁴ ≤ 1/2.

Thus both envelopes equal 2+(b²+O(b⁴))/ln(2). The cubic loss of the optimized disjoint-block certificate is avoidable. The quartic coefficient and fixed-p power limit remain open. The memory limit precedes the bias limit.

## RM1984B · PROVED · One-step notation and slow change
On a finite prefix of m=2n sites work from right to left across the first n retained spins. Use the thermal norm and notation of 1982B, g=0. At step t starting at 0, the fresh site has weight w=2^(t−n), lowering a and sign Z. On the suffix W is the conjugated lowering sum, L the bare retained target and J=W−L. Initially L=0 and W is the tail sum. Both operator norms are at most w. Write r=||J*||_ρ, K=(J* a−a* J)/w and X=w a*+W*. Set

    W'*=exp(−bK) X exp(bK),   L'*=w a*+L*,   J'=W'−L'.

The next site has weight 2w. These are the same updates as 1982 but at time b. All primes below denote the next step. Thermal norms are unchanged by adjoining identity factors. If r=0 no further errors occur. Otherwise put

    U=||[L*,K]||_ρ/r,   V=||[W*,K]||_ρ/r,   z=||J||/w.

Here unmarked norms are operator norms. By 1982B, U,V≤2, |U−V|≤2z by applying the same estimate to J*, and ||[X,K]||_ρ=√(1+V²)r. Integrating the rotation and using its thermal isometry gives

    ||(J'−J)*||_ρ ≤ b√(1+V²)r,      r'≥(1−√5 b)r.

The fresh-spin block form gives ||K||=z. In operator norm ||[X,K]||≤||J||+2||W||z≤3||J||. Thus z'≤(1+3b)z/2. Since z starts at most one, it tends uniformly to zero with depth, independently of n. This is a statement about relative operator scale, not absolute decay of all matrix entries.

## RM1984C · PROVED · Uniform first bootstrap
For a lowering H on the enlarged suffix write K'(H)=(H* a'−a'* H)/(2w) with a' the next fresh lowering. The estimate of 1982B gives

    ||[L'*,K'(H)]||_ρ ≤ 2||H*||_ρ.

For H=J, the old fresh spin commutes with K'(J). Hence ||[L'*,K'(J)]||_ρ=U r/2 by simply relabeling the fresh coordinate. Subtracting gives

    U' ≤ (U/2+2√5 b)/(1−√5 b).

Use the supremum of U at depth t over all n≥t+1 and then its limsup as t grows, denoted u. Define v similarly for V. The z estimate gives u=v. The recurrence with U initially zero gives u≤2√5 b/(1/2−√5 b)=O(b). The denominator stays positive throughout the stated range. This uniform bootstrap permits a sharper second pass.

## RM1984D · PROVED · Orthogonality on the previous site
Set J'=(I−b Z)J+E. In the adjoint expansion the first derivative is −Z J*+[W*,K]. The integral remainder after the linear term costs at most b² z √(1+V²)r: a second commutator with K costs at most 2z in thermal norm since K commutes with the density. Thus

    ||E*||_ρ ≤ (bV+b² z√5) r.

Put T=[L*,K'(J)]. Since Z is on the previous site,

    [L'*,K'((I−b Z)J)] = (I−b Z)T − b w [a*,Z] K'(J).

The two terms are diagonal and off-diagonal respectively on that site. The first squared norm is (1−b²) U² r²/4. For the second, [a*,Z]=2a*, ||a*||_ρ²=1−p and ||K'(J)||_ρ²=2p r²/(2w)². Thus its squared norm is b²(1−b²)r²/2. Applying C to E gives

    (1−√5 b) U' ≤ √((1−b²)(U²/4+b²/2)) + 2bV+2b² z√5.

Take the uniform depth limsup at fixed b. Since v=u,

    [(1−(√5+2)b)²−(1−b²)/4] u² ≤ (1−b²)b²/2.

The coefficient is positive for b≤1/10 (use √5<9/4). In particular u²≤(2/3+O(b))b². The first bootstrap is also a check that no division by a vanishing residual has hidden a depth-dependent constant.

## RM1984E · PROVED · Transfer and comparison
The curvature identity of 1982C at time b gives

    (r'/r)² ≤ 1−2b²+b² √((1+U²)(1+V²)).

For every fixed b and ε>0 all sufficiently deep steps of every finite chain have U,V≤u+ε. Earlier steps contribute only a fixed multiplicative constant by B. For sufficiently small b and ε this bounds squared residuals by a constant times 4^(−n)[1−b²+b²(u+ε)²]^n, since the initial r≤2^(−n). The omitted infinite tail contributes squared error at most 4^(−2n), which is smaller. Thermal invariance and 1975E convert the two spin estimates to Shannon regret exactly as in 1980D. With n=floor(log₂ d), take the memory limit then ε↓0 to get

    ln(2)(β₋−2) ≥ −ln(1−b²+b²u²) ≥ b²−b⁴/6−O(b⁵).

The last inequality uses −ln(1−x)≥x+x²/2 at x=b²(1−u²) and D. The reciprocal thermal converse of 1978 gives ln(2)(β₊−2)≤−ln(1−b²)=b²+b⁴/2+O(b⁶). This proves A. At b=0 the update is identity, consistent with the tracial exponent. The improvement concerns an upper guarantee on regret, not a measured experimental gain.

## RM1984F · NUMERICAL · Controls
[Exact checks](checks/control.py) and [output](experiments/control.txt) verify the two-site tangent decomposition and rational denominator bounds. The unitary flow and depth limits are analytic.
