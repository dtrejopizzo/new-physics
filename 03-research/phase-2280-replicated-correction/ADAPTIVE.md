# Predictive mixtures against adaptive masks

## Record check
[Follow-up design](DESIGN.md), [screen](bibliography/), [full-grid obstruction](ENDPOINT.md) and [MD2279G](../phase-2279-multiscale-damping/LAW.md). The change from the earlier converse is to charge the information needed to predict unresolved texture. No particular reconstruction statistic or block design is imposed.

## RC2280K · PROVED · A continuous prior with local independence
Under RC2280A let 1/3≤t≤1/2 be the common damping exponent. Partition the square into J² cells of width h=1/J. In each cell let a be γ=1/256 times distance to its boundary. Independent fair bits select
    zero: x=a, w=1, d=1/2
    one:  x=2a, w=1/2, d=1/2+a Z(u,v).
Take η=1. In each one cell draw independent fair signs at vertices of an n by n subdivision (n intervals per axis), n=ceil(h^(1−1/t)), with mesh 1/K=h/n. For fractional coordinates y,z inside a small square take Z to be the dot product of its four signs with
    (cos(πy/2), sin(πy/2)) tensor (cos(πz/2), sin(πz/2)).
Weights agree on shared edges. At each point Z is symmetric with variance one and |Z|≤2. Along either axis increments are bounded by min(4,πK times the increment), using the Euclidean norm of the derivative of the weights and the sign vector norm. Thus |ΔZ|≤4K^t(|Δu|^t+|Δv|^t). As hK^t≤2, the product aZ has the required seminorm by the product difference inequality and a≤γh/2. Across cells use vanishing tents and the segment argument of MD2279G. All realizations are admissible. The prior selects a fixed field for the entire experiment.

Fix other bits and their realized fields. For one target cell compare its zero law P to its one law Q averaged over signs W there. For any fixed query (length, mask, recorded sign), let f_W(u) be the click subdensity, f₀ its zero-world counterpart and f̄ the prior mean. With z=la the mean signed factor in world one is
    exp(−l/2) sin z cos z E exp(−zZ).
The last expectation is 1+z²/2+O(z⁴) uniformly by symmetry and boundedness. Thus the signed contrast difference is O(h⁵). Integration over width h gives |f̄−f₀|≤C h⁶ on the target u interval and zero elsewhere. In particular its squared integral is O(h¹³). All conditional densities and miss probabilities are ≥1/4. A miss difference is minus the integral of the density difference, so its square is bounded by that squared integral norm.

## RC2280L · PROVED · How much texture can be predicted?
At fixed u inside one fine row, Y=f_W(u)−f̄(u) depends only on two neighboring vertex rows. A single sign flip affects v width at most 2/K, changes d by O(h) and multiplies a sine of order h, hence changes Y by at most C h²/K, uniformly for |b|≤1. There are 2(n+1) signs. Consequently under the prior
    log E exp(λY) ≤ λ² V/2,    V=C h⁵/K.
Indeed reveal signs successively. Each increment of conditional expectation has conditional range bounded by the corresponding flip cost. For a centered variable of range length c the log moment generating function is ≤λ²c²/8 by integrating the tilted variance bound c²/4 twice. Iteration and n=hK give the result.

For a fixed history under Q let H be posterior KL to the original sign prior, in natural units, and H_j the same for the marginal on the two vertex rows used by fine row j. Then sum_j H_j≤2H. In each parity class of j the pairs are disjoint and the prior factors. Relative entropy to a product equals the sum of marginal divergences plus nonnegative divergence to the product of posterior marginals, with unused rows included. Apply twice.
For any posterior marginal of divergence H_j, Jensen applied to the likelihood ratio gives E_post g ≤ H_j+log E_prior exp g. Taking g=±λY and optimizing yields |E_post Y|²≤2VH_j. Also E_post Y²≤C V(1+H_j): the preceding exponential bound implies prior tail ≤2 exp(−s²/(2V)) for |Y|>s by Markov, hence E_prior exp(Y²/(4V))≤3 by tail integration. The bounds hold separately at every history even if the mask was chosen from that history, because the prior estimates are uniform for each fixed query. Integrating over rows of width 1/K gives
    ∫ |E_post Y|² ≤ C h⁵ H/K²,
    ∫ E_post Y² ≤ C (h⁶/K + h⁵ H/K²).
The first estimate has no unconditional variance term. This distinction is essential.

## RC2280M · PROVED · Adaptive information recursion
Include all private random seeds in the history, independent of W. Write I_i for expected posterior divergence H under Q after i observations. Given a history, the increase in expected divergence is the posterior average KL of the next observation at fixed W to its posterior predictive distribution. This follows by Bayes' rule and cancellation of the previous log likelihood ratio. Replacing the predictive distribution in that average by the prior-mean observation law at the chosen query adds a nonnegative KL. Since KL is bounded by chi-square by log y≤y−1, the denominator floor, miss bound and second estimate in L give
    I_(i+1) ≤ (1+C h⁵/K²) I_i + C h⁶/K,    I_0=0.
Thus I_i≤C' i h⁶/K when N h⁵/K²≤1 by geometric summation. For KL(Q || P) the chain rule instead compares posterior predictive and zero laws along Q histories. The first estimate in L and the mean discrepancy in K now give
    KL(Q || P) ≤ C'' (N h¹³ + N² h¹¹/K³).
All constants are uniform in the other fixed cells and policies. No sign field in the target cell is revealed to the policy. The argument includes randomized projections, repeated queries and adaptive lengths throughout [0,2].

## RC2280N · PROVED · Narrower threshold interval
Take J the ceiling of a sufficiently large constant times
    max(N^(1/13), N^(2/(11+3/t))).
Since K≥h^(−1/t) and 2(5+2/t)>11+3/t, the recursion condition holds for large N. Both KL terms can be made small enough for total variation ≤1/4 by the binary divergence argument in LC2277D. Even revealing the other cells leaves average bit error at least 3/8. Decoding each bit by nearest local angle costs squared integrated error at least γ²h⁴/256 for an error, by the central half-square. Sum over J² cells and average over the prior. For every adaptive estimator the worst integrated squared risk is therefore at least a positive constant times
    min(N^(−2/13), N^(−4/(11+3/t))).
For t<3/7 both exponents are strictly below 2/9. The nested classes and [RC2280E](LAW.md) now place the threshold infimum in [3/7,1/2]. At t=3/7 this converse gives the regular power and does not decide attainability. For t>3/7 it cannot exclude the regular rate. The original phase question remains open. The proof concerns the integrated second-time count experiment, not a bound on arbitrary quantum measurements.

## RC2280O · NUMERICAL · Finite controls
[Exact controls](checks/control.py) check rational interpolation moments, even and odd row coverage, a posterior tilt with explicit predictive divergence and the exponent inequalities. These are consistency checks, not a simulation of the asymptotic minimax experiment.
