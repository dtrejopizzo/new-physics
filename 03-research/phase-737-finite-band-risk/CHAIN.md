# Common input law with frequency-dependent pairings

## Record check

[737-13 and 737-14](CHORD.md) challenge candidate laws to hide multiple directions. [737-9](EDGES.md) uses different support. Here the same four boxes admit different pairings depending on the selected band. [Search limits](bibliography/README.md), [certificate](checks/chain.py), [receipt](experiments/chain.txt). Band endpoints, decimal candidates and allocations were selected after exploration. Exploratory floating point sampling reported matrix warnings, so the independent certificate takes only explicit candidate constants and uses no fitted scores, random draws or external packages. Priority OPEN.

## FBR19 · PROVED · The prior must be common, its decomposition need not be

Keep FBR4's disk, four pulse shapes, unknown stationary calibration, known transfer and fresh rested trials. Write a law μ as a mixture of binary experiments with conditional weights α and 1−α, allowing singletons. For each pair let ρ be a lower bound on single-step affinity for every allowed action. Conditional iteration gives transcript affinity at least ρ^N. Revealing the mixture component can only decrease risk. For targets z,u and transcript densities P,Q, conditional Bayes risk is

    α(1−α)||z−u||² ∫ PQ / (αP+(1−α)Q).

Cauchy bounds the integral below by squared affinity. Average this lower bound over the decomposition. If the receiver first chooses a band independently of the input, condition on that seed. Each band may use its own decomposition of the same μ. Thus the infimum over bands of the supremum over valid decompositions is a lower bound. No selection of μ after observing the seed is allowed. Only finite band choices and explicitly measurable rules are used below.

Use affine coordinates (d,η,ηz₁,ηz₂). Take probabilities (.2,.3,.3,.2) on centers

| i | d | η | ηz₁ | ηz₂ |
|---|---:|---:|---:|---:|
|0|.000537582|.90001|.8419015|−.3168186|
|1|.0005948376|.99899|.6165155|−.2572408|
|2|.0009738817|.90001|.8959494|−.0802969|
|3|.0009947609|.99899|.6703982|−.0249721|

Add independent uniform translation on a centered box of radii (.000003,.000003,.00010,.00010). Feasibility holds at vertices and hence throughout. This gives a density on four small boxes. Translation is revealed only in the lower bound. Each target moves by at most τ=(√2·.00010+.000003)/.9 < .000161 by the difference identity in FBR16.

Define B_ij as squared half target distance times squared guaranteed record affinity, minimized conservatively over the translation. For [1,2] pair 1 with 2 and leave 0,3 single. This yields .6 B₁₂. For [9,10] pair 0 with 1 and 2 with 3. Each pair has mass .5 and conditional probabilities .4,.6 in either order, giving .48(B₀₁+B₂₃).

Use the [FBR5](FOUR.md) endpoint test on 100 cells per band with the [FBR7](MIXTURE.md) 24000-cell accuracy. For nominal row r and allowance E=ε+length²/32, lower the central click mean by 3E plus the translation allowance |r|·width+E sum(width[1:]). The common translation cancels from the difference. Enlarge the half shift by E times half the non-intercept absolute difference sum. Subtract τ from each central half target distance. For a fixed frequency, minimize the combined certificate over cells. For feedback inside a chosen band minimize each pair certificate separately before summing, so the same single-step affinity works at every history. No conditioning on an adaptive final frequency occurs.

| Rival with all 100000 trials | Risk lower | Lost slots per mixed change | Mixed counts | Risk upper |
|---|---:|---:|---|---:|
| Any initial lottery on [1,2] ∪ [9,10], frequency then fixed | .01728 | 450 | 28242,33571,28984,7853 | .01727 |
| Any initial lottery on the two bands, adaptive within the chosen band | .01718 | 250 | 28414,33775,29160,7901 | .01716 |

Both allow adaptive pulse choices. The lower bounds are strict for this Bayes law and therefore for worst risk. Upper bounds hold on the full disk by the FBR8 count ratio from .017022. Each mixed schedule pays for three changes in 100000 slots. This assumes full restoration of the transfer after each change. The certificate does not price residual drift.

## FBR20 · NO-GO · Precommitting the allocation changes the attainable certificate

For the same law, take any frequency-independent allocation of positive matrix losses to pairs as in FBR11, allowing arbitrary endpoints in the boxes. Evaluate its squared minimum-affinity certificate at 2 and 10 with weights .39 and .61. The worst guaranteed certificate cannot exceed this average. For continuous allocations interpret endpoint budgets as matrix measures dominated by μ times the identity. Integrating the FBR11 half-split inequality gives the same trace bound as for a finite graph, by taking matrix densities relative to the total trace measure.

For each box pair use the nearest Bernoulli probabilities allowed by the row error and translations, minimizing over the four rows, to upper-bound each affinity. Let C_ij be the resulting weighted mean of the two affinity powers 200000 times (central half distance + τ)². Non-neighbors, including same-box pairs, have C_ij < .00011. For neighbors let f be the unit central difference direction. The actual weighted edge outer product is dominated by C_ij ffᵀ + .00011 I. Indeed the half difference changes by at most τ and its central norm is below .21, so the outer product perturbation is at most .42τ+τ² < .00011. This also works when endpoints have different translations.

At an end vertex take the single neighboring rank-one matrix. At an interior vertex with neighboring matrices A=a ffᵀ, B=b ggᵀ take (A+B+|A−B|)/2, dominating both. Its trace is

    (a+b+√((a+b)²−4ab(f·g)²))/2

by the two eigenvalues of A−B. Add .00011 I at every vertex. The prior-weighted trace is below .01583. Thus even matrix budgets chosen once for both frequencies cannot reach the .01728 certificate above. The strict comparison concerns proof methods. It does not bound true Bayes risk from above.

## FBR21 · NO-GO · A physical fixed row pair defeats this support outside the two bands

At detuning −5.5 use pulses 2 and 3 for 38808 and 61192 shots respectively. Multiply their click fractions by the columns of

    [−30.96260   26.28242]
    [ −4.31418  159.80853]

and add (3.58360637,−1.06370672), then project onto the disk. For each center the check enlarges each nominal mean p by an error e=3ε+|r|·width. Bound bias norm by the central residual plus || |W|e ||₂+τ. Bound variance trace by summing column squared norms times (p+e)(1−p−e) divided by counts. Monotonicity applies below half. All four upper risks are below .01496. Thus no prior on this entire union of boxes, even with different weights, can establish a full-band floor above .017022.

All checks use 48 decimal digits. The error estimates of FBR5 and FBR11 apply with the same lower probability guards. In the trace evaluation all neighboring target half distances exceed .1 and the square-root arguments are nonnegative. Even a 10⁻²⁴ absolute perturbation inside a square root contributes at most 10⁻¹². Numerical conclusions above retain more than 10⁻⁷ slack from receipt values.

## FBR6 · OPEN

A full-band common law must also withstand fixed-frequency estimators using several pulses. Screen those first. The allocation obstruction indicates why optimizing one fixed pairing across all frequencies can discard relevant information.
