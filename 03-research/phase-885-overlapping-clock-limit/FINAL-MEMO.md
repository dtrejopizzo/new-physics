# CLOSED · Overlapping transitions with a weak kinetic reference

## Record check

[884](../phase-884-aliased-phase-matching/FINAL-MEMO.md) AHMC1 gives a common lift tested on visible gaps. AHMC2 handles matchings only. [882](../phase-882-three-rail-variational/FINAL-MEMO.md) treats one overlapping triple. Here the number of shared vertices is arbitrary. [Search](bibliography/).

## OCLK1 · PROVED · Leading optimum for chains

Use AHMC1 including independent Haar inputs, synchronized pure kinetic preparation with bounded compact positive energy density, invariant deferred collective detection and total variation factorization of actual errors after independent symmetric additive angular blur. Take a finite set of distinct integer marks with thresholds λ_j=constant+Δ m_j, Δ>0. Fix g>0 with at least one edge of difference g. Require every pair at distance 2g to have its midpoint present (in particular consecutive integer spectra qualify). Write

    A = sum_edges (r_j+r_k),   w = √v/(gΔ),
    C = max_j sum_{k adjacent to j} (r_j+r_k)/√(r_j r_k).

All populations are strictly positive. Let H be the supremal absolute averaged g cosine in the asymptotic closure. Assume a_g and a_2g nonzero. Then for Cw/√A ≤ 1/2,

    |a_g| w √A (1−Cw/√A) ≤ H ≤ |a_g| w √(A+2w).

Thus H/(|a_g|w) tends to √A at fixed spectrum and populations. Take the many-copy limit first for each packet, then shrink its energy spread. No uniform sample cost follows. For uniform populations and consecutive D marks, A=2(D−g)/D and C≤4. In particular at g=1 the coefficient tends to √2 with increasing D. This is a Fourier contrast, not mutual information or a probability of success.

### Upper bound

Let S_h be the sum of lifted real entries at distance h and K_h the forward unit skew test on that gap. Its norm is ≤2 by writing it as a partial shift minus its transpose. Hence AHMC1 with 2g gives |S_2g|≤w since tr R=1 and b=2gΔ S_2g. A missing doubled gap has zero sum. The diagonal of K_g K_gᵀ counts neighbors. Two distinct rows share a column only across a midpoint and their signs there are opposite. Thus the trace against R equals A−2S_2g by midpoint completeness. Discarding the nonnegative diagonal penalty gives S_g²≤w²(A+2w). The observed cosine is a_g S_g. When a_2g vanishes the doubled test is unavailable under the post-noise factorization assumption. For marks 0,1,2,4 with g=1 the trace sees only the pair 0,2 while the doubled sum also sees 2,4. The argument does not cover arbitrary holes.

### Construction

Put P=diag(r), q=Cw/√A and t=w(1−q)/√A. Choose R=P+X with symmetric off-diagonal X_jk=t(r_j+r_k) on g edges and zero elsewhere. The normalized perturbation P^(−1/2) X P^(−1/2) has norm ≤q by absolute row sums, so R is positive definite. For every skew K write Q=tr(P K Kᵀ). Then

    tr(R K Kᵀ) ≥ (1−q) Q,
    sum_j (K R)_jj²/r_j ≤ q² Q.

Indeed the diagonal entries divided by √r_j are row inner products of (K_jk √r_k)_k with the normalized perturbation row, each of the latter having norm ≤q. Also b²/v≤t² A Q/w²=(1−q)² Q by weighted Cauchy–Schwarz on edges. Since (1−q)²≤1−q−q² for q≤1/2, the full [883](../phase-883-multiphase-energy-frontier/FINAL-MEMO.md) MPVF3 synthesis applies using scalar characters as in AHMC2. Its symmetrized product comparison and marginal estimates survive noise by contraction. This gives S_g=tA. For disjoint uniform pairs the exact AHMC2 expression divided by |a_g|w tends to √(2L/D), consistent with the chain limit.

## OCLK2 · CONDITIONAL · Timing budget under independent Gaussian jitter

Assume a linear phase readout at angular frequency Ω>0 in radians per second and independent centered Gaussian timestamp errors of standard deviation τ seconds added after the ideal report. For frequency index h the characteristic integral at hΩ is exp(−h²Ω²τ²/2) (integration by parts gives φ′(s)=−τ²sφ(s), φ(0)=1). Wrapping does not change integer characters. Both required harmonics survive any fixed finite τ. Relative to zero jitter the leading optimal coefficient retains at least fraction 0<β<1 exactly when

    τ ≤ √(2 log(1/β))/(gΩ).

This is a readout precision requirement only. A shared drift, a vanishing transfer coefficient, or a bandwidth limit on coherent capture requires a separate model. At finite spread the ratio of optima need not equal the transfer coefficient because the admissible TV condition is imposed after noise.

## OPEN

Match the finite-spread frontier for shared channels and price finite observations when the doubled harmonic is attenuated. Physical implementation, calibration and priority remain pending. All four gates stay open.
