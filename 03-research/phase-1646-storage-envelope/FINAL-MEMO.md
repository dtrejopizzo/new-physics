# CLOSED · Absolute recovery versus relative separation
## Record check
[Screen](bibliography/). Reopen [1645](../phase-1645-open-loop/FINAL-MEMO.md) under matched storage. Perfect passive control retained. The denominator refinement and sweep were chosen during bounding. Priority OPEN.

## SE1646A · PROVED · Storage channel
Use the [1643 A](../phase-1643-blind-drift/FINAL-MEMO.md) experiment with exogenous powers [.80,.95], the continuous prior at c=.16 and n=25000 trains. Require no intervention or side record until each fourth capture completes. The known lifetime is R=T₂/T. Apply the 1645 independent phase damping from each capture completion. On the global vacuum noise component, the full survival state has fixed diagonal entries and each informative entry connects complementary words on all eight pairs. A lost electron destroys these coherences because its environment word distinguishes the alternatives. Idle damping thus multiplies precisely the parameter-dependent part by
    η=exp(−48/R),   z=η²,
from two pairs at each of waits 12,8,4,0. This is exact for the affine-averaged trains. The parameter-free sectors may be flagged. The raw bath remainder has probability at most ε as in 1643. This argument does not apply to interventions during loading.

## SE1646B · PROVED · Collective recovery ceiling
Let V=E||M−cI||², v≤V≤V₀ as in 1642. Let Q=n(.95)⁸. For any measurement of the available registers after storage, even collective across trains with known loss path, the fraction of prior squared risk removed satisfies
    1−risk/V ≤ ε + s⁴·27 Q z / (128(1−α)v),    α=c+7s.
Indeed first condition on vacuum. Arbitrary weaker powers follow by extra vacuum thinning from the all-high state. On the code this commutes with idle damping: diagonal occupations thin classically and complementary entries retain only their no-loss factor. Take the all-high survival flags as side information. Their law is independent of M. On each surviving train the state relative to tracial input is bounded below by 1−α and the normalized squared derivative trace in each unit Frobenius direction is z/128 by [1637 B](../phase-1637-local-minimax/FINAL-MEMO.md). Its inverse-state derivative bound is therefore z/(128(1−α)). Product derivative cross terms vanish by the zero trace of each derivative, and effect Cauchy bounds any collective classical score by this product bound. Parameter-independent failure sectors add nothing. Averaging over flags and weighting by tr W²=27 gives the claimed score factor. Apply the weighted prior identity of [1642 B](../phase-1642-matched-risk/FINAL-MEMO.md) with its kernel at most one. The vacuum risk is at least V²/(V+cost), cost=s⁴·27 Q z/(128(1−α)). Discard the remaining block by nonnegativity. This proves the bound, including the perfect-memory limit. It concerns relative improvement over the prior center in this particular ensemble, not a universal information ceiling or a Fisher ratio.

## SE1646C · PROVED · Finite pulse comparison
Retain the six layers of 1645, each of duration T/m with m≥4. This requires rates and slew scaling as m and m² respectively. Only processing jumps remain to be charged: j=24/(mR). Keep the .005 radian star tolerance, independent twirl and additional error allowance of 1645. Use its response deviation b=2.415(j+63(.005)²/16+8·10⁻⁵). Idle damping multiplies the report mean by η, leaving the second moment argument unchanged. Let D=cI and use H for the survival indicator. With z in a certified interval [z₋,z₊] choose
    w=V₀/(1920+z₊ P V₀),    estimate = D + ηw Σ(report−ηHD),
where P=n(.80)⁸. This assumes known damping and uses the analytic η, not a fitted power. Project as before. Use S,F,A,B from 1643 B. The survival correction to the averaged second moment remains nonpositive since B+2b≤1. The vacuum upper becomes
    V(1−zw(1−b)S)² + 3c² z² w²(F+bS)²
      + zw²[1920 S+1920(A+j(.95/.80)⁴)(S−P)].
The linear norm bound uses zwS≤1. By the slope argument of 1644 C this is at most its low corner if
    2(1−b)/w ≥ z₊[V₀(1−b)²(P+Q)+3c²Q(AB+2Ab+2b²)] + 1920(1+A+j(.95/.80)⁴).
Consequently joint risk is at most V−G+64ε with
    G=z₋ P {2w(1−b)v−w²[1920+z₊P(V₀(1−b)²+3c²b²)]}.
The braces are positive on the grid. Importantly the leading V is the same on both sides.

For passive fixed networks with history across trains, apply 1641 B at ηM on the all-low path and differentiate with respect to M. The integrated cap C of 1642 remains valid because radii decrease and f increases. The derivative factor gives cost zD₀ with D₀=s⁴PC/128. Thus passive worst-path risk is at least V−z₊D₀/(1+z₊D₀/V₀)−ε by the same prior identity and V≤V₀<1. For a perfect passive memory use one instead of z₊ here only. These comparisons retain ideal charge flags and the prior and fault restrictions of 1645.

## SE1646D · NUMERICAL · Verdict
[Exact output](experiments/local.txt). Reciprocal Taylor bounds on exp(96/R) use degree 80 with a geometric tail starting at degree 81. At m=4 and R=50000 the gap against perfect passive storage is at least 709313 times 10⁻¹⁵. At R=20000 matched storage still separates. Hence 200000 was not necessary even at the previous pulse speed. At R=10 and m=10000 the matched gap remains positive but the maximum removable fraction is at most .000001290, and the pulse rate requirement is 2500 times higher than at m=4. No hardware feasibility follows.

Even at infinite lifetime the certified removable fraction is at most .019039570. Thus large relative reduction of prior squared error is excluded here even with ideal collective detection. The original macroscopic gate remains open for other ensembles, metrics and architectures. Next change the information available per train by testing a source with persistent rather than independently redrawn latent amplitudes, checking identifiability and the matched passive baseline before optimizing hardware. Do not extrapolate the present prior bound to that experiment.
