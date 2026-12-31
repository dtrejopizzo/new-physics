# Finite total Fisher budget
## Record check
[Design](DESIGN.md), [screen](bibliography/) and [SA1856B–E](../phase-1856-star-allocation/ALLOCATION.md). Route 1856-5 required divergent total separate gain. Here the sum of separate gains is at most T. This fixes the statistical normalization of the tangents, not physical energy.

## FB1857A · PROVED · Strict universal improvement
Keep the general star hypotheses and notation of 1856, including arbitrary von Neumann input. Take d=n+1≥2, M>0 and 0<L≤nM/(n+1). Zero loss at L=0 is already settled. Define

    A=M−L,   b=L/n,   r=√(b/A),   H=(√A+n√b)²−M,
    U=T−M>0,   T*=H/(nr)=A[2+(n−1)r].

Then

    C ≤ TH/(T+H) < H.

In (2) of SA1856B use the same invertible smoothed optimal classifier as in SA1856C, but multiply every bounded score approximant by k. In the limit the two squared residuals sum to at most (1−k)²T and the perspective penalty is at most k²H. Take k=T/(T+H). This argument holds even without bounded limiting scores. The bound increases with T. For the supplied entropy experiment T may be the sum of input relative entropies on the accessible algebra.

## FB1857B · PROVED · Exact upper region for all algebras
For T>T* a scalar star attains equality. At T=T*>M this is a supremum. Here and below the supremum ranges over general star models including scalar ones, not just entropy embeddings.

Write B₁=A and B_j=b otherwise. Put S=Σ√B_j and w_j=√B_j/S. Set

    I_j=(T/H) B_j(1/w_j−1).

These sum to T and exceed B_j exactly when T>H w_j/(1−w_j) for that j. The strongest requirement is T>T*. Any such list is realized with Q_j/P=B_j/(I_j−B_j), normalized by P+ΣQ_j=1, and real velocity twice-entry D_j=√(I_j(P+Q_j)). Then the separate gain is I_j, the bottom weight B_j, and the classifier loses L. These are faithful finite models with legitimate local affine derivatives.

By [SO1855C](../phase-1855-score-overlap/OVERLAP.md) the loss is the minimum over allocations z on the simplex of the sum of

    f(B,I,z)= I B(1−z)/(Iz+B(1−z)).

This is convex in z for I≥B. At the proposed w the denominator equals B_j(1−w_j)(1+T/H). Thus the negative derivative B_j I_j² divided by the squared denominator is k² B_j/w_j²=k² S² for every j. This certifies global minimality. Substitution gives Σ k B_j(1/w_j−1)=kH. At a boundary with some I_j=B_j mix the gain vector toward (T/M)B at fixed sum and pass to the limit by continuity on the compact simplex. All these constructions keep M and L exact.

## FB1857C · PROVED · Complete scalar and classical envelope
For M<T<T* set

    v=max(0, r−(1−r)L/U),    w=1−nv.

The exact classical supremum at fixed M,L with budget T is

    G = n A v + (L+U)L(1−v)/(L+Uv).

This includes finite or measurable classical flags with scalar ports and arbitrary local velocities of the star form. On each flag sort the largest B first, breaking ties by index. Their integrated mass is A since a classical classifier picks this maximum. Use w for the largest and v for each other port. For fixed z the function f is jointly concave homogeneous in (B,I) on 0≤B≤I. For 0<z<1 its reciprocal is 1/I+z/[B(1−z)], giving a weighted parallel sum, equivalently the infimum of I t²+B(1−z)(1−t)²/z over real t. At z=0 it is I and at z=1 it is zero. The null pair contributes zero. Pooling the two groups thus bounds the loss by

    f(A,A+x,w)+f(L,L+U−x,v),   0≤x≤U,

where any unspent budget can be added by monotonicity. The local signed-pair measurement is measurable. For the lower witness a single scalar flag suffices.

To maximize this concave function of x, the derivative at zero is

    (nv)² − [L(1−v)/(L+Uv)]² ≤ 0.

Indeed v increases up to r/(1+nr) at U*=T*−M=A(1−r)(1+nr). The first square increases and the second decreases, with equality at U*. Therefore x=0 gives the stated upper bound.

For sharpness take I₁=A and each other I_j=(L+U)/n as limiting data, approached at fixed totals as in B. By permutation averaging and convexity the optimal allocation can be taken equal on the last n ports. Its objective at a common allocation z in [0,1/n] is nAz+f(L,L+U,z). Its derivative is nA−L(L+U)²/(L+Uz)², minimized in the sense of the objective by the stated clipped root v. This proves sharpness. In particular G=L+U when U≤(1−r)L/r. This regime spends the entire common port on the largest weight in the limiting optimizer.

For measurable classical inputs the local formula follows by the same finite-effect refinement and integrated Schwarz argument as SO1855C. Each scalar effect matrix is measurable and bounded. Its positive square root supplies measurable ray columns. Posterior reports on the signed pairs are measurable with finite second moment by the separate information bound. No continuous choice of optimizers is needed.

## FB1857D · PROVED · A concrete remaining gap
Take d=2, A=4, L=1, M=5, T=6. Then T*=8, v=0 and the classical supremum is 2. The universal bound is 12/5 since H=4. Thus the unrestricted supremum lies in [2,12/5]. This does not exhibit quantum advantage. The pooling proof uses the ability to sort scalar bottom densities without changing the other score column. A general classifier need not commute with the reference state. Whether noncommuting models exceed 2 in this example is OPEN. Fixing T exactly instead of using a cap gives the same stated sharp regions because the witnesses spend the full budget.
