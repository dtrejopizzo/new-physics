# Cost of an unknown local phase reference
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PM2595](../phase-2595-mismatch/LAW.md), [IPR1187B](../phase-1187-interleaved-phase-reference/FINAL-MEMO.md). Unlike the fixed allocation example in 1187, seek matching orders uniformly in contrast and reset length, including adaptive schedules.

## CP2596A · CONDITIONAL · Experiment
Use one coordinate of the continuum parity score PM2595B per six-electron shot. T=M B shots in M known blocks of B slots. Conditional on the fixed drift path and choices, fresh shots have probabilities (q±c cos(φ_i+x_i β+α_i))/2 and 1−q, with x_i=0 for a paid standard or 1 for signal. Here c=L|K|>0, q fixed, c/q≤1/2, J=c²/q. Both constants may be unknown. Drift phases lie in an arbitrary arc of width Δ<π/2 per block, fixed before private randomization, independent of input type. Arbitrary resets are allowed. Allow causal choices of type and axis using all previous scores. No extra phase record. Loss is squared chord distance. Two independent coordinates can use separate blocks or independent replicated schedules with both costs counted.

## CP2596B · PROVED · Adaptive converse
Minimax risk is at least a universal constant times

    min{1, 1/[T J min{1,(B−1)J}]}                         (1)

with reciprocal zero denominator interpreted as infinity. Give c,q to the receiver. Use independent uniform constant phases per block as a prior supported in the class. Conditional on past blocks and private coins, at slot t+1 in the block write π for the posterior of the local origin given its t scores at fixed β. Let U,V be the complete past log likelihood derivatives within this block for origin and β respectively, evaluated with choices fixed at the observed history. Each has joint second moment ≤tJ by PM2595C and orthogonal conditional scores. Parameter-independent randomization can be fixed in advance. All differentiations are finite history sums or smooth integrals with positive sign probabilities (omit impossible null events).

For h=cos(φ+xβ+α), the predictive cosine m=πh satisfies

    ∂β m = x π(∂φ h) + Covπ(h,V) = −x π(hU) + Covπ(h,V).

The second equality integrates by parts on the circle with uniform prior. Hence E|∂β m|² ≤ 2 E π(U²+V²) ≤ 4tJ by Cauchy-Schwarz. Predictive Fisher information is q c²(∂β m)²/(q²−c²m²), averaging at most 16tJ²/3. Summing gives ≤(8/3)T(B−1)J². Revealing all origins separately bounds information by TJ by conditional expectation of the full score. Both estimates hold uniformly in β and for all causal policies. For two angles distance h₀=min(1,1/√I) with I the smaller upper bound, total variation is ≤h₀√I/2 by integrating the absolute derivative of the history probabilities. Nearest-angle testing forces average chord risk at least (2 sin(h₀/2))²/16. This proves (1) including B=1.

## CP2596C · PROVED · Matching private schedule
For B≥2 choose independent fair types x and independent uniform axes α in {0,−π/2}. For observed score S put Z=2S exp(−iα), A=2xZ, D=2(1−x)Z. Their latter two means are c exp(i(φ+β)) and c exp(iφ); each second absolute moment is 8q. Per block average A_i conjugate(D_j) over ordered distinct slots. Its expectation is exp(iβ) times c² times the average pair cosine, at least c² cos Δ in modulus by reversal symmetry. Average across blocks and project to the unit circle (arbitrary at zero).

For variance, expand both variables about their means. Each of the two linear sums has second moment ≤8qc²/B by independence and coefficient magnitude ≤c/B per slot. The centered quadratic sum has second moment ≤128q²/[B(B−1)] because only equal or reversed ordered pairs survive, each bounded by 64q² by independence and Cauchy-Schwarz. The squared norm of the sum is at most three times the sum of squared norms. Block independence and projection (distance at most twice the error divided by the mean modulus) give risk at most

    min{4, [192/(TJ)+1536/(T(B−1)J²)]/cos² Δ}.

Thus (1) is the minimax order for fixed Δ. Neither the phase path nor c,q enter the estimator. When B=1 the constant risk upper bound suffices. This is a score experiment theorem, not optimality over general quantum instruments.

## CP2596D · NUMERICAL · Scale
At η=4/5, a=4/5, 2p−1=3/4 and matched packets, J=η³a⁴(2p−1)²/[16(2−η)]. The first integer B with (B−1)J≥1 is 164. This marks an order comparison, not a finite accuracy guarantee.

## CP2596E · NO-GO · Public schedule
For any fixed public type schedule and Δ>0, choose β=±Δ and φ_i=∓x_i Δ. Each block satisfies the arc condition and all conditional laws coincide, even with adaptive axes. Worst risk is at least sin²Δ by the squared half-distance. The same obstruction applies to private choices if the path can react to the current type. For Δ=0 this example gives no obstruction.

## CP2596F · NUMERICAL · Replay
[Exact control](checks/control.py) averages private types and axes at a nonconstant two-slot path using rational unit phasors, checks cancellation and the crossover. Independent priority review remains open.
