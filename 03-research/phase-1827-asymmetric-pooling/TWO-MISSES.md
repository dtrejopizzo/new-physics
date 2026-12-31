# Exact cost and rigidity of two discarded modes

## Record check

[Design](DESIGN.md), [GN](MAJORITY.md), [A](TRACE.md), [AX](SPECTRAL-DONORS.md), [BG](ANGLES.md), [1819](../phase-1819-shared-disk/FINAL-MEMO.md). [Screen](bibliography/). The decisive comparison uses the other sites' remaining trace after one concentrated miss. This replaces the initially proposed retained-plane approximation. The linear margin and averaging weight were selected after examining the envelope. Priority OPEN.

## AP1827GO · PROVED · Exact rank-two miss law

For N≥2 independent disk sources at the center, η=4/5, retain a passive plane of dimension 4N−2 and allow unrestricted joint decoding. The sharp bank maximum of W=tr F/(2η²) is

    N−1/3.

If any local compression of the two-dimensional missed projection has trace 1+s>1, then W≤N−1/3−s/200. For two sources this gives the sharp six-mode value 5/3, exactly the affine price 5k/18 at k=6. For more sources this is a high-budget theorem and does not directly give a half-budget bound.

### Local estimates

Let Q_i be the local four-dimensional diagonal blocks of the missed projection, with traces t_i summing to two. The [local relaxation](../phase-1826-balanced-compressions/BALANCED-BOUND.md) bounds W by a sum of normalized local two-direction means F_i. Its donor orthogonality, missed-vector lifts and derivative penalties use only the projector identity, with no condition on its rank. Here the trace sum is applied separately. In particular the [A](TRACE.md) test gives loss

    1−F_i ≥ t_i²/(2c_i) ≥ l(t_i),    l(t)=t/(86/25+64t/25),

using c_i≤(43t_i+32t_i²)/25. Zero traces have zero guaranteed loss. The function l is increasing and concave, with l(0)=0 and l(1)=1/6. If every trace is at most one, summing l(t_i)≥t_i/6 suffices.

Otherwise a unique site has t=1+s, 0<s≤1. Other sites contribute loss at least l(1−s) by subadditivity. The exceptional compression has at most two nonzero eigenvalues x≥y with x+y=1+s and y≥s. For either axis [AX–AY](SPECTRAL-DONORS.md) bound F in that direction by 2/(2+d(x)+d(y)), where

    d(x)=x/(43/25+39x/50).

Concavity minimizes the sum at 1,s. Thus either axis costs at most E(s)=2/(2+d(1)+d(s)). On one axis [BG](ANGLES.md) also gives the decreasing upper bound

    O(s)=Z/(1+Z),   Z=(43/25)/r+5/(2+r/(71/25)),   r=s/(1−s),

with endpoint limits. The local optimized objective is quadratic in its direction because the estimator norm is strictly convex on supported columns with linear constraints. Hence we can evaluate its trace in the exceptional site's preferred axes. No physical change of the common parameter is made.

### Exact comparison

It suffices to prove

    (E(s)+min(E(s),O(s)))/2 ≤ 2/3+l(1−s)−s/200.

Up to s=1/2 use E alone. It is convex by composition of a convex decreasing reciprocal with a concave positive denominator. The right hand side is concave. There is equality at zero and positive slack 1147493/98482800 at one half. For the rest, both sides are decreasing, so compare the left side at the lower endpoint of each closed interval with the right side at its upper endpoint. The [rational certificate](checks/two_misses.py) bisects only on failure of this sufficient test. Its [transcript](experiments/two_misses.txt) covers the entire remaining interval with 13 leaves and positive minimum slack. This proves the claimed bank bound. Independently discarding one balanced orbital at each of two distinct sites attains equality by the rank-three and intact values in 1819.

## AP1827GP · PROVED · Stability and all maximizing planes

For each compression define S as the branch sign involution and

    R_i = (32/25)t_i(1−t_i)₊ + (39/50)(t_i²−tr Q_i²)
          + (5/2) tr(Q_i S Q_i S).

All terms are nonnegative, the last by squaring √Q_i S √Q_i. With s=max(0,max t_i−1),

    N−1/3−W ≥ Σ R_i/576 + s/3000.

Indeed the tangent inequality for t²/(2c) at c=3t gives t/6+(3t−c)/18 for every t>0. Substitution of A's c gives 3t−c equal to R_i except that a trace above one also contributes −(32/25)t_i s. Bound this correction below by −64s/25. Combine this summed loss bound with GO in proportions 1/32 and 31/32. The resulting coefficient of s is 23/57600.

Equality forces two unit traces and all others zero. Each unit block has rank one, with equal branch masses by the last term. Since Q_i−Q_i² is the sum of off-site block products, both lines are wholly missed and no coupling remains. Conversely these designs attain equality. This characterizes planes up to arbitrary changes of output basis.

Even for varying N, vanishing **absolute** deficit forces convergence in Hilbert-Schmidt projection distance to that family. Indeed traces ≤1/2 have vanishing total by the first term. At most three larger traces occur and each tends uniformly to one, so eventually there are exactly two. Their leading eigenvalues tend to one by the second term and tr Q²≤t λ_max. The last term bounds λ_max² times the squared branch imbalance of each leading eigenvector, by expansion in an eigenbasis. Normalize its two branch components separately to equal mass, changing each vector by o(1). The two adjusted vectors have disjoint supports and summed missed overlap tending to two. The squared distance of the projections is four minus twice that overlap.

For two sources only k=4,5 remain possible strict affine violations. OPEN whether the rank-three miss at k=5 admits a comparable compensation across sites. There the remaining trace after one concentrated site can exceed one and the single-exception proof fails.
