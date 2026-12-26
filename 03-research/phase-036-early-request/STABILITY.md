# A change of coordinates and a finite test of the separation

## Record check

13 December 2026. This is the [post-inspection control](DESIGN.md). Searched [context](../../01-context/), the [record through 035-35](../../05-meta-and-planning/ROUTES-INDEX.md) and the project for finite partitions, coarse graining, deficiency, approximate sampling and total variation. Reviewed [ROA3](../phase-034-full-record/ORDER.md), [the earlier simulation comparison](../phase-012-joint-register/bibliography/SIMULATION-REVIEW.md), [QM1–2](../phase-032-three-packets/MARGINALS.md), [the source comparison](bibliography/PRIORITY.md), [ER1–4](ET.md) and [EX1–4](PX.md). Further web queries concerned Le Cam deficiency, randomization of measurements and joint measurability of binned POVMs. The earlier lifting argument uses an informative inverse and changes visibility. Here we hold visibility fixed, vary the encoder, and bound absolute errors even for singular groupings.

**CITED EY0 · KNOWN.** See [Mariucci, 1605.03301v1](../../00-references/joint-simulation/1605.03301v1.pdf), pp. 3–4, Definitions 2.1–2.6 for statistical comparison by kernels and total variation, and [Jenčová, 2002.04240v2](../../00-references/joint-simulation/2002.04240v2.pdf), p. 8 Example 6 and p. 19 for a channel comparison with a different norm. This task concerns the supremum over ordinary input states without a retained quantum system. No priority claim for deficiency, compactness or partition approximation is made.

## EY1 · PROVED · Which equivalences would preserve the count?

Fix one request q. For an alphabet of size K including rejection, define
$$
 d_K(q,\lambda)=\inf_S\sup_{M'}\inf_{D}\max_{a\in q}\sup_\rho
 \mathrm{TV}\left(D_a S M'(\rho),\
 (1-\lambda)\mu_a+\lambda A_a(\rho)\right).
$$
Composition is in the order raw measurement, classical encoder, marginal decoder. $\mu_a=A_a(I/3)$, and $\mathrm{TV}$ is half the variation norm of the signed difference. Use the entire [design](DESIGN.md) including the effective calibration class. For each requested pair the two normalized marginal samplers can always be coupled by a conditional product.

An invertible relabeling of outcomes by a measurable bijection with measurable inverse preserves d and exact feasibility by transporting the kernels in both directions. A common unitary conjugation of all inputs, the entire calibrated apparatus family and targets also preserves both by a bijection of state tests. Raw and message permutations must respect the dedicated rejection. The same proof applies to a pair of inverse cost-preserving statistical simulations, by composition and TV contraction.

On this positive band, $p=\hbar\sqrt u/\ell_0$ is exactly such a relabeling of energy. Yet [ER4](ET.md) and [EX2](PX.md) give different minima for the **pairs**. Thus there is no equivalence of the two entire experiments by the stated transformations. The spectral law, the state dimension, the fact that either pair determines the state, and the nominal raw record together are insufficient to predict the required count without specifying the conjugate request. The Fourier phase in u for time differs from the phase in $\sqrt u$ for position, with its own unitary change of amplitude. The comparison does not isolate a unique cause among all features of the conjugate effects and the detector.

## EY2 · PROVED · A strict margin for nine ET reports

At positive visibility and nine reports, $d_9=0$ implies exact sampling in this task. To see it, take a sequence of fixed encoders with worst calibrated errors tending to zero. A subsequence converges in the finite product of stochastic simplices to S. Fix any one allowed calibration. The decoders at that calibration can be chosen to approach zero error along this subsequence. Replacing the encoders by S changes the laws uniformly by at most the maximum row TV difference, including for these changing decoders.

If the grouped measurement at S lacks full rank, a nonzero Hermitian kernel element has trace zero. Perturbing the maximally mixed state along it gives two states with identical reports but distinct noisy targets by QM2. This contradicts arbitrarily small error. Hence the measurement is invertible. Take nine independent input densities spanning the Hermitian space. The nine output laws of an approximate sampler on those states converge in TV. Multiplying by the fixed inverse probability matrix yields convergence in variation norm of every conditional law to a probability law, since positivity and normalization are closed. This gives an exact decoder on all inputs by linearity. The calibration was arbitrary. Only the decoder depends on it. No compactness of all continuous kernels is assumed.

Consequently under the hypotheses of ER4 and EX2,
$$
 d_9(\mathrm{ET},.08)>0,\qquad d_9(\mathrm{PX},.08)=0 .
$$
The lower sign also excludes a sequence of feasible ET visibilities tending to .08 from below, since the resulting marginal error at .08 would tend to zero. The numerical trace gap in ER4 has different units and cannot be substituted for the size of this margin.

## EY3 · PROVED · Finite partitions with a uniform error budget

Bin the spectral axis in u with interval bins of maximum length h. In the conjugate dimensionless variable s use interval bins of length at most b on $[-R,R]$, plus the two tails. Write $d_K^{\rm bin}$ for the same optimized error on these finite labels, leaving the raw interface unchanged. On the fixed QM1 cosine family,
$$
 0\le d_K-d_K^{\rm bin}
 \le \lambda\max\{150 h,\ 2 H b+ L^2/R^2\},
 \qquad
 (H,L)=
 \begin{cases}
 (1,75)&\text{ET},\\
 (.61,218)&\text{PX}.
 \end{cases} \tag{1}
$$

**Proof.** Binning contracts variation. To lift each reported bin, sample the mixed-state distribution conditioned on it, choosing any fixed supported law in a null cell. This stochastic map does not increase the discrepancy between the actual and desired bin probabilities. For the desired law its mixed component is reproduced exactly. If v is a pure or mixed input density on the scalar axis and m the mixed-state density, then $v\le3m$. Within a bounded cell B of length a, write bars for Lebesgue means. With $r=v(B)/m(B)$, the lift error before weighting is bounded by
$$
 \int_B|v-rm|\le\int_B|v-\bar v|+3\int_B|m-\bar m|
 \le (a/2)\int_B(|v'|+3|m'|).
$$
For the last step, average the absolute difference at two points and integrate the derivative between them. At an interior coordinate x the multiplier is $2(x-\inf B)(\sup B-x)/a\le a/2$. A null cell contributes zero to this lift error. For either tail, the two compared measures have the same mass there. Their total TV contribution is at most the ideal tail probability times $\lambda$.

For a normalized wave function with weak derivative norm at most J, the density derivative has one-norm at most $2J$ by Cauchy–Schwarz. The mixed bound follows by convexity. The packet coefficients have Euclidean norm at most $1/\sqrt{.995}$ by the Gram bound. In u, the three individual amplitude derivative norms are at most $\pi/2$, $\pi/2+2\pi$ and $\pi/2+16/\sqrt{.05}$ respectively. Their Euclidean combination divided by $\sqrt{.995}$ is less than 75. In $\kappa=\sqrt u$, differentiating $\sqrt{2\kappa}f_{\rm in}(\kappa^2)$ bounds the derivative norm by $1/(2\sqrt{.05})+2\sqrt{2.05}\cdot75<218$. The amplitudes vanish at the band edges and the zero extensions have these weak derivatives on the line. Plancherel therefore bounds the second s moment by $L^2$. Center the native spectral interval by removing a linear phase in the Fourier output, which preserves its density. The Fourier amplitude derivative norm is then bounded by half the native width, at most H. Summing the preceding cell bounds, dividing by two for TV, and applying the second-moment tail bound proves (1) uniformly for all choices of encoding, calibration and decoder.

**Consequence.** Some finite partition preserves the strict ET obstruction at .08. Otherwise take $h,b\to0$, $R\to\infty$ in (1) and contradict EY2. Finite PX samples still exist by binning EX2. This proves persistence at some finite resolution without presenting an experimentally adequate grid. The outstanding task is a useful quantitative margin and an explicit set of events.
