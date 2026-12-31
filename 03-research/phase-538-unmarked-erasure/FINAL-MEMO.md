# CLOSED · One missing symbol suffices under exogenous external losses

## Record check

[537-1](../phase-537-weighted-null-evidence/FINAL-MEMO.md) reopens for a detector with no separate survival flags. [Search limits](bibliography/). Priority OPEN. Keep the two-side test, product, seed, assignment and error budgets of WNE1. The two-world test below was chosen after design. The statistical assumptions on losses matter even when the receiver never reads a flag.

## UME1 · PROVED · A pointwise comparison of three records

Keep the WNE1 physical experiment and its independent null thinning. For each attempted pair use a complete angular difference when available and a single missing symbol otherwise. Treat any dump, incomplete observation or timeout as missing. Discard missing pairs from **both** the threshold count and product. The thinning coin can be drawn on every null pair before inspecting any output. No output labeling the loss mechanism is required.

For analysis alone fix the latent external retention schedule, including thinning. At each externally retained but internally missing pair, compare three contributions at a fixed candidate:

* Lower comparison records a broad failure and zero side counts, including the trial in its type count.
* Actual rule omits the trial and multiplies by one.
* Upper comparison records a broad success and both side successes on informative trials, including the trial in its type count.

For nulls there are no side counts. The comparisons need not correspond to actual angles. The product factors bracket one since λ/G<1<(λ+(1−λ)/q)/G for q in {7/8,1/8}, λ=1/32, G=1.0013.

For the sides, couple all counts using the same fresh 16-bit threshold seed. Write K_m for the randomized threshold at informative count m. The [check](checks/erasure.py) proves 0≤K_{m+1}−K_m≤1 for every m=0,...,129 and every seed. It forms exact integer binomial masses and checks the endpoints and both jump positions of the two step functions in the seed. Their values are constant between jumps. Thus adding a failed observation can only make passing harder, and adding a successful one can only make it easier. Iterating this comparison gives nested passing sets lower ⊆ actual ⊆ upper. This argument concerns existence of passing centers. A selected representative need not coincide across records.

## UME2 · PROVED · Safety and availability with the same budget

In an externally retained pair the ideal experiment gives complete outcomes. On the actual pair consider a fixed angular test. Counting every internal miss as failure gives the probability of a matched success. Counting every miss as success gives one minus the probability of a matched failure. Each matched probability differs from its ideal counterpart by at most the PCM2 allowance E=0.000638, after enlargement for rounding in the upper direction or shrinking in the lower. In detail, the ideal outside-window cost is at most twice the single-slot tail. On the matched part compare the quadratic forms for a bounded event using the tensor-product amplitude error at most three times 25·10⁻⁶. This adds at most six times 25·10⁻⁶ and does not require a fair distribution of internal misses. One must compare the complement for the upper bound, not condition on seeing a click.

For an incorrect center, the upper comparison satisfies WNE1's same fixed necessary side tests, with every internal miss counted as a success in the appropriate fixed test. Their probabilities remain at most 0.501. For the opposite region count such misses as successes in the fixed far test as well. The sum across types is at most 1+2E by the disjoint ideal events. WNE1 applies to the upper comparison using latent external retention and type counts for the side bounds, conditioning only on latent retention for the far product. Neither argument conditions on the observed complete count. The actual probability of any passing false center is therefore at most 0.005.

At truth on the RNG3 benchmark the lower comparison has broad, intersection and marginal probabilities at least 0.978, 0.492 and 0.735 respectively by the matched-event lower bounds. It inherits the four-outcome domination and [exact schedule calculation](../phase-537-weighted-null-evidence/checks/weighted.py) of WNE2. Consequently actual availability is above 0.29228 and correct reporting above 0.28728. Retain 260 attempted shots and at most 99450 elementary layers. These are unconditional results. They do not imply high conditional accuracy for every preparation. Independent external survival and the known null-thinning ratio remain model assumptions, not conclusions drawn from click rates.

## UME3 · NO-GO · Equal detection rates do not ensure safe selection

Compare the following independent-pair worlds when **external** loss may select on hidden preparation and assignment. There is one missing symbol per pair, no partial slot records. In A take the RNG3 linear-phase family with a fresh uniform common origin γ and target θ, with the usual independent external retention. In B choose the target θ+π, first-slot origin γ and second-slot origin γ+πB, with a fresh hidden fair bit B independent of the assignment. Before thinning, externally retain only if B=1 on informative pairs or B=0 on nulls, then with probability twice the ordinary external pair survival for that type. These probabilities are feasible since both ordinary rates (16/25)² and (16/25)²(9/10) are below one half. The randomized schedule and external rates even conditional on assignment are unchanged. The bit is never supplied to the estimator.

On retained informative pairs RNG1 gives the same ideal output density in A and B conditional on either order. On retained nulls both extra phases are π, absorbed by the uniform origin. Thus the ideal records agree including every missing symbol. For finite CPB banks compare each world to its own ideal bank with the **same** window and rounding. For any event including a missing symbol compare the opposite complete event if necessary. The matched quadratic-form bound costs at most 6e per externally retained pair in each world, e=25·10⁻⁶. Product telescoping after null thinning bounds total variation by 130s·12e=0.01437696, s=(16/25)²(9/10). This is approximate indistinguishability, not equality of the actual complete-click rates for imperfect banks.

If a rule is safe at 0.005 in both worlds, its probability of reporting correctly in A is at most 0.005 plus that variation since those reports are wrong in B. Adding wrong reports in A gives availability at most 0.02437696 there, incompatible with the WNE2 benchmark guarantee. The [receipt](experiments/erasure.txt) verifies the constants. This obstruction requires assignment-dependent selection. It does not contradict UME2.

## OPEN · Next dependency

One symbol is enough for readout under the model. An independent way to limit external selection is still needed. Test delayed randomization after an upstream herald, pricing herald efficiency and residual downstream losses without assuming the desired absence of selection.
