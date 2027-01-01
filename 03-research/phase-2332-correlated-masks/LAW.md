# Which correlated false counts degrade bin estimation?
## Record check
[785](../phase-785-common-burst/FINAL-MEMO.md) used a vacant slot. [2292](../phase-2292-private-port-routing/LAW.md) routed against vacuum. Searches across context and research for shared and correlated false counts found these precursors. Here both slots can have genuine clicks, one from a matched thermal blank. [2331](../phase-2331-noise-frontier/LAW.md) used independent readouts. [Screen](bibliography/). The split event is selected by the difference statistic.

## CM2332A · CONDITIONAL · Four-slot experiment
Keep the source, unknown detector profiles, temperature range, ideal capture, exact success flag Y and private budgets of 2331A. Replace its binary corruption by a four-bit mask D with two slots per rail. Conditional on the past and predictable nuisances the mask law is fixed before private queries and independent of the current physical outcomes, settings and routing coins. Allow arbitrary correlations between mask bits and arbitrary predictable drift. Independently on each rail privately swap the signal and matched thermal blank with probability one half before the mask acts by bitwise OR. Undo the swap on recorded bits. The assignments must leave the ideal physical law unchanged. This requires pre-readout routing or equivalent exchangeability of the mask within each rail. Relabeling data after corruption cannot impose that assumption.

Put c_j=1−(D_j0+D_j1)/2, S_j=1 when exactly one of the two slots on rail j is filled by the mask, zero otherwise. At every prefix require E[c₁c₂]≥κ for fixed 0<κ<1. For known 0≤v≤1 assume

    Pr(S_j=1) ≤ √v,      Pr(S₁=S₂=1) ≤ v.

These are ceilings defining a class, not a formula for each individual mask law. The one-attempt and paired-blank accounting is unchanged. Switching cost and hardware realization are not modeled.

## CM2332B · PROVED · Matched score and calibration
For ideal bits x_j,w_j and decoded bits X_j,W_j let Δ_j=X_j−W_j. Conditional on the mask and ideal bits, routing gives

    E Δ_j=c_j(x_j−w_j),    E W_j=1−c_j+c_j w_j,
    E Δ₁Δ₂=c₁c₂(x₁−w₁)(x₂−w₂).

Each slot receives each role equally and the swaps are independent given D. The flag-weighted expectation therefore acquires the factor E[c₁c₂]. For blank calibration, conditioned on D the decoded blank means are affine and products across rails factor after routing and averaging the independent blanks. The private phase weights of [2330 C](../phase-2330-noisy-bin/LAW.md) cancel each offset before averaging D. Thus paired monitor and profile scores carry the same factor E[c₁c₂], single-rail thermometer scores E[c_j]. Their bounded-bit range and variance estimates persist. Effective paired gain has at least κ times the original aggregate floor. In the thermometer stop of 2322C use this smaller floor since E[c₁c₂]≤E[c₁] and the second physical gain has its original ceiling. No factorization of the effective paired gain into the two single means is needed. Subsequent profile calibration uses the paired anchor product of 2314B. Conditional arguments apply separately at each prefix.

## CM2332C · PROVED · Upper frontier
If the mask fills both slots of a rail, Δ_j=0 exactly. If it fills neither, the ideal difference survives. Thus pointwise

    Δ_j² ≤ x_j+w_j+S_j.

Multiply on the two rails, keep Y, then average using A. The clean term is bounded by the original ideal product of sums, the two single sums have coefficients at most √v and the constant term at most v. This is the precise second-moment comparison of [2331 E–F](../phase-2331-noise-frontier/LAW.md) with p=√v. The algebra of the cutoff bounds uses only p≤1 and the monitor floor, now supplied by B. Consequently with α=arctan(θ)/π the worst expected absolute error of the bare late-bin probability is at most, up to logs,

    max(n^(−2α/5), (v/n)^(1/8)).

This upper bound includes v=0 even for frequent all-slot fills provided the gain floor holds.

## CM2332D · PROVED · Adaptive lower frontier
The clean submodel gives 2326D. For the noise term choose a fixed mask law: with probability r=(1−κ)v use a uniform string of four fair bits, otherwise use the zero mask. It is invariant under the swaps. The split probabilities are r/2 and r/4 for a single and joint split respectively; E[c₁c₂]=1−3r/4≥κ. Even disclosure of the law does not disclose the realized branch.

Use the product-mixture family of [2328 B–C](../phase-2328-coincidence-floor/LAW.md). In every successful four-bit cell the clean probability is affine in the continuous correlation parameter z and the absolute derivative is O(K^−8) because the independent blank distribution is z-independent. This persists through any fixed mask channel by summation over the sixteen input cells. Each cell probability dominates half its absolute derivative by positivity of the same affine mixture on the enlarged parameter interval [−1,1], evaluated at |z|≤1/2. Failure records are z-independent. Conditional on success the ideal all-zero probability is at least 1/4: signal no-click pair probability is at least 1/2 by the action cap, and the same bound holds independently for the blanks. Because success has probability at least 1/16, the uniform branch alone gives every joint success cell mass at least r/1024, also conditional on disclosed swaps. It is important to bound the complete cells since the blanks could otherwise reveal the burst.

As in 2328C the one-block relative entropy between parameters at distance d is at most C d² K^−16/(K^−8+r), using the two lower bounds on cell mass, omitting common zeros. The chain rule holds with arbitrary adaptive controls, including observation of all past blanks and assignment coins. Choose K comparable to (n/r)^(1/16) for r>0. The n-block divergence is then bounded by C d², so a small fixed d makes testing error bounded below. The bin derivative of order K^−2 in 2328B gives a lower bound c(r/n)^(1/8). Since κ is fixed, C is sharp up to log factors uniformly in v. This is a minimax statement over the specified mask class.

## CM2332E · PROVED · Same false rate, different costs
For clarity let r>0 be small and compare three disclosed stationary channels with the same false-fill probability r/2 per slot.

1. Fill all slots together with probability r/2. There are no splits. C with v=0 and the clean lower bound by online simulation give the ideal power.
2. Fill each slot independently with probability r/2. The rate is max(n^(−2α/5), r^(1/4)n^(−1/8)) by 2331. Swapping gives no extra information since the mask law is invariant and routing coins can be simulated independently.
3. Use D's uniform-string burst with probability r. The upper bound with v=r and the lower argument of D (take burst probability r directly) give max(n^(−2α/5), r^(1/8)n^(−1/8)).

All three claims suppress log factors. Their thermal lower bounds follow by simulating these known channels. For r decreasing as n^(−s) up to fixed positive factors, the burst model needs s≥max(0,16α/5−1) to retain the clean exponent. This is twice the independent decay threshold when positive. The distinction concerns an unflagged burst, not a universal law of correlated detector noise.

## CM2332F · NO-GO · A missing routing step
With fixed assignments and a mask always filling just the signal slot on both rails, ideal zero inputs give product difference one instead of zero. An arbitrarily small positive mixture with the zero mask already biases this statistic under the corresponding positive ceilings. Post-processing that merely renames corrupted bits cannot prove B. This counterexample concerns the score, not all conceivable inference protocols.

## CM2332G · NUMERICAL · Controls
[Exact control](checks/control.py) enumerates all masks, latent words and swaps, and computes the minimum uniform-branch cell weight from the zero input. These checks do not certify a physical router or independent priority.
