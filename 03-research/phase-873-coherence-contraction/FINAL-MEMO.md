# CLOSED · A fourth-root converse for Fourier sum receivers

## Record check

[872](../phase-872-stationary-ladder/FINAL-MEMO.md) SCRL4 bounds the debit proxy, not the surviving coherences. The proof below instead contracts a functional of the actual averaged quantum memory before each independent signal. [870](../phase-870-sequential-reference-cost/FINAL-MEMO.md) supplies the sum instrument and [868](../phase-868-static-reference-readout/FINAL-MEMO.md) the sector harmonic argument. [Search limits](bibliography/), [check](checks/decay.py), [receipt](experiments/decay.txt). A tested 650-level exclusion failed and is not used.

## Model

Maintain a nondegenerate integer ladder within P consecutive charges per classical history, counting blank levels. The origin may depend on history. Incoming D-level sine signals have independently variable phases. Require a report on each arrival before future inputs. At every step apply the SRMC2 Fourier sum instrument to the ladder and incoming signal. Then permit arbitrary charge-covariant recovery with invariant classical labels, including history dependence, discarded invariant supplies, and losing branches. No extra quantum memory survives. The sum step may have a larger temporary output. Free translation of charge origin and phase corrections are allowed. As in 870, processing is blind to kinetic coherence. A uniform guarantee for every phase vector implies the independent uniform prior guarantee used below.

## ACCX1 · PROVED · A recovery monotone

For a subnormalized ladder state with populations q_n and absolute adjacent entries e_n put

    g_n = √(q_n q_(n+1)),    L = sum_n e_n²/g_n,

zero on zero denominators. By positivity e≤g, hence L≤sum g≤trace. Also (sum e)²≤L times trace. Add L over classical branches, integrating for densities. It is homogeneous.

For any covariant recovery as above, total L cannot increase. Refine the Kraus operators by shift as in SRMC2. For one such operator |n> maps to a_n |n+s>. Its contribution is exactly sum |a_n a_(n+1)| e_n²/g_n. Summing Kraus labels gives at most L by Cauchy–Schwarz and trace preservation. Forgetting labels cannot increase it: the geometric mean of summed neighboring populations dominates the sum of their geometric means, and squared modulus divided by that sum is bounded by the sum of the individual quotients by Cauchy–Schwarz. The argument also applies to measurable outcomes by taking trace densities. Null branches may be retained as incoherent memory.

## ACCX2 · PROVED · Strict contraction at every addition

Write r_j for the incoming sine populations and C_D=sum_j √(r_j r_(j+1)). Conditional on past classical history the fresh uniform phase averages its signal to the diagonal. Thus every Fourier result has the same normalized memory update, a mixture of translations by j with probabilities r_j. This follows directly from the sum Kraus operators, since all j≠j' terms vanish. Retaining the angle does not weaken the following bound. In a single branch let p=q*r. Define

    x_n=e_n/√g_n,   v_l(j)=√r_j x_(l−j),
    a_l(j)=√(r_j q_(l−j)/p_l),   h_l(j)=√(a_l(j) a_(l+1)(j)).

Use zero extension and set a_l=0 when p_l=0. Otherwise a_l is a unit vector. We have sum_l ‖v_l‖²=L. Triangle inequality on translated coherences gives L_after≤sum_l (v_l·h_l)². Since v_l is nonnegative,

    (v_l·h_l)² ≤ (v_l·a_l)(v_l·a_(l+1))
                 ≤ [(v_l·a_l)²+(v_l·a_(l+1))²]/2.

Write d(v,a) for distance to the span of a, including the zero subspace. Thus the actual loss Δ=L−L_after bounds half the sum of squared distances of v_l to both neighboring spans. The key point is that v_l and v_(l+1) share the comparison line a_(l+1).

Let J be the real skew matrix with superdiagonal 1 and subdiagonal −1. Its norm is at most two by the shift triangle inequality. For any shared line a, projecting the first vector and then the second yields

    |vᵀJw| ≤ 2[d(v,a)‖w‖ + ‖v‖d(w,a)],

because the bilinear form vanishes on collinear vectors. Sum over adjacent l and apply Cauchy–Schwarz to the two arrays of residuals. This gives

    |sum_l v_lᵀ J v_(l+1)| ≤ 4√(LΔ).

But expanding and shifting the index gives exactly C_D (L−sum_n x_n x_(n+2)). Separating even and odd coordinates of x, the longest path has length H=ceil((P−1)/2) since there are P−1 potential edges. The sine Rayleigh maximum bounds the overlap by cos(π/(H+1)) L. Consequently, for P≥2,

    L_after ≤ (1−γ_P) L,   γ_P = C_D² [1−cos(π/(H+1))]² / 16.

For L=0 the result follows directly. For P=1 there is no adjacent coherence. The result uses no stationarity or lower bound on any edge population.

## ACCX3 · PROVED · A necessary and sufficient exponent

At the next arrival even an arbitrary invariant measurement of memory and signal has uniform-prior squared-error risk at least 1−C_D L_total. To see this take one subnormalized history and an outcome effect with diagonal values E_(n,j). The outcome mass is p=sum q_n r_j E_(n,j). Write w_(n,j)=√(r_j r_(j−1) E_(n,j) E_(n+1,j−1)). Invariance and uniform phase integration bound the unnormalized posterior harmonic by sum e_n w_(n,j). Its square is at most

    (sum (e_n²/g_n) w_(n,j)) (sum g_n w_(n,j)).

The second factor is at most p by the arithmetic-geometric mean on paired diagonal masses, each used at most twice with weight one half. Integrate the first factor after canceling p: the square roots of paired effect diagonals integrate to at most one. This gives the claimed posterior second moment bound by summing histories. It covers arbitrary report radii and refinements of the current outcome.

In particular for initial sine length M and N questions the last risk obeys

    R_N ≥ 1−C_D C_M (1−γ_P)^(N−1).

The initial L equals C_M. Under uniform independent phases, the conditional memory used here is the past-phase averaged state given the entire invariant history. Linearity justifies propagating this ensemble before each new independent arrival. No claim is made about the coherence of individual pure trajectories.

For any fixed last-risk requirement R_N≤ρ<1, this forces

    (N−1)γ_P ≤ log(C_D C_M/(1−ρ)).

A negative right side already precludes the target. Since 1−cos t≥2t²/π² on [0,π], γ_P≥C_D²/[4(H+1)^4]. Therefore for any fixed D,M≥2 and fixed tolerance 1−(C_D C_M)² < ρ < 1 the minimum capacity for all marginal risks ≤ρ is Θ(N^(1/4)) in this model, by the matching construction of 872. The upper bound permits a blank enlargement and incoherent random translation before the first signal. ACCX1 covers that initialization. The lower bound also allows arbitrary invariant measurement for the final question. It does not cover a different joint signal-memory instrument at earlier steps, retaining the incoming rail as a quantum auxiliary, or exploiting kinetic coherence.

## ACCX4 · CONDITIONAL · Finite comparison

At D=6144, M=P=502 and N=100000 the scaled final risk exceeds 5.737288, excluding 3.94. The [check](checks/decay.py) uses the earlier rational cosine intervals and (1−γ)^n≤1/(1+nγ). At P=600 and 650 this test no longer excludes 3.94. Neither is an existence certificate. An exploratory calculation used a denominator four instead of sixteen in the contraction before accounting for the skew norm. It was discarded and all reported numbers use sixteen and the posterior second-moment bound. The finite constants remain far apart from the sufficient 500501 levels in 872.

## OPEN

Does every high-scoring causal instrument force a comparable contraction, even if it retains partial which-input information? Price kinetic energy coherences and compare rigorously with fourth-power laser limits. All four gates and priority remain open.
