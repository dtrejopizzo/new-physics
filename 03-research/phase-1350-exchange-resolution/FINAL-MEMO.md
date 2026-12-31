# CLOSED · A confidence obstruction and a lossy product-control design

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Keep [EA1349](../phase-1349-exchange-audit/FINAL-MEMO.md) and its unknown x between x₀=1/256 and x₁=9/1024. Purity is a known affine function of x, so relative squared-risk comparisons are unchanged. The first test concerns independent secret diagonal twirls with discarded seeds. The second replaces the hidden eigenstate audit by a trusted phase and loss model. Constants and allocation were chosen after deriving the inequalities.

## ER1350A · PROVED · The best ideal endpoint experiment

At either endpoint choose equal squared gap-two coherences x/2. These are physical by CG1345B. After the common diagonal twirl on each pair, the two possible density matrices are diagonal in the very same nine-vector basis of EA1349A. Any joint POVM on 100000 such pairs is a classical randomization of the full basis string by its diagonal entries. Parameter-independent checks cannot improve on replacing them with additional data, since they may be simulated. This comparison excludes untwirled access, retained twirl keys and extra unknown-state resources.

An informative outcome is one of the four gap-two vectors. Its probability is 4/9 at either endpoint. Conditional on it, the sign is positive with probability p(x)=1/2+9x/4 and the choice between the two level pairs is uniform independent of sign. All other outcomes have parameter-independent probabilities. Thus K, the informative count, is binomial with 100000 trials and parameter 4/9. Given K, the number positive is binomial with K trials and parameter p(x). The likelihood ratio depends only on these counts.

## ER1350B · PROVED · A strict 99 percent obstruction

For fixed K the optimal equal-prior testing error is half the sum of pointwise minima of the two conditional binomial masses, by choosing the larger probability at each count. It is nonincreasing in K because one can discard observations. The [standard-library certificate](checks/local.py) gives an unconditional error of at least 10240 parts per million, strictly above 1 percent.

Certificate details: for each binomial distribution set mass at the mode floor((n+1)p) to one before normalization. Step to adjacent masses by the exact binomial ratios. At common scale 10³⁰ round the lower numerator down and the upper numerator up at each step. The ratios away from the mode are at most one, checked at each step and decreasing by the explicit formulas. Thus when stopping early, n times the current upper mass bounds all remaining mass in that direction. Divide each lower mass by the upper total with downward rounding. Omitted terms contribute zero to the lower bound. Group K into blocks of 25 ending at 43700,43725,…,45200. Multiply the lower mass of each block by the overlap lower bound at its largest K. Discard all other K. The final comparison to 1/100 is an integer inequality with the prior factor included.

A uniformly valid absolute error radius strictly below (x₁−x₀)/2 with 99 percent coverage would decide the endpoints by nearest value with at most 1 percent average error, a contradiction. This also applies when abstention counts as failure. A bound only on acceptance jointly with error is different. The result is specific to the stated twirl, not an impossibility for all purity measurements.

## ER1350C · PROVED · Product controls with nonzero erasure and sign error

Use N=70000 launched pairs. On each launch independently choose a check with p=1/10 and data otherwise. Data use the common twirl above. Checks are two independent copies of (|0⟩+|2⟩)/√2 in separate rails, requiring trusted local preparation and alignment, without a nondestructive occupancy herald. A common random diagonal phase can be applied to both check copies too. Use the [level-resolved splitter](../phase-1346-exchange-budget/FINAL-MEMO.md). Let S be the signed gap-two score, zero also on flagged loss. No event is discarded.

Condition on an exogenous trajectory independent of branch choices. At slot i assume state-independent pair survival η=4/5, relative phase δ_i, and a symmetric sign reversal with probability f_i on nonzero reports. Require independent readout randomness and preparations conditional on the trajectory. Level-gap classification is trusted. Put v_i=(1−2f_i)cos(2δ_i). By the splitter identity the data mean is 2ηx v_i and the check mean is η v_i/2. The respective second moments are 4η/9 and η/2 by the known level populations. The target for monitoring is the average v of the v_i, not their individual microscopic origins.

On each launch define U_i=S/(2η(1−p)) on data and zero otherwise, V_i=2S/(ηp) on checks and zero otherwise. Use sample means U,V. Then E V=v and each U_i−xV_i has zero mean and variance at most

D=1/(9η(1−p))+2x₁²/(ηp),

since the terms have disjoint support. If V≥0.85 report U/V clipped to the promised interval. Otherwise return the midpoint. The ratio branch contributes at most D/(N·0.85²) to unconditional squared risk even though the denominator is random.

The centered check variable has absolute bound 26 and variance ≤2/(pη)=25. The same exponential-series argument as EA1349B gives either one-sided tail at distance t at most exp(−Nt²/(2(25+26t/3))). Thus when v≥0.90 the fallback probability is below 1/20. When v≤0.775 the probability of passing is below exp(−7). For instance a constant 2 percent symmetric sign reversal and cos(2δ_i)≥15/16 meet the good-path requirement. These are design assumptions, not measurements.

Writing M=((x₁−x₀)/2)² for the worst midpoint loss, the [exact calculation](experiments/local.txt) bounds the worst unconditional risk on good paths by D/(N·0.85²)+M/20 < 0.569 M. The ratio itself cancels a common normalization, but changing the actual loss requires rechecking the pass and variance bounds. This consumes 140000 launched electrons in 70000 pairs, including an expected 7000 checks. It leaves 30000 pair slots under a 100000-launch cap without proving a full signal protocol in the remainder.

## ER1350D · NO-GO · Untrusted response

The check and data have different known gap populations. If the sign response is untrusted, a channel that reports +1 on gap-two sectors and zero on others passes the visibility test in expectation (E V=1) while erasing the exchange sign. Worse, the entire output law is then independent of x. Thus the product-control risk guarantee does not extend to arbitrary reporting. The confidence obstruction and this counterexample address different failure mechanisms.

## OPEN

Seek a change of measurement that avoids the independent diagonal twirl information loss while allowing trusted controls to be weakened. No hardware validation, independent priority audit or grand gate closure follows.
