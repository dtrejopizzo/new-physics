# CLOSED · Conditioning the endpoint test on magnitude

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Keep the [SR1358](../phase-1358-sparse-reference/FINAL-MEMO.md) continuous signal and unknown stationary reference class. For the comparator choose the allowed sparse reference with one adjacent coherence of squared magnitude x=1/256, the other zero, gap-four coherence h₀=1/32 and uniform diagonal. Disclose it and give N=100000 unknown trials to the reference-first class of RA1356C. Compare c=±a, 0<a≤1, giving the comparator even the magnitude. The coherent upper bound still has to cover the whole interval and reference family. Test radii selected after evaluating the bounds.

## MC1359A · PROVED · Exact number bands at fixed magnitude

Write D=diag(d_j) for the signal after angular averaging and R_k for the strictly lower band of its untwirled density at row j+2k, column j for positive a. The sign reversal rotates by a quarter turn, multiplying that band by (−1)^k. Common twirling with the three-level reference keeps only k=1,2 and their adjoints in addition to the diagonal. In particular all diagonal magnitude information is already in D, identical at the endpoints.

Use the [FA1357](../phase-1357-finite-access-gap/FINAL-MEMO.md) coherent-state mixture. Put s=5/2, r=a/(s²−4a²), q=(s+2a)/(1+s+2a). In polar coordinates α=√u exp(iφ), the displacement density in du dφ is proportional to exp(−u[s−2a sin(2φ)]/(s²−4a²)). A coherent-state matrix element adds exp(−u)u^(j+k) exp(2ikφ)/√(j!(j+2k)!). For the diagonal, integrating u first makes d_j a positive mixture of geometric sequences with ratios at most q, since the exponential rate is at least 1+1/(s+2a). Hence d_{j+2k}≤q^(2k)d_j.

The absolute kth angular Fourier coefficient of the exponential modulation divided by its constant coefficient is at most (ru)^k/k!. Indeed after a phase shift the numerator is the sum of (ru)^(2l+k)/(l!(l+k)!) and the denominator the sum of (ru)^(2l)/(l!)² by multiplying the two exponential series. Integrating gives

|R_k(j+2k,j)| ≤ (r^k/k!) √((j+2k)!/j!) d_{j+2k}.

The sum of these squared bounds divided by d_{j+2k} is at most V_k=(r^k/k!)² E u^(2k), using the conditional Poisson factorial moments. Thus V₁=r²(2s²+4a²) by Gaussian moments, V₂≤6r⁴(s+2a)⁴ by dominating u by s+2a times a unit exponential. These inequalities are nonperturbative throughout the interval.

## MC1359B · PROVED · Collective conditioning with a sparse reference

Measure all references jointly by any POVM. Its outcome has the same law at both signs because the reference marginal is maximally mixed. Normalize each effect to trace one, denoting it by T, with outcome law its trace divided by 3^N (use the trace measure for continuous outcomes). The mean T is I/3^N. For a site subset S of size l use reduction T_S. Conditional signal densities have diagonal D tensor power. Off-diagonal terms on S use one band or its adjoint per active site and D elsewhere. For a fixed assignment of band indices k=1,2 to S and orientations, the coefficient is a matrix entry of T_S times 3^l times a product of reference entries of magnitudes √x or h₀. This follows by tracing the product twirl against T. Sparsity is essential: each assigned band has exactly one matching reference edge.

Across all orientations these matrix entries connect complementary words on the cube formed by choosing one of the two edge endpoints at each site. If P is the diagonal mass of this cube, their squared magnitudes sum to at most P²/2: by positivity each is bounded in square by the product of the corresponding probabilities, and complementary pairs partition the cube. Since P≤1 and E P=(2/3)^l, the mean sum of squared coefficients is at most 6^l/2 times the product of x or h₀² over active sites. This treats arbitrary entangled reference effects, not just separate readouts.

Use the baseline experiment with the same reference outcomes and conditional signal state D tensor power. For any Hermitian conditional difference Δ the squared L² norm of the measured density difference relative to baseline is bounded by

Σ_{i,j} 2|Δ_{ij}|²/(p_i+p_j),

where p_i are baseline eigenvalues. In finite dimension solve the Jordan equation with entries 2Δ_{ij}/(p_i+p_j) and apply Hilbert–Schmidt Cauchy–Schwarz to each effect as in [CR1338A](../phase-1338-correlated-reference/FINAL-MEMO.md). Compress to finite number projections and take the limit on each finite outcome partition by trace norm convergence, then take the supremum over partitions. Integrate over the first record. Distinct oriented band patterns have disjoint matrix support in this bound. Replacing 2/(p_i+p_j) by 1/√(p_i p_j) makes the bound multiplicative on product terms. Each active orientation then costs at most q^k V_k by MC1359A. For a single k=1 site retain the exact denominator instead: summing both orientations before the coefficient gives I=4V₁ q²/(1+q²) as an upper bound. The average squared coefficient of one orientation is at most 3x/2 by the cube bound and conjugate symmetry.

## MC1359C · PROVED · Finite risk comparison

Let H and G be half-sum and half-difference of endpoint output densities relative to the new baseline, including the first-stage record. Set b=6NxqV₁, h=6Nh₀²q²V₂ (using the upper bound for V₂), u=b+h. Terms with an odd number of k=1 sites enter G, all others H. Counting subsets and using binomial coefficients bounded by N^l/l! gives

E(H−1)² ≤ E₂ = (h + Σ_{l≥2} u^l/l!)/2,

E G² ≤ E₃ = 3NxI/2 + (bh + Σ_{l≥3} u^l/l!)/2.

The two-site odd term must contain one of each type. These sums include all orders. For the [rational certificate](checks/local.py) at u<3 bound each tail starting at j by u^j/(j!(1−u/(j+1))). Since |G|≤H, the endpoint posterior reduction E(G²/H) is at most E₃+√(E₂ E₃) by the inequality in SR1358B. Thus every reference-first strategy has worst squared risk at least a² max(0,1−E₃−√(E₂ E₃)) on any interval containing the endpoints.

Use the unchanged calibrated coherent strategy of SR1358C, including 16000 pilots, 84000 unknowns and signal excitation cutoff 220. The [output](experiments/local.txt) includes monotonicity and overflow costs. Bounds below are rounded outward.

| Interval | Coherent risk upper | Reference-first risk lower | Guaranteed relative reduction |
|---|---:|---:|---:|
| ±0.010 | 0.000096677 | 0.000097024 | >0.35% |
| ±0.014 | 0.000183713 | 0.000183851 | >0.075% |

At ±0.030 the comparator floor exceeds 0.000565, so the same lower bound applies to the full [−1,1] minimax problem. The coherent upper bounds in the table do not transfer to larger intervals. These are model calculations, not measured improvements.

## MC1359D · NO-GO · A sign test is not a global estimator

The retained bound already becomes zero at ±0.045. More fundamentally an estimator designed only to distinguish ±1 with answers in {−1,1} has risk one at zero, whereas the same input family admits strictly smaller global worst risk by the calibrated protocol of [DR1355B](../phase-1355-direct-reconstruction/FINAL-MEMO.md) with perfect alignment. Even perfect endpoint separation would not establish that protocol's minimax optimality. Conditioning on magnitude is useful for a lower bound only.

## OPEN

Seek a joint magnitude-and-sign estimator and a stronger conditional comparison without the product tail overestimate. The ideal receiver and small relative gaps do not establish a laboratory advantage. Priority and all gates remain open.
