# CLOSED · A regularity threshold for recovering the protected price
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1500-4. Boundary arguments and finite illustration are post-design. Use 1496 A–C and [1500](../phase-1500-phase-memory/FINAL-MEMO.md). Let a=.4, t=a√g, g in [.992,1]. For each line j the phase at use i is φ_j(i/N), an unknown deterministic real function with |φ_j(u)−φ_j(v)|≤H|u−v|^α, 0<α≤1 and fixed H>0. The four paths may differ. This is a fixed normalized scan with more samples, not a fixed clock and an ever longer period of drift. Each phase is a scalar rotation on the whole selected mode before the channel, not an intra-waveform modulation. As in 1500 A the converse covers arbitrary protected strategies for unavoidable input phases, or fixed bonding preparations with arbitrary readout for reference phases. The upper bound uses the latter passive interferometer. Baths are fresh and otherwise as in 1496.

Let R_N be worst squared calibration error minimized over the specified strategies. Then

    α>1/4:  lim N R_N = 3.
    α<1/4:  lim N R_N = 21/4.
    α=1/4:  3 < liminf N R_N ≤ limsup N R_N < 21/4.

The critical constant is not determined.

## CD1501A · PROVED · Causal two-axis reconstruction
Measure a balanced difference Y in {−1,0,1} along any chosen unit phase axis u. With v_i=√t(cos φ_i,sin φ_i) the conditional mean is u·v_i and E Y²=p=(1+t)/2. Indeed the hopping observable has this mean, while its square projects onto a single electron in the pair. In the equal bonding superposition the probabilities of that event in the two input branches average to (1+t)/2 as in 1499 B. Across different pairs these outcomes factor for fixed axes: each local spectral projector is a combination of identity, hopping and its square. Partial expectation on its bonding pair turns hopping into its scalar mean and the square into p times environmental identity by cancellation of the two occupation terms. All factors are pairwise even and input pairs are independent, so correlated bath occupations do not change these products. This also gives sequential conditional laws for choices based on past outcomes.

Within a line block of b uses let D bound phase variation. Spend an even m pilot uses equally on two orthogonal axes. Orient a unit vector e along the vector of pilot sample means (choose any axis at zero). For remaining k=b−m uses draw independent fair signs σ and measure along √(1−s)e+σ√s e_perp, 0<s≤1/2. Put

    X_i=Y_i(e/√(1−s)+σ e_perp/√s),
    T=Σ_{i≠j} X_i·X_j/[k(k−1)].

Conditional on pilots E X_i=v_i. Thus E T is the pair average of t cos(φ_i−φ_j), independent of pilot errors, with bias at most tD²/2. For any average w of the remaining v_i, E(w·e_perp)²≤B=(√(2.8/m)+2√t D)²: the pilot component variance sum is at most 4p/m, and each coordinate of its mean differs from the corresponding coordinate of w by at most √t D. Use distance to the pilot vector to bound perpendicular projection.

Expand X_i=v_i+ε_i. The linear error is (2/k)Σ ε_i·w_i for w_i the mean excluding i. The quadratic error has zero covariance with it and only identical unordered pairs contribute to its variance by conditional independence. For D≤1 the averaged variance of X_i·w_i is bounded by

    Q=p[t/(1−s)+B/s]−t²(1−D²/2)²,

since the uncentered second moment matrix in these axes is diagonal with entries p/(1−s), p/s. Also E||ε_i||²≤1/s since p≤.7 and s≤.3 (henceforth impose s≤.3). Therefore Var T≤4Q/k+2/[s²k(k−1)]. No pilot fluctuations enter the conditional mean.

Choose b=floor(N^β), 0<β<1−1/(4α), m asymptotic to √b, s=b^(−1/4) for sufficiently large N. Use complete blocks, dropping fewer than b uses per line. Then D≤H(b/N)^α=o(N^(−1/4)), B/s tends to zero and Q=t(1−t)/2+o(1) uniformly. Average T over all blocks and lines. The bias is o(N^−1/2) and the scaled variance is at most t(1−t)/2+o(1). Project to the t interval and apply g=t²/a² with Lipschitz constant 5. This gives 3 since t≤.4. The clean lower bound of 1496 C applies at zero drift.

## CD1501B · PROVED · A continuous adversary
For each line and sample choose independent fair signs times amplitude δ and interpolate linearly between sample times, extending constantly at the left edge. These paths satisfy the promise if 2δ≤H N^−α by the slope bound at distances below 1/N and the range bound above. Averaging over paths replaces each phase by the dephasing channel with off-diagonal multiplier cos δ, including on entangled probes (the mode number has eigenvalues zero and one). This is exactly an independent binary sign channel of mean cos δ. A prior on these paths gives a minimax lower bound.

On the 1496 B tracial bath, 1500 A reduces the averaged experiment to four independent labels per aperture. Each has flag probability p and conditional sign mean h(t) cos δ, h(t)=2√t/(1+t). Write h as a function of g below. For α<1/4 take a g interval [g₀,g₀+w_N] around an interior left endpoint with N^−1/2 ≪ w_N ≪ N^−2α. Choose cos δ=h(g₀)/h(g). The derivative is bounded and h positive, so δ=O(√w_N) by 1−cos δ≥2δ²/π². The conditional signs carry no information along this path. The squared-cosine prior of 1495 C costs O(w_N^−2)=o(N). Only flag information I₀(g)=4(dt/dg)²/(1−t²) remains. Taking g₀ toward one gives reciprocal 21/4. The flag estimator of 1497 A attains it for all paths since the flags ignore phase.

## CD1501C · PROVED · Critical regularity loses some but not all advantage
For α=1/4 take cos δ=1−z/√N with z in [0,H²/32]. The same cosine inequality ensures admissibility for large N. Give z a fixed independent squared-cosine prior of finite score variance J. For g use a fixed narrow interior prior. Write u=h(g)(1−z/√N), c=4p/(1−u²). The information entries for N apertures, normalized by N, √N and 1 respectively, are

    I_gg/N=I₀+c h'²(1−z/√N)²,
    I_gz/√N=−c h'h(1−z/√N),
    I_zz=c h².

By integration by parts against the joint likelihood and prior, the estimation error has inner products 1 and 0 with the two joint scores. Projecting the first score off the second and applying Cauchy–Schwarz gives reciprocal of the Schur complement of the averaged information plus prior scores. First let N grow (uniform convergence since h<1), then concentrate the g prior toward one. The limiting scaled denominator is

    I₀+c h'²−(c h'h)²/(c h²+J)

at g=1,u=h. The first two terms sum to 1/3 by the clean sign law, and the subtraction is strictly positive. Hence liminf N R_N>3.

For a strict improvement over flags alone, pair consecutive samples on each line, randomly choose the same one of two perpendicular axes for both, and set F=Y₁²+Y₂²−1 and C=2Y₁Y₂. Then E F=t, E C=t cos Δ, Var F=(1−t²)/2 and Cov(F,C)=(1−t)t cos Δ, using Y³=Y. Thus Var F−Cov≥(1−t)²/2≥.18. Average (1−w)F+wC over 2N+O(1) independent pairs, w fixed in (0,1). The scaled mean squared error for t is at most

    (1−t²)/4 − .18w + (9/2+t²H⁴/4)w² + o(1)

by |C−F|≤3 and |Δ|≤H N^−1/4. Choose w small enough for a uniform strict improvement. Squaring the average and dividing by a² multiplies the leading bound by 4t²/a⁴: the fourth error moment is O(N^−2) by expanding centered independent bounded summands and adding the O(N^−1/2) bias, hence the third absolute moment is O(N^−3/2). Project the result to the g interval. Since t²(1−t²)/a⁴≤21/4, the claimed strict upper bound follows.

## CD1501D · PROVED · Finite illustration and limits
At N=100000 take one block per line, m=5000, s=.05 and D≤.005 radians. No smoothness exponent is needed for this example. Using .398<t≤.4 in A gives

    25N [Q/k + 1/(2s²k(k−1)) + (.2D²)²] < 4

by [rational bounds](experiments/). This is an achievable bound before exploiting the narrow prior range. The exact infill threshold does not assert a finite-device threshold. In particular at fixed clock spacing over an expanding duration, the Hölder bound in normalized time can grow with N. The lower construction also requires distinct phase paths on different lines. A single shared continuous phase across simultaneous modes violates its independence premise. The following comparison treats that case. Hardware, priority and all global gates remain open.

## CD1501E · PROVED · A second simultaneous line changes the rough regime
If all four lines have the same phase within each aperture, pair them within each aperture instead of across time. In C now Δ=0, even for an arbitrary deterministic sequence of phases. Use two independent axis coins per aperture. Then Var C=4p²−t²=1+2t and Var(C−F)=1+2t+(1−t²)/2−2t(1−t)≤2 on the interval. At w=.09 the pair variance is at most (1−t²)/2−.0162. The same squared estimator gives limsup N R_N≤21/4−.0162·2·.398²/.4⁴<5.06. Thus even at identical per-line smoothness, synchronized phase noise permits strictly better asymptotic performance than four unrestricted rough paths. The sharp synchronized constant is open. Next bound it for rapidly varying common phase and compare with collective charge readout.
