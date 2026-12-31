# CLOSED · Memory decay and independent resets

## Record check

[657-1](../phase-657-source-memory-frontier/FINAL-MEMO.md) reopens for quantified decay. [Search limits](bibliography/README.md). The uniform tilted chain, physical transfer regime and finite example were selected during analysis. [Exact checks](checks/reset.py), [receipt](experiments/reset.txt). No priority claim.

## MRL1 · PROVED · The density-path benchmark

Consider n unknown slots partitioned into B known nonempty independent runs of lengths L_j. The source supplies an exogenous random path of four-dimensional code densities ρ_i of common unknown mean μ. Within each run assume

    E tr[(ρ_i−μ)(ρ_j−μ)] ≤ r^|i−j| (1−tr μ²),    0≤r≤1.

This is a covariance envelope, not a microscopic decay derivation. The target is the ensemble density, with squared Hilbert–Schmidt loss. First grant an oracle revealing the density path, not the underlying law. This differs from observing one copy and from the history-conditioned target in SMF1.

Define m=B+(n−B)(1−r)/(1+r). Give a singleton weight one; in every longer run assign endpoint weights 1/(1+r) and interior weights (1−r)/(1+r). Divide by m. The raw weights sum to m and multiplying by the block matrix with entries r^|i−j| yields the ones vector by geometric summation. Thus the weighted mean A has variance ≤(1−tr μ²)/m. For r<1 these weights minimize the envelope quadratic over normalized weights: the kernel is positive definite by the independent-innovation recursion with coefficient r and innovation variance 1−r²; the cross term with any zero-sum perturbation vanishes. At r=1 only block totals matter.

Shrink A toward I/4 with weight √m/(1+√m) on A. The variance and squared bias combine to give risk ≤3/[4(1+√m)²]. At r=1 this is exact for any B, as it is at r=0 with m=n. Indeed repeat a categorical basis state throughout each block at r=1, or draw independently every slot at r=0. With m independent labels of law p, a symmetric Dirichlet prior of total mass √m yields posterior mean (counts+√m/4)/(m+√m) by multiplying the density by the likelihood. Its risk is constant at the upper bound by the categorical variance identity, proving minimax equality. This recovers 3/16 for one locked run.

## MRL2 · PROVED · Sharp leading constant for unmarked decay

As m tends to infinity the oracle minimax risk is (3/4+o(1))/m, including triangular arrays of block lengths and r. This is a worst-class result. No events marking loss of memory within a run are revealed.

Use a four-label stationary chain independently restarted at each boundary, encoded as orthogonal code states. Let h_i be rows of a four-by-three real matrix with orthonormal columns perpendicular to constants. For θ in a centered cube of radius m^(−1/4), set v_i=h_i·θ, ε=2m^(−1/4), so |v_i|≤ε. For sufficiently large m set s=max(0,1−(1−r)(1+ε)/(1−ε)) and

    K_ij=s δ_ij+(1−s)/4,
    P_ij=K_ij(1+v_j)/(1+s v_i),
    π_i ∝ (1+v_i)(1+s v_i).

These rows sum to one and satisfy detailed balance. If s>0 every entry dominates (1−r)/4. The oscillation of any function under P contracts by r after subtracting this shared component, hence every nonconstant eigenvalue has modulus ≤r. For s=0 rows are identical. Reversibility then gives the required covariance envelope by applying the spectral bound to the four centered indicators and summing.

At zero the initial score is (1+s)h_i, and the transition score h_j−s h_i. Their Fisher matrices are (1+s)² I/4 and (1−s²)I/4. At nonzero θ the initial score is the centered version of h_i/(1+v_i)+s h_i/(1+s v_i), and the transition score is h_j/(1+v_j)−s h_i/(1+s v_i). Initial Fisher differs by O(ε). The stationary transition Fisher differs by O(ε(1−s)): off-diagonal probabilities are O(1−s) with relative change O(ε) when nonzero and the diagonal scores equal (1−s)h_i/[(1+v_i)(1+s v_i)]. This also covers s=1 with deterministic transitions. By conditional centering the total data Fisher is therefore

    (1+s)² m I/4 + O(εm),

since (1−s)/(1+s) differs from (1−r)/(1+r) by O(ε(1−r)), including the clipped case.

Take independent normalized cosine-squared priors on the cube as in FRG1; total prior information trace is 3π²_math √m where π_math is the circle constant. Project the diagonal estimation error onto the three columns h. Integration by parts against the full joint score pairs it in expectation with the trace of the projected mean derivative, 3(1+s)/4+O(ε) by differentiating π. The prior vanishes at the boundary. Squaring and dividing by total score second moment via Cauchy–Schwarz gives (3/4+o(1))/m. Projection cannot increase loss. Since labels reveal every supplied state, even quantum processing of their copies cannot beat this lower bound in the uninformative-device subclass.

## MRL3 · PROVED · Transfer to actual counts and its limits

For the physical upper bounds impose SMF2, including trusted private reversals and phase references, conditional on the entire latent path. Given that path and the past, the input marginal must be the designated ρ_i. Other allowed correlations are unchanged. Only the controller is blind to the path. If slot weights w sum to one, multiply each matched unknown score by its weight. The SMF2 martingale variance terms 3/n and 9/n become 3Σw² and 9Σw²; deterministic perturbation allowances are unchanged for nonnegative weights. Calibration and phase blocks remain separate. Thus nominal state-estimation RMS around the weighted path is O(√Σw²+1/√n) with proportional standards and references.

In the slow-memory regime r→1, shortest run length tending to infinity and m→∞, the oracle leading constant is attainable even with one copy per slot and nominal calibrated readout. Spread each raw endpoint weight uniformly over its nearest h slots, choosing h→∞, 2h≤min L_j and h(1−r)→0. The raw sum stays m. For the envelope kernel each moved unit vector changes in kernel norm by ≤√(2h(1−r)), since 1−r^h≤h(1−r). Summing the two endpoint changes per block and squaring across independent blocks costs ≤8Bh(1−r)=o(m) in squared kernel norm. Thus the new normalized envelope variance factor is ≤(1+o(1))/m. The maximum normalized weight is o(1/m), so Σw²=o(1/m). Measurement RMS is negligible on the 1/√m scale. The lower bound of MRL2 applies. This does not assert oracle efficiency for fixed r<1 or fixed nonzero control errors.

For a finite example retain SMF2's perturbed budget, 70000 unknown slots and 30000 controls. Use equal run lengths L and uniform unknown weights. The variance factor is bounded by

    v=min(1/B, [(1+r)/(1−r)−2r(1−r^L)/(L(1−r)²)]/n)

by summing the kernel. The receipt replaces r^L by its upper bound 1/(1+L(1−r)). Shrink the reconstructed density toward I/4 with weight t=1/(1+√v) on the estimate (rounded conservatively in the check). The squared risk is at most

    [√(.75 max(t²v,(1−t)²)) + t√.061]².

At r=.9999 the ceiling is .206 for one run and .092 for 100 independent runs. These compare upper bounds only. The latter assumes 99 physical restarts outside the attempt count, stable electronics and a shared phase frame; no reset duration has been budgeted.

## OPEN

Derive a covariance envelope from a physical memory channel, price reset time and phase reacquisition, and handle fixed-r quantum readout noise. Independence between experimental runs is not certified by the transcript.
