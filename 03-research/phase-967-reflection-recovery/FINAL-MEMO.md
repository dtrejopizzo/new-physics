# CLOSED · Direct reflection test and a three-direction obstruction

## Record check

[966](../phase-966-irreducible-spin-memory/FINAL-MEMO.md) ruled out universal flagged compression. Here the [953 channel](../phase-953-general-modular-recovery/FINAL-MEMO.md) stays fixed and only the score tests change. [Design](DESIGN.md), [sources](bibliography/). No priority claim.

## RRC1 · PROVED · Arbitrary-memory reflection certificate

Fix the faithful memory and trusted tracial spin game of [961](../phase-961-paired-cone-frontier/FINAL-MEMO.md), including arbitrary accessible von Neumann memory N. Fix 0<s²≤1/3, c=√(1−s²), longitudinal axis e and transverse unit circle. For each family member put

    g(v)=||ρ(((c e+s v)·σ) tensor ·)|_N||,
    E(v)=(g(v)+g(−v))/2,    O(v)=(g(v)−g(−v))/2,
    P=max_v E(v).

The norm is the norm of the signed normal functional. In particular g is continuous and s-Lipschitz in chord distance. Let F be the root curve of PCF1. The common recovery gives root fidelity f≥F(P): use a maximizing pair as a mathematical test in PCF2–3 and WRF2. That proof bounds the very same 953 channel for every direction. No extra experiment is required by the statement.

For a centered list with weights w_j let t=Σ w_j g(v_j) and define

    δ = min_b max_v |O(v)−b·v|,

with b a transverse vector. The minimum exists by coercivity. Centering gives t≤P+δ, hence

    f ≥ F(max(0,t−δ)).

In fact the sharper certificate f≥F(t) holds whenever a b exists with g(v)≤P+b·v on the list. In particular it holds when the odd part is linear. For the class where this condition holds for every member the worst-family curve is exactly F, since the Bell assignment families of PCF4 have constant g. This includes the fully reflection-symmetric subclass.

A sufficient algebraic condition is invariance of the accessible state under the trusted half-turn about e combined with a normal memory automorphism: precomposition by that automorphism preserves the signed norm and swaps v with −v. If the state differs from its transform by at most ε in predual norm then δ≤ε/2 by contraction. The same statement holds for an infimum over such automorphisms. It does not assume that the automorphism extends to the full environment.

## RRC2 · PROVED · Irreducible test with no large rank-one overlap

In [ISM1](../phase-966-irreducible-spin-memory/FINAL-MEMO.md) take e=Z and memory unitary diag(1,−1,1). Its conjugation negates both nearest-neighbor coherences and leaves the diagonal fixed. Combined with trusted Z it preserves the entire accessible density, including the Bell term. Therefore the high-score irreducible triple satisfies the direct reflection bound, independently of the numerical Bell overlap. It remains impossible to compress it losslessly by ISM2.

Tensor its visible qutrit with an independent tracial m-level spectator. Every accessible joint rank-one test now has probability at most 1/m by the density operator norm. The same reflection works, and any successful flagged compression could simulate the spectator on the original input, contradicting ISM2. This removes dependence on one dominant rank-one test. It does not imply irreducibility on the enlarged space. A common type III product spectator likewise preserves the score and obstruction.

## RRC3 · PROVED · Exact reduction of the search for a violating design

For a fixed state define T as the maximum score over all finite centered lists on this circle. Then

    T = min_b max_v [g(v)−b·v] ≥ P.

The upper bound follows by averaging. At a minimizing b (coercivity), zero is in the convex hull of the maximizing directions. Otherwise strict separation and a sufficiently small displacement of b reduce the maximum, by continuity on the compact circle. Carathéodory in the plane supplies at most three maximizing directions whose positive weights give zero mean. They attain the dual objective. One direction is impossible and two must be antipodes with equal weights. In particular T>P requires a triangle. Equivalently T=P exactly when some b satisfies |O(v)−b·v|≤P−E(v) on the whole circle.

A stronger finite-family statement needs care with quantifiers. For the specific 953 channel, a single member with f<F(t) would also fail its certificate at a maximizing centered triangle for that member. This does not transfer an arbitrary family minimax violation to one fixed triangle by choosing different lists per member. For a common original list one can decompose its weight vector into a convex mixture of centered weight vectors on at most three entries by the three linear constraints. If the same channel is certified for all these tests then one component attains at least the original score per member, proving the certificate. Thus triangles suffice to prove the universal channel statement.

## RRC4 · NO-GO · Centering alone does not control reflection

Take c=24/25, s=7/25 and three equal azimuths at angles 0,120,240 degrees measured from x in the transverse plane. Construct a classical visible bit correlated with opposite pure trusted directions ±r, equally likely, where r=(−√(1−z²),0,z) and c z=s√(1−z²)/2. Set b=s√(1−z²)>0. Its norm profile is b |1/2−cos θ|. At the three azimuths the mean is 5b/6 while P=b. This alone does not violate the reflection ceiling. Instead mix three independently flagged copies rotated by 120 degrees each. Their common averaged profile at the query azimuths is 5b/6, and at opposite azimuths it is b/2. The paired envelope is

    (b/3) Σ_{k=0}² max(1/2, |cos(θ+2πk/3)|).

At most one cosine magnitude can be below 1/2 since those open arcs are disjoint modulo π. If none are below, the absolute sum is at most 2 by the signed sums of trine vectors. Otherwise the other two magnitudes sum to at most √3 by taking their signed sum. Hence P≤b(1/2+√3)/3<5b/6. This gives strict T>P.

Mix this construction with a separately flagged Bell pair of weight 99/100. Its profile is identically one, so strict separation survives above c. This example belongs to the solved polarized flagged class of [965](../phase-965-optimal-scalar-cones/FINAL-MEMO.md) (the classical bit can be stored in a diagonal qubit). Thus failure of reflection alone does not imply failure of recovery. In particular any actual violation must evade both tests, not just have a nonlinear odd profile.

Next test a joint certificate allowing a decomposition into reflection-controlled and polarized classical parts. The general unpaired high branch remains open.
