# CLOSED · Channel skew makes block length matter

## Record check

[811 HDR1–5](../phase-811-harmonic-drift/FINAL-MEMO.md) assumes a common phase, and [807 MVR2](../phase-807-moving-reference/FINAL-MEMO.md) randomizes time order. Here the two copies need not have the same offset. [Search limits](bibliography/README.md), [exact checks](checks/skew.py), [receipt](experiments/skew.txt). The finite moment criterion and quantitative three-step separation were developed during analysis. Priority OPEN.

## DSK1 · PROVED · A necessary and sufficient test at every fixed block length

Keep HDR1 with K=2, one shared classical query per time step, independent preparations and private settings. The two phases now equal

    θ_t + δ_t ± ε_t,     |ε_t|≤s≤π/2,     dist(δ_t,δ_(t+1))≤d≤π.

Only the center has a step cap. The signed half-difference ε can change adversarially but is predetermined. Both offsets reset freely between known blocks of length m≥2. The cost remains eight incident electrons per step. Fix positive single-copy response, β,h and fixed m. The goal is consistency of the continuous field modulo rotation. The isolated scalar alias of HDR2 remains possible at d≥π/2 by setting skew to zero.

Form a real vector indexed by arrays n_(t,±) in {−1,0,1}. Keep indices with q_t=n_(t,+)+n_(t,−) not identically zero but Σ q_t=0. For each admissible path the entries are

    cos Σ_t [q_t δ_t + (n_(t,+)−n_(t,−)) ε_t].

The field is consistently recoverable exactly when the convex hull of these vectors excludes zero. This finite-dimensional hull includes all path mixtures. It is compact since the path space is compact and any combination can be reduced to dimension plus one points by eliminating affine dependencies.

Necessity. If zero belongs, take the corresponding path distribution, symmetrize by simultaneous negation and add an independent uniform global center rotation. Every Fourier coefficient with some q_t nonzero now vanishes. Terms with q_t=0 throughout are independent of every query phase. The multilinearity argument of HDR2 gives identical averaged records on all fields even for adaptive quantum instruments with inter-step memory. Use independent draws in different blocks, truncating the last one. This is a lower-bound prior on admissible deterministic sequences.

Sufficiency. On each block compute for each retained index the product of the normalized CPF3 complex scores at its positive entries and their conjugates at negative entries. Conditional independence gives the corresponding character mean. Privately choose a uniform subset of time steps (independent fair inclusion) to carry the same target edge, using pilots elsewhere. For each index fix a time j with q_j≠0. Keep the singleton {j} and its complement with inverse probability weighting, conjugating the product in the complement case. The zero total charge then gives mean exp(i q_j θ) times the stated cosine. One can conjugate again for negative q_j. The same blocks serve all indices. All second moments are bounded for fixed m and positive response. Average per edge. The vector of real multipliers has norm bounded below by distance of the hull from zero, regardless of the predetermined paths. Apply HDR4 with repeated frequencies 1 and 2 (sum over entries using their own frequency). Its short-edge inversion and bias proof use only the norm floor and bounded second moments. This gives the field rate upper bound there with constants depending on m and the distance. There is no claim of an efficient hull computation for large m.

## DSK2 · PROVED · Exact two-step threshold

Put c=cos²s. For c>0 let b be the positive root of

    b=c(1−2b²),      b=2c/(1+√(1+8c²)).

For c>0 at m=2 consistency holds precisely for d<arccos(−b). At c=0 the threshold drops to π/4.

Write z=cos(δ₂−δ₁), w=cos ε₁ cos ε₂, H=2z²−1. The hull includes as linear observables wz (average over four cross-channel first-harmonic choices) and H (both channels used at each step). For c>0 consider f=wz−cH. On z≥0,

    f=(w−c)z+c(1−z)(1+2z).

On z=−t≤0,

    f=t(1−w)+(b−t)(1+2c(b+t)).

When d<arccos(−b), the only possible zero has z=1,w=c, where H=1. Thus no mixture zeros both observables. At c=0 take independent equiprobable ±π/2 skews at each time. This erases first harmonics entirely. The second alone suffices for d<π/4 since H>0, and a symmetric choice Δ=±π/4 kills it at or above that cap.

At c>0 and d at or above the claimed threshold, write A=1−2b². Use probability A/(1+A) on Δ=0 with independent fair skews ±s at the two times. Otherwise use Δ=±arccos(−b) fairly and both skews zero. Every first-harmonic cosine has mean (Ac−b)/(1+A)=0. The second has mean (A−A)/(1+A)=0. These exhaust the retained indices. This proves sharpness for c>0.

**Endpoint correction during proof.** At c=0 the extra z=0 branch is not the only issue. For arbitrarily small positive c and z≥0, f can vanish only at z=1. Exactly at c=0 there is no guaranteed first harmonic. The correct threshold is π/4 as shown above, discontinuous in the worst-case model. The limiting positive-c threshold is π/2. For a fixed unknown skew constant within each block, even at s=π/2, within-channel differences remove it and the common second harmonic cancels opposite skews. The original 120-degree threshold then holds, with necessity by zero skew.

## DSK3 · PROVED · Three steps strictly extend the two-step range

Take c=10/17, b=2/5 and e=3/1000. At d=arccos(−b−e) two steps fail by DSK2. Three steps suffice, even though the center moves farther than the two-step threshold. The extra observable is a product of the first pair's second harmonic with a zero-center-charge skew measurement at time three.

For either adjacent pair use G=f+3e, U_i=cos² ε_i and P the indicator of z≥0. For both endpoint indices i,

    G≥0,     |U_i−[1−(1−c)P]| ≤ 5G.

For nonnegative z, directly w≥√(c U_i) gives U_i−c≤(1+1/√c)(w−c)≤3(w−c). Consequently U_i−c≤3z(w−c)+(1−z)(1−c)≤5G. Also 1−H≤4G/c. For negative z with t≤b use 1−U_i≤2(1−w) and f≥b(1−w) by the decomposition above. For b<t≤b+e, 1+2c(b+t)<3, so G≥t(1−w). This proves the bounds.

If the hull contained zero, both pair means of f and H would vanish, hence E G=3e. On the first pair H≤−3/5 when z<0 and H≤1 everywhere, so E P≥3/8. Let H,P refer to that first pair. Moreover E[H U₃]=0 since U₃=(1+cos(2ε₃))/2 and both signs in the cosine product are retained characters. On the second pair |U₃−U₂|≤5G₂₃ because both endpoints lie on the same side of their target c or 1. Hence E|U₃−[1−(1−c)P]|≤5 E G₁₂ + 5 E G₂₃. Using E H=0 and E[H P]≥3/8−(4/c)3e gives the impossible inequality

    (1−c)3/8 ≤ [10+(1−c)4/c] 3e.

The left side exceeds the right by 3333/85000. The same construction works for larger blocks by using triples. The receipt verifies the exact slack, erasing weights and a finite grid of endpoint bounds. The proof is analytic.

## OPEN

Determine the exact three-step threshold and how the skew cap can be certified in an electronic array. The present cap is a hypothesis. At s=π/2 a differential fluctuation can hide even a stationary first harmonic. This result does not provide a physical timing specification without a phase-versus-delay model.
