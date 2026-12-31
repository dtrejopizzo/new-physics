# CLOSED · Randomize the detector and the quadrature together

## Record check

[597-1](../phase-597-lossy-rank-audit/FINAL-MEMO.md) reopens with fresh routing. [432](../phase-432-private-routing/FINAL-MEMO.md) and [487](../phase-487-permuted-drives/FINAL-MEMO.md) already exploit private assignments. [Search limits](bibliography/README.md). The first range-only rank shortage estimate gave a combined 5828 ppm miss bound. Using the conditional variance tightens it. Constants chosen before observations. No priority inference.

## BPT1 · PROVED · Exact effective measurement with memory

Use all D=18 outgoing rails, including idle ports. On every launch, after choosing the analyzer, apply independent fair diagonal signs followed by a uniform permutation π. Decode physical click j as π⁻¹(j). Require that conditional on the past, the physical detector acts by an arbitrary POVM E_j on rails alone, tensored with identity on other modes, plus an invalid outcome. It can change with past settings, outcomes and internal memory. The current routing and current random quadrature must not affect this POVM. This is a conditional channel assumption, including absence of extra side channels from the current preparation. Current routing is independent of the input. Assume exact switching and classical decoding.

Signs kill off-diagonal matrix elements on averaging. Given logical input rail i, the probability of its correct decoded click is A=Σ_j (E_j)_{jj}/D. Every other decoded rail has probability B=Σ_{j≠k}(E_j)_{kk}/[D(D−1)]. This follows by uniformity on ordered distinct pairs. For arbitrary rail populations p the validity probability is v=A+(D−1)B, independent of p. For v>0 the conditional distribution is

    λ p + (1−λ) uniform,     λ=(A−B)/v in [−1/17,1].

Thus even coherent crosstalk is covered. For a diagonal erasure-only detector with arbitrary rail efficiencies, λ=1 whenever v>0. No per-rail floor is needed.

## BPT2 · PROVED · Acceptance without an efficiency premise

Use the single random triangle of CRT3 and exact ideal fringe settings. Use 44200 rank launches and 18600 per pair. Require 35000 valid rank events and 14400 valid events per pair. Declare nothing on shortage. Retain the first required valid events of each batch. Before each pair launch choose real or imaginary quadrature with a fresh fair bit, independent of the tap and past. For each sector and quadrature score twice its signed port outcome when selected and zero otherwise, including zero on idle rails. Use the sector correction s on real scores. The 18-entry score sums to zero for each setting.

Conditional on the past and validity, quadrature is still fair. Hence the mean score vector on a pair is its ideal vector times a single λ. Each component has second moment at most 2, as does any signed sum of the two imaginary coordinates on one pair, since only one fires. Conditional mean magnitudes are ≤1, so centered increments have magnitude ≤3. The following bounds use only these conditional statements. To formalize stopping, reveal validity first and sample the decoded outcome jointly with the setting conditional on validity. Include skipped histories in the filtration. On shortage append dummy valid draws from the ideal law to reach the fixed analysis length, without allowing declaration. Thus no conditioning on future completion enters the tail estimates. The CRT3 exponential series argument applied conditionally gives a one-sided bound exp(−n t²/[2(V+t)]) for deviations t of an average with conditional variance bound V. For sums across three batches normalized by n use the sum of their variance bounds in place of V.

Require all six mean real scores ≥0.210 and sum of absolute mean imaginary scores ≤0.105. Except with probability at most

    6 exp(−n·0.050²/[2(2+0.050)]) + exp(−n·0.077²/[2(6+0.077)]),

where n=14400, passage implies the following for the predictable average attenuations λ_e of each pair. All λ_e Re(s c_e^s)≥0.160. Hence each λ_e is positive, because the most negative allowed coefficient has magnitude 1/17. Taking the fixed signs of the true imaginary scores for the lower deviation gives Σ λ_e |Im c_e^s|≤0.182. These implications are joint even though the predictable averages may depend on history. The same factor for both quadratures is essential. Thus each modulus exceeds or equals 0.160 and the sum of absolute phase deviations from the desired signed axes is at most 0.182/0.160, by cancelling λ_e in each tangent. The loop angle exceeds two.

For the rank sample keep at most one failure-port click. Given actual failure probability q' before routing, the valid failure probability is λ q'+(1−λ)16/18. Its minimum over the allowed λ is at least min(q',15/17) by evaluating both endpoints and q'≤1. Thus if ideal q>0.00028 and the LRA2 amplitude deviation is ≤0.0008, failure probability exceeds 0.00025 on every valid launch. This bound also holds for the dummy law in that case. By coupling conditional draws to independent uniforms the probability of at most one failure is bounded by exp(−mp)(1+mp/(1−p)) with m=35000 and p=0.00025.

Apply LRA1 and CRT2 with r=0.160 and H≤0.00084. The [exact check](checks/twirl.py) verifies triangle loss >0.002 when the angle and rank conditions hold. If at least a fraction 0.002 of triangles satisfy these conditions the population J exceeds 0.0000005 by the cross-group weight 1/8. Otherwise take 0.002 plus the larger of the two conditional error bounds above (split first on true q). False declaration probability is below 0.003812. No efficiency floor or crosstalk calibration enters this soundness statement. The input and analyzer assumptions remain necessary.

## BPT3 · CONDITIONAL · Power and cost

Require conditional validity ≥0.80 on all launches for power. The conditional Bernoulli variance is then ≤0.16. Shortages cost at most three times exp(−2·480²/18600) plus the BPT2 variance bound with length 44200, t=360/44200 and V=0.16. The first term follows by conditional Hoeffding or coupling to independent Bernoulli draws. On the CFN2 benchmark assume fringe λ≥0.997 and valid rank failure probability ≤10⁻⁶. The latter follows, for example, with no crosstalk on rank trials and ideal q=0 at the allowed dispersion. It is a separate requirement from the fringe attenuation. A signed real mean is then at least 0.244 and second moment ≤1.02 because sector probability ≤0.51 and uniform routing puts at most half the mass in each sector. Imaginary means vanish.

Union over six real deviations 0.034 with V=1.02 and 64 imaginary signed deviations 0.105 with V=6. Rank failure costs at most (35000·10⁻⁶)²/2 by a pair union bound. Including shortages the [receipt](experiments/twirl.txt) gives miss probability below 0.003152. The budget is exactly 100000 launches with 100000 private permutations, 1800000 sign bits and 55800 quadrature bits. No switching speed, randomness generation, dark-count characterization or detector reset is inferred from this count.

## BPT4 · NO-GO · The boundary of the averaging argument

If physical effects are chosen after learning π, conjugate any logical diagonal efficiency pattern by π. Decoding restores the original selective pattern on every launch, including the LRA4 counterexample. Even with perfectly hidden routing, append two orthogonal time modes and correlate them with the ideal corrected positive and negative fringe ports. A detector identical on all rails with efficiencies 1 and 1/5 on the respective time modes retains the LRA4 bias at 80 percent efficiency. Such states can be formed by a port-dependent delay after analysis with orthogonal temporal modes (a flat spectral probability on a positive band of angular width W gives orthogonality at delay 2π/W by direct integration). The logical populations do not change. This violates the rail-only POVM condition. Randomizing only the visible ports does not close hidden-mode selection.

## OPEN

Replace the rail-only premise with a quantitative bound on mode-dependent response, or jointly randomize physically accessible temporal modes. Keep the energy cost and disturbance of switching on a filled sea explicit.
