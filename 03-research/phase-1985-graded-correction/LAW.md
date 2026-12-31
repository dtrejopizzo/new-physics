# A positive quartic gain from recent-site corrections
## Record check
[Protocol](DESIGN.md), [screen](bibliography/), [1984 B–E](../phase-1984-residual-memory/LAW.md), [1980 D](../phase-1980-recursive-exchange/LAW.md), [1978 E](../phase-1978-dual-vacuum/LAW.md). All estimates concern the small-signal infinite thermal experiment of 1984A. The correction acts in a unitary generator and does not measure any recent spin.

## GC1985A · PROVED · Statement
With the powers β₋,β₊ of optimal mean sign Shannon regret defined in 1984A, take the memory limit first. Let b=1−2p decrease to zero with λ>0 satisfying λ/p≤1/8 and 12λ(1−p)/p≤1. Then

    1/72 ≤ liminf (ln(2)(β₋−2)−b²)/b⁴
         ≤ limsup (ln(2)(β₊−2)−b²)/b⁴ ≤ 1/2.

In particular the excess beyond the quadratic term is positive of order b⁴. The upper coefficient is from 1978. A family of lower bounds below slightly strengthens 1/72. We do not identify the optimal quartic coefficient.

## GC1985B · PROVED · Modified sweep
Use the notation of 1984B on m=2n spins with t fresh sites processed so far, w=2^(t−n), L the bare retained suffix lowering sum, W the conjugated suffix sum, J=W−L, r=||J*||_ρ, z=||J||/w. Use fixed h and nonnegative coefficients x_j with sum ≤1. Number the most recently processed sites j=1,...,h from nearest to farthest (weights w 2^(−j)). Ignore missing sites at initialization. Define

    H=(I+b Σ x_j Z_j)J,    K(H)=(H* a−a* H)/w,   T(H)=[L*,K(H)],

where a lowers the fresh spin and Z without an index is its sign. Use the same time b as in 1984, replacing K(J) by K(H). All multipliers preserve the excitation grade. The fresh rotation preserves the thermal reference. For any lowering Q on the suffix,

    ||T(Q)||_ρ ≤ 2||Q*||_ρ,    ||[J*,K(Q)]||_ρ ≤ 2z ||Q*||_ρ

by the thermal grade argument of 1982B. The same first bound holds replacing L by W. Right multiplication by the diagonal correction commutes with the reference, hence ||(H−J)*||_ρ≤b r and ||H||≤(1+b)||J||.

As in 1984B the fresh adjoint commutator with K(H) is −Z H*+[W*,K(H)], of thermal norm ≤√5(1+b)r by orthogonality and operator norm ≤3(1+b)||J||. Integration gives

    |r'−r|≤3br,    z'≤(1+4b)z/2

for 0<b≤1/10. Initially z≤1 and r>0, so z vanishes uniformly with depth and division by r is safe. The terminal step needs no subsequent fresh spin.

## GC1985C · PROVED · Deep-step identity
Write U=||T(J)||_ρ/r, initially zero. Relabeling the next fresh coordinate halves the old T norm for the same J as in 1984C. Since ||(J'−J)*||_ρ≤3br, we get U'≤(U/2+6b)/(1−3b). Thus U=O(b) uniformly. The exact expansion is

    J'* = J*−b Z H* + b T(H) + E,   ||E||_ρ ≤ C b z r.

Indeed the term b[J*,K(H)] satisfies B and the second-order remainder costs at most b² ||K(H)||√5(1+b)r by thermal isometry and the grade-zero generator. Here ||K(H)||=||H||/w. On dropping E the diagonal and flip terms are orthogonal on the fresh site. Completing the square using mean Z=b gives

    (r'/r)² = 1−b² + b² (||(H−J)*||_ρ²+||T(H)||_ρ²)/r² + O(bz).

The last term goes to zero in depth for every fixed b. It is not discarded uniformly in b before that limit.

## GC1985D · PROVED · Resolving the last h sites
Below o_t(1) is uniform over input lengths admitting step t and tends to zero at fixed b,h. From C and the bounds on T, J'*=(I−b Z)J*+O_ρ((b²+b z)r), where O_ρ bounds thermal norm. Let B be the residual h steps earlier, extended by identities. Iterating a fixed number of times gives

    J*=(I−b Σ_{j=1}^h Z_j) B* + O_ρ((O_h(b²)+o_t(1))r),
    H*=(I−b Σ_{j=1}^h (1−x_j) Z_j) B* + O_ρ((O_h(b²)+o_t(1))r).

Indeed B commutes with all recent sites, the successive norm ratios are 1+O(b), and products of at least two b factors have total norm O_h(b²). Multiplication on the right in the second line is bounded in thermal norm. Here and below constants may depend on fixed h. Independence of the recent signs from B now gives

    ||(H−J)*||_ρ²/r² = b² Σ x_j² + O_h(b³)+o_t(1).

For the tangent, let U_old denote U at depth t−h. Then ||T(B)||_ρ=2^(−h) U_old ||B*||_ρ. Moving each sign through the commutator gives

    T(Z_j B)=Z_j T(B)+2w 2^(−j) a_j* K(B).

The first term multiplied by b costs O_h(b² r). The displayed flip terms for distinct j and T(B) are pairwise orthogonal on the recent sites. Each flip term has squared norm 2(1−b²)4^(−j)||B*||_ρ² by ||K(B)||_ρ²=2p||B*||_ρ²/w². The bound on T in B controls the expansion remainder. Squaring yields

    ||T(H)||_ρ²/r² = 4^(−h) U_old² + 2b² Σ 4^(−j)(1−x_j)² + O_h(b³)+o_t(1).

For clarity the same calculation with h=1 and H replaced by J on the left is valid for the actual corrected sweep: it uses only the first line of the recent-site expansion. Thus U_t²=U_{t−1}²/4+b²/2+O(b³)+o_t(1). Iterating the geometric recurrence gives U_t²=(2/3)b²+O(b³)+o_t(1), with both signs of the error controlled. Substitution in C proves

    (r'/r)² = 1−b²+b⁴ C_h(x)+O_h(b⁵)+o_t(1),
    C_h(x) = (2/3)4^(−h)+Σ [x_j²+2·4^(−j)(1−x_j)²].

## GC1985E · PROVED · Optimization and transfer
Minimize each quadratic at x_j=2/(4^j+2). The sum is bounded by Σ 2·4^(−j)=2/3. For h=2 the cost is 1/24+1/3+1/9=35/72. With zero corrections the cost is 2/3. For every fixed h, the liminf and limsup of −ln(r_n²)/n for the terminal proxy both equal

    2 ln 2 + b² + (1/2−C_h(x)) b⁴ + O_h(b⁵)

as expansions at small b. In fact the initial squared norm is (1−p)Σ_{i=n+1}^{2n}4^(−i), between fixed positive multiples of 4^(−n). The depth errors vanish in Cesàro mean at fixed b by uniformity and the logarithm is Lipschitz on the step ratio range of B. Expand the logarithm of the remaining scalar by Taylor with bounded third derivative near one.

As in 1980D the unused tail costs at most 2^(−2n) in root error, negligible for small b. Retaining the first n spins after the common rotation and applying 1975E gives a Shannon regret upper bound by a constant times (2r_n+2^(−2n))². Taking n=floor(log₂ d) proves A. The uncorrected coefficient −1/6 applies to its squared proxy error. It is not a converse on its optimally decoded Shannon information.

Each additional fixed site lowers the certified cost. Taking the supremum of lower bounds after the ordered limits gives the stronger lower coefficient

    1/2 − Σ_{j≥1} 2/(4^j+2).

No uniform expansion for growing h is needed. The sum after site h is bounded by (2/3)4^(−h). Control complexity and experimental accessibility are open.

## GC1985F · NUMERICAL · Controls
[Exact checks](checks/control.py) and [output](experiments/control.txt) test the recent-site commutator and scalar optimization. The asymptotic estimates do not rely on finite checks.
