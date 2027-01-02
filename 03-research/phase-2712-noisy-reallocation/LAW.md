# Noisy improvement and its simultaneous obstruction
## Record check
[Sources](bibliography/), [CA2711](../phase-2711-crossed-allocation/LAW.md), [HC2703](../phase-2703-hidden-calibration/LAW.md), [FE2709](../phase-2709-feedback-envelope/LAW.md). Reopen CA2711F with actual nonidentical trials. Guard and shuffle are changes to acquisition.

## NR2712A · CONDITIONAL · Chronological contract
Use HC2703 noise, radius .1 pilots and targets, N=100000, independent private settings and signs, fixed exogenous paths and nominal phase plus bounded drift. At every physical slot both possible inputs have their prescribed response, independent of the chosen allocation and past outcomes. Do not permit schedule-dependent switching transients. Use the two stored quadratures of HC2703, without requiring additional continuous origin rotations. Ignore the joint mask tag for the constructive rule. Put n=25000, q=.912²·.012, μ=nq, b=.1, z=μ(.4b)². In each slot Y is the signed difference of recorded bits including the independent fair input sign. First take n pilot and n target first-axis samples in fixed blocks. Write S,T for the corresponding sums divided by √μ.

If S²≥4 and T²≤1 set h=1, if reversed set h=−1, otherwise h=0. With a=.05 put l=1−ah, m=1+ah. In the remaining 2n slots choose a uniform subset of ln for pilots, the rest targets. All measure the perpendicular component. Normalize the respective sums U,V by l√μ,m√μ. Compare to the same shuffle with h always zero. Use the same unprojected estimate k b conj(S+iU)(T+iV)/z in both arms for any fixed real k≠0, for example CA2711B's shrinkage.

## NR2712B · PROVED · Bounds per slot
Write M=.00044, p=.0094, P=.0114. For either component |E Y|≤q(.04+.0032)<M by HC2703B (the two coordinates there are conditional signed means divided by q). Also p≤E Y²≤P. For the upper bound use HC2703C's port sum before thinning, giving η(t²+.08+.0011)+.0002, with t=.912 and η=.012. For the lower bound the ideal two-survivor image has exactly one port occupied. The .2 operator error puts at most .04 probability outside this subspace. Storage error costs at most .0011 in probability. The single-port word remains a signed click when retained and neither false click occurs, giving at least η(.96t²−.0011)(1−.0002). All bounds average private randomness at a fixed physical slot.

## NR2712C · PROVED · Shuffle identity
Condition on the first blocks. A uniform partition makes each second-stage mean independent of the chosen sizes in expectation. The cross moment E UV also does not change: each ordered distinct pair of physical slots has the same inclusion weight after normalization. Thus the conditional expected estimate is unchanged, even under drift. Only its second moment affects the risk difference.

Write A_ij for the average product over ordered distinct second-stage slots, with i pilot indices and j target indices. For each group use one second moment if its index count is one, or two separate means if two. Independence across distinct slots suffices. Expanding the squared sums gives
E U²V²=(n/q)²[A₂₂+(A₁₂−A₂₂)/(ln)+(A₂₁−A₂₂)/(mn)+(A₁₁−A₁₂−A₂₁+A₂₂)/(lm n²)].
Indeed repeated indices within a group have weight reciprocal to its size and across groups cannot coincide. Consequently the absolute change from balance on a trigger is bounded by
[2an(PM²+M⁴)+a²(P+M²)²]/[(1−a²)q²]<.059.
Here |A₁₂| and |A₂₁| are at most PM² and |A₂₂|≤M⁴.

## NR2712D · PROVED · Conditional gain
The same expansion for E U² alone gives change (1/l−1) times a coefficient between (p−M²)/q and (P+M²)/q, using the difference of the mean single-slot second moment and the distinct-pair mean product. Likewise for V. On either trigger the reduction of S² E V²+T² E U² is therefore at least
4a(p−M²)/[(1+a)q]−a(P+M²)/[(1−a)q]>.119.
Combining C and D lowers the conditional squared risk by more than .060(kb/z)² on every trigger. On all other histories the risks agree. This comparison requires neither an unbiased receiver nor identical slot means. Projection is excluded.

## NR2712E · PROVED · Uniform activation
Compare the first 2n slots to independent ternary variables with the same nonzero probabilities p_i but fair signs. Under this auxiliary law each block count has mean between 235 and 285 and variance ≤285, so it lies in [180,340] with probability ≥.9 by Chebyshev. Conditional on such a count the fair signed sum has absolute value ≥32 with probability ≥.017 and ≤15 with probability ≥.58 by the exact binomial sums in G. These thresholds imply the squared-sum conditions. The two trigger events are disjoint and the blocks independent, so auxiliary trigger probability is at least 2(.9)²(.017)(.58).

At actual mean d_i the second moment under the actual law of the auxiliary-to-actual likelihood ratio is 1+p_i d_i²/(p_i²−d_i²)≤1+M²/(p−M). Multiplying over the slots gives at most exp(2nM²/(p−M))<4 (exponent below 1.1 and exp(.11)≤1/.89). Cauchy–Schwarz gives actual trigger probability above .00006. Hence the worst squared risk drops by at least .0000036(kb/z)². This deliberately conservative floor is not an observed typical gain.

## NR2712F · NO-GO · Why the oracle still wins
Both this policy and CA2711's unguarded split use between 48750 and 51250 pilots. Under TR2708's hard prior the order of second-stage physical slots does not affect their laws. Private seeds may be indexed by list position since they are fresh and the axes iid isotropic. A shuffle can therefore be simulated by drawing ordinary prefixes and assigning them to the requested times. The two lists each have 25000 first-axis slots followed by at most 26250 perpendicular slots. FE2709B applies with width 2500, including the full tagged record and arbitrary classical estimators. Worst risk exceeds .009716 against an explicit free-orientation Q rule below .009716. The constructive improvement is real but cannot close this comparison. Larger reallocations and adaptive axis choice are not excluded.

## NR2712G · NUMERICAL · Controls
[Arithmetic](checks/control.py), [output](experiments/control.txt). Rational constants and exhaustive fair-count bounds. No sampling.
