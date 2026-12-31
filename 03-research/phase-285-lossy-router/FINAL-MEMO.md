# CLOSED · Loss and imperfect return routing

## Record check

[284-1](../phase-284-three-path-router/FINAL-MEMO.md) reopens for imperfections. Use [EMR3](../phase-283-packet-emission/FINAL-MEMO.md), [PSA3](../phase-282-preparation-action/FINAL-MEMO.md) and [CRP1–2](../phase-281-contrast-robustness/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN. After exploring several losses and shrinkage factors, selected the following sufficient operating region. No optimality claim.

## LPR1 · PROVED · Matched errors enter quadratically

Keep the TPR2 grid with lossless frequency-preserving mixers before adding attenuation. In the three bands assume the actual forward column deviates in Euclidean norm by at most α=.0001 uniformly from design. After stripping the prescribed common delay the return row differs by at most β=10⁻⁸ from the adjoint of the **actual** column. Thus an exactly matched reverse permits larger errors in the forward network. Sufficient forward tolerances can be summed in operator norm across sections by telescoping unitaries. A rank-one section I+(z−1)P contributes at most twice its projection error plus 5580 times the absolute delay error in aperture units by the exponential difference inequality.

The wrong-label amplitude norm is at most 10⁻⁸+α by TPR2 and projection contraction. Hence return multiplier error is at most 2(10⁻⁸+α)²+β. This follows by summing squared amplitudes in the matched component and using Cauchy for the residual. Only the uniform in-band bound is needed. No scalar cancellation is assumed for an independent reverse error.

In EMR2 compress to the packet column. The new error ξ is at most 2(10⁻⁸+α)²+β+10⁻¹⁴ since ||E||²<4·10⁻¹⁵ and the two mixed terms together cost at most twice the in-band error times ||E||. Thus EMR3 gives trace distance ≤ε=.00000241 before attenuation, uniformly on the code with spectator.

## LPR2 · CONDITIONAL · Unknown common attenuation

Introduce independent vacuum pure loss with total probability transmission η_j∈[.85,1], common across modes and frequencies in each attempt. It may vary on a predetermined schedule independent of parameters and private settings. Uniform passive loss commutes through passive linear unitaries: the attenuated row is √η times the original plus √(1−η) times a unitarily rotated vacuum row. This permits distributed common loss with product transmission η_j. Require all other injections subject to the same attenuation or vacuum, in particular initially empty capture dots. This does not model unequal arm absorption or thermal replacement.

Measure captured total charge without resolving the code. Retain exactly one and require the separate independent receiver herald with probability m≥.51. Keep CRP1's prior and nuisance, PSA3's preparation errors and .000239 common measurement variation. Use EBR2 scores scaled by .98 averaged over all retained shots, reporting zero below 42000 successes in 100000 attempts. This assumes nondestructive total charge access, an extra operation beyond the terminal passive decoder.

For fixed phases the trace bound survives attenuation by contraction. In the ideal one-charge model the charge test succeeds with probability η_j independently of the input, with unchanged state on success. Consequently the actual total pass probability p_j lies between l_j=m(η_j−ε) and m(η_j+ε). Conditional on passing, the change of record law relative to the ideal success record is at most t=ε/(.85−ε). Indeed write the event difference after division by the actual pass probability as the unconditioned signed difference on the event minus its ideal conditional probability times the signed pass difference, all divided by the actual pass probability. The numerator is a convex combination of event and negative complementary-success differences, each bounded by ε on the charge test. This argument includes all randomized settings in the record.

The [check](checks/loss.py) repeats CRP1's vertex bound using .98 times the linear mean map and the same rounding slack. The RMS conditional mean error per successful attempt integrated over the untruncated prior is bounded by

    √(2v E) + .000024 + 3.2 τ·.049 + 9.2 t,

where E is the largest enclosed squared Frobenius deviation, τ=.000239+.56·.0003 and v=.0003. The diameter across all settings is bounded by 9.2 since the score includes the switch factor two and each vector has norm below 2.3. The integrated second moment is bounded by V=4(.98)²[2.055+5.2(τ+t)]. Denote the squared RMS bound by B.

**Selection accounting.** These integrals refer to each fixed launch index under the original prior. The success pattern can itself depend on phase. For fixed phases condition on all flags. The successful marks remain independent. With K successes the squared bias is at most the average of the individual squared biases by Jensen, and the variance is at most the sum of individual second moments divided by K².

To integrate these bounds let K₀ be the sum of independent Bernoulli flags I⁰_j with probabilities l_j. For either exponent d=1,2 the expected weight of launch j, namely its actual flag divided by K^d on sufficient success and zero otherwise, is bounded by

    [( .85+ε )/( .85−ε )] E[I⁰_j / K₀^d],

with zero weight at K₀=0. Indeed condition on success at j, drop the cutoff and couple all other indicators from below by independent uniforms. The right side is phase independent. Summing the ideal weights gives at most one for bias and E[1/K₀ on K₀>0] for variance. The latter is at most (42001/42000)/(100000·.51·(.85−ε))+exp(−30) by CRP1's binomial argument and Hoeffding below 42000. Shortage also costs ≤4v exp(−30) in target loss. In the check the variance tail uses exp(−30) without the ratio: to justify this rounding, Hoeffding actually gives exp(−36) for K₀, and the ratio is below two.

After prior truncation the [receipt](experiments/loss.txt) gives integrated upper risk .000224232 rad². For the converse take ideal matched routing, vacuum packet input environment, η=.85 and CRP2's lower corner. EMR3's adaptive comparison penalty remains below 2·10⁻⁹ by contraction. In its replacement experiment the independent extra erasure multiplies the observation information by .85, with zero phase score on failure. This gives the separable floor .000224886 rad². Thus the separation concerns the same worst-nuisance class, with a higher absolute error than in the lossless case. No extrapolation to unheralded loss.

## OPEN

Can spatially unequal losses be balanced without knowing them, and what deviations from a matched adjoint are physically attainable? The allowance for independent return mismatch is particularly tight.
