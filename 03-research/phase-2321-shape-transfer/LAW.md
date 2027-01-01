# Directional transfer into the bare pair
## Record check
[2320](../phase-2320-drift-calibration/LAW.md) gives a pilot but no directional guarantee. [2314 G](../phase-2314-detail-sketch/LAW.md) prices rough corrections. Local record and context search for directional dark references found no equivalent transfer. [Screen](bibliography/). The mixture allocation and local anchor chain are proof choices.

## ST2321A · CONDITIONAL · Scope
Use [2312 A](../phase-2312-weak-calibration/LAW.md) including both aggregate floors, private settings, known fixed positive θ and the [2311 A](../phase-2311-thermal-power/LAW.md) target and preparation restrictions. Each rail independently has a known amplitude-only or phase-only class from 2320A. Include nominal hardware. Write α=arctan(θ)/π. All order bounds below permit fixed log powers. Take dyadic K comparable to n^(1/4). Scores use the normalized G and monitor d of 2320A.

## ST2321B · PROVED · Claim and pilot
The minimax expected half trace loss for the normalized bare gated pair has power

    min(1/10, α/2)

up to logarithms. The lower bound follows from 2311F and 2310F on nominal hardware. Here is the upper bound. Reserve a final monitor stage per rail in 2320D by increasing the stage count by one. Use 2320E at resolution K divided by a sufficiently large log power and with failure probability O(n^−6) by increasing repeats. This yields admissible P with e=conj(G/P)−1 of L² norm O(1/K), bounded Lipschitz norm and sup norm O(K^−2/3). Conditional on this pilot history we will estimate e by Z with the following properties on an event of failure probability O(n^−4) or less (global monitor failure included):

    ||Z||₂ = O(1/K),   ||Z||∞ + ||Z'||∞ = O(1),
    E[1_good ||∫ f(Z−e)||] ≤ C K^−2 ||f||_{H¹}   up to logs.

The last bound is for a fixed Hilbert-valued H¹₀ test after the pilot, uniformly in valid starting histories, counting only completed good estimates. It is not an expected supremum.

## ST2321C · PROVED · Patches and low coefficients
Use 2319C dyadic windows down to h comparable to K^−4/5 with length ℓ=2h. Enlarge the plateau of u slightly beyond the middle half by choosing the initial plateau of half-width 11/32 before the box convolutions. Use a smooth partition on the covered interval subordinate to the open plateaus, with slopes O(1/ℓ), constant weight one for the last patch near each outer cut. Such weights follow by smooth transitions of width h/32 across each cell junction. Local coordinates and Fourier coefficients use dx=dy/ℓ. Set J_ℓ=ceil(Kℓ). Estimate u²e through J_ℓ. Frequencies |j|≤2s, s as in 2320C, use the following local replacement for the distant anchor.

For unit-mass smooth real anchors of width comparable to ℓ and normalized tests supported within distance O(ℓ), of height O(1/ℓ) and slope O(1/ℓ²), the rank-one product of their G moments can be measured times d_i with per-trial second moment O(ℓ^−3) and absolute bound O(ℓ^−3). Indeed in the sinh cancellation of 2312D expand sinh of the difference about the patch center into two terms, each containing a sinh factor of size O(ℓ). Divide that factor by ℓ before querying and restore ℓ outside. Multiply each test by a small ℓ² (and inverse log factors as needed) to fit the caps. Click probability is O(ℓ³) by exclusion. After interpolation and polarization the net scaling is O(ℓ^−3). This applies to u² times the low exponentials divided by conj(P) with local normalization, allowing logs.

Choose nonnegative anchors on the chain of adjacent patches from the fixed central anchor a to each end. Shrink their relative width by a fixed factor to ensure all G averages have modulus bounded below uniformly, by the modulus floor and Lipschitz bound. Estimate adjacent products and anchor squares. Starting with ∫aG=1, multiply successive ratios (adjacent product divided by preceding square), then recover the desired moment using its local anchor. Subtract the known bump moment. True partial products and their inverses are bounded. Uniform moment errors O(K^−2 ℓ^−3/2) therefore give the same order up to logs for every recovered low coefficient by expanding the product of relative errors (the final test need not be nonzero). This follows with failure O(n^−6) from the stopped bounds in E below. Use bounded fallback for small denominators.

## ST2321D · PROVED · High-frequency mixture
For j>2s use the uncompensated query of 2320C to measure the negative coefficient, allocating within a patch probabilities proportional to

    1/J_ℓ + 1/j².

The sum is bounded above and below for large K. Use fixed fractions for the monitor and query groups, and at worst logarithmic overhead for patches, anchors and low indices. Before this index randomization the high score has second moment O(ℓ^−3) by 2320C and absolute bound O(K/ℓ²) by the cross prefactor in 2319D. Fill the opposite half by signed conjugation as in 2320C. Before sampling noise the error per high coefficient relative to u²e is O(K^−2/ℓ) by Cauchy–Schwarz on the quadratic term with C contractive, and on |e|² for phase, plus negligible tails. This includes the windowed constant in 2320C by its derivative estimate. Thus its summed sup error is O(1/K) and derivative error O(1). Against a patch test f times the partition weight, the sum of absolute local Fourier coefficients is O(√ℓ ||f||_{H¹}) by the periodic H¹ bound, since f vanishes at the nearest aperture endpoint and the patch lies within O(ℓ) of it. This gives directional error O(K^−2) after multiplying by ℓ. Low coefficient errors in C give the same directional bound and have derivative O(K^−2 ℓ^−5/2)=O(1).

## ST2321E · PROVED · Stopped estimates
All estimates divide by the same realized monitor sum on that rail. For concentration subtract the exact target times the monitor score, as in 2320D. Conditional biases are negligible by interpolation. For bounded centered real increments of size B and summed conditional variance ≤V the upper tail at x is bounded by exp(−x²/(2(V+Bx))) by expanding the exponential for parameter t<1/B, bounding its conditional expectation by exp(t² variance/(2(1−tB))), iterating and taking t=x/(V+Bx). Stop increments at completion. Apply also to negatives and imaginary parts. The monitor threshold is n up to logs. This proves C since ℓ^−3/n is small.

At a fixed local point the high synthesis has per-step variance O(J_ℓ² ℓ^−3) and range O(K J_ℓ/ℓ²) by the uniform component of the mixture, since only one index is queried. The common monitor subtraction costs at most the same orders by bounded coefficient means. Hence the normalized noise is uniformly O(1/(K√ℓ)) up to logs (the range term is O(1/(K²ℓ))). Take a union bound on a polynomial grid and extend by the trigonometric polynomial derivative bound O(J_ℓ) in local coordinates times sup norm, obtained by shifting to an ordinary polynomial and applying the circle argument of 2317A. This alone would cost ℓ^−1/2 in slope. More precisely the variance formula is J_ℓ² ℓ^−3/n=1/(K²ℓ). We therefore use the shorter-window adjustment in F.

For directional tests the inverse-square component instead bounds the variance of the physical integral per step by

    C ℓ² ℓ^−3 Σ_j (1+j²)||f_j||² ≤ C ||f||_{H¹}²

up to logs by the patch estimate in D, with f_j the local weighted coefficients. The monitor term is bounded by the same estimate. Orthogonality of stopped increments and the threshold give the asserted expected directional order, also for Hilbert-valued tests.

## ST2321F · PROVED · Corrected cutoff and endpoint control
The uniform physical cutoff proposed in C fails the slope estimate in E. In the actual protocol replace J_ℓ throughout C–E by

    J_ℓ = ceil(K ℓ^(5/4) log^5 K).

This dominates 2s even on the last patch and is ≤Kℓ up to logs. The same variance and range computations now give sup noise O(J_ℓ/(K²ℓ^1.5) + J_ℓ/(K³ℓ²)) = O(K^−1 ℓ^−1/4) and physical derivative O(1) by multiplication by J_ℓ/ℓ. The low error K^−2 ℓ^−1.5 obeys this same sup bound. The directional argument does not depend on the upper cutoff.

For the deterministic truncation split e into its value at the patch center and the difference. The constant times u² has negligible tail even in first derivative by the J=ceil(log K) derivative bound of 2320C and summation of |j|^(1−J) past the cutoff. The remaining windowed difference has local H¹ norm O(ℓ) and local Lipschitz constant O(ℓ). Pairing its omitted coefficients with the weighted test costs at most

    C ℓ · ℓ · √ℓ / J_ℓ² ≤ C/K².

Its physical L² tail is O(ℓ^1.5/J_ℓ) and full retained physical slope is logarithmically bounded, since the Fourier partial sum commutes with differentiation and the Dirichlet kernel has L¹ norm O(log J_ℓ) by integrating min(2J_ℓ+1,1/|sin πx|). On the plateau the sup truncation error is O(ℓ) up to logs by the same kernel estimate. Thus patch blending has bounded slope up to logs by cancellation of the common e in derivatives of the weights. The low, high and tail L² errors sum to O(1/K). Extend by the last estimated value on each endpoint strip. There the pointwise error is O(h_min) up to logs by the last-patch sup estimates and Lipschitz continuity. This costs O(h_min^1.5) in L² and O(h_min^2.5)=O(K^−2) directionally. This proves B's estimates. Clip by returning a fixed density if observable slope or norm caps with the indicated log allowances fail.

## ST2321G · PROVED · Signal propagation
On each analysis leg multiply the intended probe by (1−Z)/conj(P), conjugating on adjoint legs. The effective factor after removing the common anchor is 1+e−Z−eZ. The last product has L¹ norm O(K^−2) by B and therefore the same directional order by one-dimensional Sobolev embedding. The residual has L² norm O(1/K). For one residual use B with the fixed probe times the filtered pure amplitude, allowing the other variable as spectator, just as in [2313 G](../phase-2313-replica-calibration/LAW.md). Its H¹₀ norm costs O(M) times the incident H¹ norm for M=max(i,j) in [2311 E](../phase-2311-thermal-power/LAW.md). For two residuals on one side their tensor product has L² norm O(K^−2) by separate variables, so Cauchy–Schwarz against the amplitude suffices. For errors on opposite sides each side costs O(1/K) by the same L² argument. All probes have bounded height up to logs. Average by the ensemble energy bound. Thus the expected entry bias is O(M K^−2) before thermal amplification.

The command slopes cost O(M) up to logs by F and the pilot floor. [2312 C,F,G](../phase-2312-weak-calibration/LAW.md) therefore give stochastic trace cost exp((1−α)b) P₀⁴/√n and calibration cost exp((1−α)b) P₀²/√n, with P₀=ij. Keep P₀⁵ exp b≤√n. Both costs and the omitted tail obey B by 2311E. Normalize away the bounded common scalar and use bounded loss on failed events. This proves the claim.

## ST2321H · NUMERICAL · Boundary
[Checks](checks/control.py) verify scale identities only. The result does not cover unrestricted complex profiles (2315), unknown temperature or hardware synthesis. Independent proof and priority review remain open.
