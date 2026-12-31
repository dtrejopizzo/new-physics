# CLOSED · Local phase variation and paid interleaving
## Record check
[Screen](bibliography/). DERIVED. Reopen [1562](../phase-1562-phase-pilots/FINAL-MEMO.md). Grid, allocation, moment bounds and drift location were fixed in analysis. Model unknown rail phases as diagonal rotations on the captured memories before measurement. Their combined AB phase w_i is a unit complex number. Static link phases may be absorbed here. This does not model a varying delay inside the dispersive filter. Keep B=400 and fixed residual delay ≤.000002T. For the positive result condition on any phase path independent of schedule, preparations and readout draws.

## RD1563A · PROVED · Same-slot reference
Partition 100000 slots into J equal blocks. In each randomly permute M=10000/J pilot labels and k=90000/J science labels uniformly and independently across blocks. Use 470000 nominal supplied electrons. Require |w_i−w_j|≤Δ within each block, with no condition between blocks. The two individual pair phases can change arbitrarily if their product satisfies this constraint.

In the ideal transfer comparison use [1562 B](../phase-1562-phase-pilots/FINAL-MEMO.md) pilot preparation. For each pair independently choose X or Y with equal probability, mapping signed outcome x to 2x or 2ix respectively. Their product divided by b₀², b₀=.890, has expectation βw_i with β=(b/b₀)² and second moment 16b²/b₀⁴ by independent pair survival. In block j average these products to obtain Y_j. Given the schedule its mean is β times the pilot average of w and its complex variance is ≤v=16·.891²/(M b₀⁴). Multiplication before averaging eliminates dependence on separate pair drift.

## RD1563B · PROVED · A global denominator and randomized bias
Use the ideal [1557 B](../phase-1557-fixed-charge-flag/FINAL-MEMO.md) weights p_i in {.04,1} on science slots. Retain a stable decoder with the same gain g_i for both randomized quadratures conditional on the bath and flag (the same logical flip and swap, final axis changed only). Independently draw real or imaginary measurement with equal probability, returning Z_i=4X_i/m or 4iX_i/m respectively, with X_i the signed score. Write l=.099²·.9702, h=.101² and m=(h+l)/2. Conditional on bath and flag the mean is g_i w_i z/m with l≤g_i≤h by 1554 B. The score second moment bound in 1557 applies to either axis, so E[p_i² |Z_i|²]≤16V/m² with V=.009042. Science labels carry their bath draws independently of schedule.

With W=Σp_i, W_j the block subtotal, n=90000, project onto the disk the estimate

    Σ_j conjugate(Y_j) Σ_{i in science j} p_i Z_i / W.

On the good event W≥nD, D=.58+.42·.04, one has Σ(W_j/W)²≤k/W≤1/(JD). The complementary event contributes ≤4 exp(−30)<10⁻¹² by 1557 C with n and a single denominator.

Condition on all science label bath and flag draws, schedule and pilots. Independent centered science errors contribute at most 16V(β²+v)/(n m² D²) after averaging on the good event: replace W by nD in the variance bound and drop the indicator on nonnegative terms. Given labels and schedule, centered pilot errors acting on science means contribute ≤(h/m)²v/(JD). These two errors are orthogonal by iterated conditioning.

It remains to randomize the schedule with the labels held fixed, including weights and gains. The conditional mean involves products w_i conjugate(w_p) for a science and pilot position in the same block. Each ordered distinct pair is uniform. Its expectation is real by reversal and belongs to [1−Δ²/2,1]. Put G=(.891/b₀)²h/m, so 2−G≤β g_i/m≤G. The squared bias is bounded by (G−1+GΔ²/2)². Before schedule averaging, each block differs from its value with all products replaced by one by at most GΔ W_j/W. Independence of permutations thus bounds schedule variance by G²Δ²/(JD). This is why random assignment removes a first-order systematic angular error even when the block path is not smooth.

## RD1563C · CONDITIONAL · Transfer and failure regime
Sum the four terms and shortage above. Charge the [1562 C](../phase-1562-phase-pilots/FINAL-MEMO.md) penalty P once upward and subtract it from the smaller floor .098307. The transfer comparison holds for every schedule and is contractive under post-capture phase rotations. The smaller experiment may know the trajectory, undo its rotations in the ideal comparison and receive 100000 disk copies instead of 90000 plus independent pilots. These statements keep the thermal cascade assumptions and do not price clock acquisition.

## RD1563E · NO-GO · Independent resets
Without any path restriction choose independent uniform phases on rail 1 at each slot. In the ideal comparison averaging erases the only disk coherence independently in every science slot. The joint experiment including all pilots, positions and schedule is then identical at z=±1. The equal prior gives squared risk at least one, attained by zero. In the actual model the same prior gives risk ≥1−P>.996381 by the full-channel comparison. This minimax lower bound over unrestricted paths requires neither a schedule-aware adversary nor drift inferred from the outcomes. It concerns separate pilots, not simultaneous auxiliary references in each science slot.

## RD1563D · NUMERICAL · Decision
[Exact grid](experiments/local.txt). At J=50 and Δ=.2 the resolved upper is .063465 versus lower .094688, at least 32.97 percent relative improvement. Even Δ=.4 retains over 16 percent at J=50. Each block then spans 2000 slots with 200 pilots. Grid comparisons change the variation promise when duration changes and do not optimize block length. Next test simultaneous reference modes against unrestricted phase and charge their resource cost. Timing acquisition, priority and all four gates OPEN.
