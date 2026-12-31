# Exact weak-polarization coefficient by collective exchange
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1978 A–E](../phase-1978-dual-vacuum/LAW.md), [1980 B–D](../phase-1980-recursive-exchange/LAW.md), [1981 A–C](../phase-1981-compressed-exchange/LAW.md), [1982 B–D](../phase-1982-exchange-curvature/LAW.md). We replace each single-site generator by a weighted sum on a fresh block. The diagonal tangent terms are correlated. Their mean contribution must be squared after summation.

## CC1983A · PROVED · Ordered limit
Use the infinite dyadic thermal pair of 1982 with 0<b<1, p=(1−b)/2, s=√((1−p)/p), λ>0, λ/p≤1/8 and 12s²λ≤1. Write Δ(d) for optimal mean sign Shannon regret in nats with d coherent levels and unlimited classical labels. Define β₋(b), β₊(b) as liminf and limsup of −log₂ Δ(d)/log₂ d as d grows, suppressing λ. For either envelope,

    β_±(b) = 2 + b²/ln(2) + O(b³)    as b ↓ 0.

In particular both scaled gains (β_±−2) ln(2)/b² tend to one. This holds along any admissible choice of positive signal for each b. It takes the dimension limit before the polarization limit. No existence of a power limit at fixed positive b or joint finite-size uniformity is assumed. The diagonal class has power two near zero by 1970A.

## CC1983B · PROVED · Joint tangent bound
Use k consecutive fresh sites numbered j=0,...,k−1 from the right, with weights w_j=w 2^j, where w is the rightmost dyadic weight. Let a_j=e01 on site j. On the suffix to their right let W be the unitarily transformed lowering sum and L its bare retained target as in 1980B, so ||W||,||L||≤w. Set J=W−L, r=||J*||_ρ in thermal norm and take real u_j. Put

    K=Σ_j (u_j/w_j)(J* a_j−a_j* J),     D(X)=[X,K],
    X=Σ_j w_j a_j*+W*,                  Y=Σ_j w_j a_j*+L*.

K is skew-adjoint and excitation preserving. Distinct fresh flips have disjoint matrix entries. Using the thermal grade calculation of 1980B separately,

    ||K||_ρ²=2p r² Σ_j u_j²/w_j².

The fresh part of DX and DY is −(Σ u_j Z_j)J*. It is diagonal in the fresh block, orthogonal to [W*,K] and [L*,K], which flip one fresh bit. Let U=Σ u_j. Product independence gives the fresh part squared norm exactly r²[(1−b²)Σ u_j²+b²U²]. The remaining squared norm is at most (1+s)²w²||K||_ρ² by right multiplication as in 1982B. Thus with c=2p(1+s)²=2+2√(1−b²) and d_j=1−b²+c 4^(−j),

    max(||DX||_ρ²,||DY||_ρ²) ≤ r² [Σ d_j u_j²+b²U²],
    Re〈X−Y,DX〉_ρ=−b U r².

No commutation between different summands of K is required.

## CC1983C · PROVED · Optimal certificate and iteration
Apply the global second derivative bound of 1982C at time one. The squared error after rotation is at most

    r² [(1−bU)²+Σ d_j u_j²].

For S_k=Σ 1/d_j the unique minimizing weights of this bound are u_j=b/[d_j(1+b²S_k)], by completing the positive definite quadratic square. The squared contraction is at most η_k=1/(1+b² S_k). For k=1 this is the zero-spacer bound in 1982. Optimization here is over the curvature majorant only.

For fixed k apply floor(n/k) successive blocks to the rightmost n retained sites, starting with the original tail and working leftward as in 1980D. Each enlarged suffix is again the conjugate of the corresponding bare sum by a number-preserving unitary. Sites left over at the beginning remain unchanged. Therefore the adjoint error is bounded by 2^(−n)η_k^(floor(n/k)/2). Its lowering counterpart is smaller by s. Choose m=ceil((1+A_k/2)n) input spins where

    A_k=2+log₂(1+b² S_k)/k.

The omitted tail has norm at most 2^(−m). The two spin proxies have norm at most one. By 1975E the uncompressed Shannon loss is O(2^(−n A_k)). Thus β₋≥A_k, and in fact β₋≥F(A_k) using the thermal cutoff of 1981B–C. In particular, the first bound needs neither a free label nor an erasure flag.

## CC1983D · PROVED · Matching the converse
For x=b² and b≤1/2, d_j≤1+4·4^(−j), hence S_k≥k−16/3 using 1/(1+y)≥1−y. Also S_k≤k/(1−x). From ln(1+y)≥y−y²/2 for y≥0,

    (β₋−2) ln 2 / x ≥ 1−16/(3k)−x k/[2(1−x)²].

Take k=ceil(1/b), finite at each fixed b. The right side is 1−O(b). The unrestricted upper bound of 1978A gives (β₊−2) ln 2 / x ≤ −ln(1−x)/x ≤ 1/(1−x). This proves A. More generally k→∞ with b²k→0 suffices for the limit. Keeping k fixed loses the factor Σ_{j<k}1/(1+4·4^(−j))/k<1 in this lower certificate. Passing to unbounded k at fixed b first instead drives A_k to two.

## CC1983E · PROVED · Next-order cost of this bound
This refinement was added after the leading-order comparison. Let C=Σ_{j≥0}4·4^(−j)/(1+4·4^(−j)) and G_k=ln(1+x S_k)/(kx). Then

    sup_{k≥1} G_k = 1−√(2C) b + o(b).

Indeed S_k=k/(1−x)−C_k(x), where C_k is the sum for j<k of c 4^(−j)/[(1−x)d_j]. These terms have a uniform summable geometric majorant for x≤1/4. Thus C_k(x)→C whenever b→0 and k→∞. For bk tending to a positive finite t, Taylor expansion gives G_k=1−b(C/t+t/2)+o(b). Taking t=√(2C) gives the lower estimate on the supremum.

For the reverse, a maximizer exists for fixed b since G_k tends to zero as k grows. By D its value is at least 1−O(b). Thus k→∞ by the fixed-k loss. Also xk→0 since ln(1+y)/y is strictly decreasing for y>0 and S_k/k→1. The exact decomposition
1−G_k=C_k(x)/k−x/(1−x)+(S_k/k)[1−ln(1+xS_k)/(xS_k)]
then bounds 1/k and xk by O(b): both positive terms have coefficients bounded below for large k and small xk, using 1−ln(1+y)/y ∼ y/2. Consequently bk stays in a compact subinterval of (0,∞). Apply the expansion on each convergent subsequence and minimize C/t+t/2. This proves the statement for the certificate. It does not imply an unavoidable cubic correction to the optimal power.

At p=1/5, λ=1/128 and k=5, the exact rational check (1+b² S₅)^5>2^7 yields β₋>2+7/25=2.28, improving the 1982 certificate of 2.15. The upper bound remains log₂(25/4).

## CC1983F · NUMERICAL · Controls
[Exact controls](checks/control.py) and [output](experiments/control.txt) test the joint tangent, the cross terms and the quadratic minimizer using rational arithmetic. The asymptotic argument is independent of these checks.
