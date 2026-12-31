# CLOSED · History-dependent vetoes in coherent tomography

## Record check

[440-1](../phase-440-local-train-risk/FINAL-MEMO.md) reopens for detector memory. [Search](bibliography/). Priority OPEN. Quotas, numerical memory parameters and grid are post-design choices. This is an additional classical reporting layer after the stationary quantum network.

## PDM1 · PROVED · Predictable selection

Keep the raw [LTR](../phase-440-local-train-risk/FINAL-MEMO.md) experiment, including fixed blocks, fresh independent protected commands and stable local kernels. A controller chooses to pass or veto a whole gate before access to its raw record or private command. A veto gives a blank. In every state and public setting the pass probability is at least q. Fresh controller randomness is independent of source and raw measurements. State updates may depend on the raw record and command after the decision, even across block boundaries. No optical feedback. Assume a finite classical state summarizing all history used, with arbitrary initialization independent of the train.

First use the isolated comparison. Generate each block with two independent infinite stacks of iid joint command and raw record pairs, one stack for live slots and one for vetoes. Pop from the selected stack only after deciding. This realizes the original isolated joint law by conditioning on the past. The live prefix length need not be independent of its contents. Instead compare to the estimator using the first n₁ and n₃ marks of the corresponding distances in each infinite live stack. These ideal marks are independent across lists conditional on the infinite class sequences and have exactly the isolated conditional laws. All lists fill almost surely by positive class probabilities. Thus the successful estimator coincides pathwise with this comparison, without conditioning its risk on success.

Within a block each registered distance k has conditional probability at least q z_k given the past, with z_k from [PCT4](../phase-437-pure-contrasts/FINAL-MEMO.md) using NYX2. The sum dominates a binomial with this parameter by successive uniform threshold coupling for that class alone. For mean lower bound μ and quota n<μ the lower tail is ≤exp(−(μ−n)²/(2μ)) by the exponential Markov bound with exponent (μ−n)/μ and exp(−t)≤1−t+t²/2 for t≥0. With q=.85 and quotas 460,660 the exponents exceed 12. Use LTR2 zero padding on shortage. Adding twice the probability of any shortage to the unconditional infinite-stack risk bounds the isolated risk by .119613. The 49995 pairs include all vetoes.

## PDM2 · PROVED · Memory propagation

Condition on commands as in LTR1 only for the train comparison. Apply its argument to the expected final loss as a function of the entire raw string, averaging controller randomness. Suppose two distinct states facing the same fixed input admit a joint coupling of pass and transition with pass disagreement ≤1−q and next-state disagreement ≤λ<1. Identical states use identical draws. The two bounds must hold under the same coupling.

For one raw edit, synchronize until the edit. Its report can differ at most once there. At lag h≥1 the states differ with probability ≤λ^(h−1), hence the reports differ with probability ≤(1−q)λ^(h−1). By telescoping the deterministic LTR2 loss bound over all changed reports, each raw oscillation is at most

    4(x/n₁+y/n₃) [1+(1−q)/(1−λ)].

For instance take a binary fatigue bit. Pass always when fresh and with probability q when fatigued. With probability .1 overwrite the bit by the current raw click indicator, otherwise retain it. Shared uniforms for these two decisions give λ=.9. This controller remembers earlier clicks for an unbounded random duration. The simultaneous coupling is a model assumption, not an inference from the mean live fraction.

With λ=.9 and period 495T, LTR1 gives total risk ≤.123948. Even without contraction, applying the same randomized processing to both entire records contracts [ETR2](../phase-439-exchange-train/FINAL-MEMO.md) TV, so at 1080T the risk is ≤.124876 given just the predictable floor and other base assumptions. The [check](checks/) prints isolated variance, bias and risk after R, then period, local surcharge, local risk and whole-record risk in millionths in the [receipt](experiments/memory.txt). These are sufficient periods only.

## PDM3 · NO-GO · A high pass fraction alone

Allow access to the current ideal full-line port pair and private command before veto. Compare I/3 with I/3+diag(.01,−.01,0). For every reference and ordered output the two probabilities p₀,p₁ from FER1 have ratio p₁/p₀ within .015 of one, since the denominator after cancelling the uniform factor is at least 2/3. Pass under the first hypothesis with probability .92 and under the second with probability .92 p₀/p₁. Both rules lie in [.85,1]. Each private command now gives identical retained subprobabilities and identical blank probabilities. Further common processing preserves equality. This refutes uniform identification for unrestricted current-event veto nuisance even with no memory. It does not refute predictable selection or a known detector law.

## OPEN

A hard refractory interval can have zero conditional readiness. Can a physically timed reset rule preserve the guarantee without a per-history floor? False clicks and quantum detector back-action remain outside this analysis.
