# CLOSED · Random null controls against antipodal ambiguity

## Record check

[535-1](../phase-535-contrast-free-certificate/FINAL-MEMO.md) reopens for nonidentical slots. [Search](bibliography/). Priority OPEN. Control fraction, thresholds, intervals and benchmark selected after design. Keep PCM1 timing, causal error bounds and CFC1 separate exogenous survival flags. Drop all harmonic lower bounds for safety. Slot preparations may differ arbitrarily within the MAR family and be correlated through classical nuisances, with fresh independent emissions conditional on them. The joint slot law must be fixed before the current assignment and independent of it. No choice-dependent extra delay or source shift is allowed outside the priced approximation.

## RNG1 · NO-GO · Random order alone has an exact alias

Write R(γ) for the equal-amplitude pure ladder with linear phase γ. For ideal phase operations compare world A with phase θ, both slots prepared with R(γ), and world B with θ+π, slots R(γ) and R(γ+π). In each pair independently randomize γ uniformly, hidden from the receiver. With chronological pass counts (1,2), the extra phases in B are (π,3π), both π modulo a turn. With (2,1) they are (2π,2π). Integration over γ makes the entire pair density identical conditional on either order. Even the order-tagged quantum outputs cannot distinguish the two worlds. This is an ideal-operation obstruction. Small implementation errors could break the equality. A rule safe at error 0.005 in both worlds has availability at most 0.01 there by disjointness of the two correct arcs. This explains why evenness alone in CFC1 cannot protect the antipode.

## RNG2 · PROVED · Selective reporting under unequal preparation

Use 130 pairs. Independently draw an informative pair with probability 4/5, randomizing (1,2) or (2,1) equally. Otherwise use (1,1). Add an independent 9/10 retention coin to null pairs to equalize external survival with the informative s=(16/25)²(9/10). The overall retention pattern is then independent of the assignment coins. Use only the combined external retention bit for selection. Intrinsic dumps receive a default pair angle as in CFC1. At most 390 banks and 99450 elementary phase layers are requested. No known-phase state is used.

Before rounding and finite-window or bank errors, the chronological difference of slot angles has the distribution

    (r₂−r₁)θ + W   modulo 2π.

Indeed the MAR folded law in each slot translates by its own pass count times θ, regardless of R. The law of W conditional on history is independent of the current coins. For informative pairs reverse the difference if necessary so Y=θ±W with a fair sign. Use the chronological difference Y₀=W on nulls. This is a distributional representation, not a claim of simultaneous observations. The rounding allowance is h=2π/65536, and E=0.000638 bounds additional event error by CFC1, also for nulls with fewer banks.

Let n count retained pairs, m retained informative pairs, a=7/640. Require n≥32. For a candidate y require all informative Y within one radian of y and all null Y₀ within one radian of zero. Also require at least K informative counts in **each** of

    (y−a+h,y+1),    (y−1,y+a−h),

where K is the first integer with upper binomial tail at m trials and p=0.501 at most 0.002, allowing m+1. Use open arcs and the finite endpoint scan of CFC1. Abstain if no center passes.

For truth at zero and y in [a,π−1−h], the first arc lies inside (h,π−h). Fair reversal makes the ideal probability of the corresponding open semicircle at most half. Rounding and errors give at most 0.501. The reflected range uses the second arc. Conditioning on the informative/null schedule but **not** order signs, the two fixed count tails cost at most 0.004 by the CFC1 conditional binomial comparison. Translation of coordinates works for every truth.

For the remaining false centers the informative residual must have absolute value exceeding π−2−h. Before rounding its magnitude must exceed π−2−2h. A successful null instead needs |W|<1+h. These two requirements on W are disjoint. Thus a single retained pair meets the necessary far-center test with probability at most 4/5+E<0.801, irrespective of the slot distributions. Here condition on the exogenous retention pattern only, leaving assignment random. All n must pass this fixed test, costing at most 0.801³²<0.001 by iterated conditioning. Summing the three risks proves probability ≤0.005 of an incorrect report. This guarantee is unconditional and includes abstention as neither success nor error.

## RNG3 · PROVED · Availability with unequal phases

For a power benchmark take linear-phase ladders with arbitrary common phase and slot phase difference of magnitude ≤0.0001, chosen before assignment. Allow the original clock drift and bank errors. For the corresponding matched pair, the CFC2 central bound at a−2h−0.0001 is above 0.494776. The far bound at 1−h−0.0001 uses two individual Fejér tails of radius 0.47 plus a drift allowance 0.05 and wrong routing as in CFC2. Thus each broad one-radian guard passes at the true center with probability at least 0.978, including E. The probability of passing that guard but missing either specified side is at most (1−0.494776)/2+E by evenness for the matched comparison, allowing the whole offset in the central radius. Dividing by 0.978 bounds each conditional miss probability by 0.260. An initial 0.258 allowance failed the rational check. The two miss types are disjoint on a guard pass.

For fixed retained assignment types, generate each trial from fresh uniform draws conditional on history. Couple its guard pass to contain an independent event of probability 0.978. Conditional on a pass, couple the two informative miss categories to lie in disjoint intervals of lengths 0.260 each in another independent draw. This avoids conditioning on future guard successes, which might bias earlier observations. Thus a lower bound for the true center passing given n,m is

    0.978ⁿ Σ_{i,j≤m−K} m!/(i!j!(m−i−j)!) 0.260^(i+j) 0.480^(m−i−j),

with nonnegative counts and i+j≤m. Average for n≥32 using Binomial(130,s) and m given n distributed as Binomial(n,4/5). The [exact check](checks/guard.py) and [receipt](experiments/guard.txt) give availability above 0.06589, hence correct-report probability above 0.06089. This is a lower bound, not an observed rate. It is not high availability. Completely arbitrary unequal states can still be diagonal, making the target invisible. Assignment-dependent preparation would invalidate the common W law. Next test whether a less wasteful guard can improve availability while preserving the same false-report control.
