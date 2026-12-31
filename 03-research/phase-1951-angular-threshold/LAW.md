# Delayed feedback changes the angular threshold
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1950](../phase-1950-reference-transition/LAW.md), [1949](../phase-1949-reversal-robustness/LAW.md), [1948](../phase-1948-calibration-price/LAW.md). Reopen 1950-4 for angular uncertainty with zero current setting leakage.

Use the ten-label experiment of 1950, disk input (x,y), trusted mixed references, N total trials and squared trace-distance loss. Let M_N be optimized worst expected loss. Current source and sign choices are hidden from the response table and angular error; the angle acts only on reversal. The entire past including choices and outcomes is available after each trial. We compare a single fixed unknown angle with a predictable angle allowed to use this past. In both models deletion coefficients may vary predictably under the same full operator constraint. Set l=1/15, h=1/12, s_N=sin(Θ_N/2), 0≤Θ_N≤π. No external measurement of the angle is provided.

## AT1951A · PROVED · Fixed angle need not cost leading precision
If limsup √N s_N≤2 and the angle is fixed, N M_N→15/4. The constant 2 is sufficient only. The lower bound follows by admitting the ideal submodel of 1948 D.

Use signals only, fresh fair signs and corrected means of the first L=floor(2lN−N^(2/3)) arrivals per axis, projecting onto the disk and returning zero on shortage. Write u=(x,y), r=‖u‖, m=(u+Rθ u)/2 and z=(u−Rθ u)/2. With b₊,b₋ the two raw coefficients on an axis in a given trial, direct averaging over the private sign gives conditional corrected mean on arrival

    m_i/(1+β z_i),   β=(b₊−b₋)/(b₊+b₋),   |β|≤1/9.

Indeed the reversed raw mean is −(Rθ u)_i. Axis arrival probability remains ≥2l. By the conditional arrival argument in 1949 C the predictable means at successive arrivals are mixtures of these ratios. Since m,z are fixed throughout the run, the averaged predictable means differ from m by a vector V with ‖V‖≤r² s_N/(9−s_N), using ‖z‖≤r s_N and ‖m‖≤r. The vector U of averaged centered signs has mean zero and E‖U‖²≤(2−r²+o(1))/L uniformly: each conditional variance is one minus the squared predictable mean, which differs from the ideal coordinate's squared value by O(s_N). Continue the trial sequence beyond the deadline with a valid rule as in 1949. The shortage contribution is exponentially small in N^(1/3).

The cross term between U and the fixed m−u vanishes. Bound V by the triangle inequality in mean square. Twice the root of N times the achieved squared risk is at most

    √[15−(15/2−4)r²] + 2r²/9 + o(1) ≤ √15 + o(1),

by the tangent bound for the square root since (7/2)/(2√15)>2/9. The variance improvement away from the origin absorbs the fixed bias. This calculation does not extend to a random angle chosen after viewing earlier signs.

## AT1951B · PROVED · A predictable two-block nuisance family
Fix 0<t≤1 and assume Θ_N≥t/√N. Set C=64, r=t/(16C), γ=rt/(2C)=8r². For sufficiently large N take the product cosine-squared prior of 1948 B on the square of half-width N^(−1/4) centered at (r,0). It lies inside the disk. For each point of the square specify a legal nuisance table as follows. Each table is fixed as a function of past records at the start. Its constants may be correlated with the true input in the lower-bound prior because the guarantee is over every input-table pair.

During the first n=floor(N/2) trials take perfect reversal and equal active coefficients l, with inactive labels untouched. Let m₀ be the number of signals there. For each signal let Y be the corrected sign on the y axis and zero on all other events, including misses. Its conditional expectation given the action is 2ly and second moment 2l. Use the past statistic ŷ=ΣY/(2l m₀) when m₀≥N/4. For smaller m₀ set the feedback variable z to zero. Otherwise set

    z=clip(√N(y−ŷ)/C,−1,1).

The probability of m₀≥N/4 and |√N(y−ŷ)|≥C is at most 8/(2l C²)≤120/C² by the second moment of the first-block martingale sum (variance ≤2·l·n, threshold 2l C√N/4). No conditioning on the random number of signals is needed.

For the entire second block take θ=−tz/√N, x-axis coefficients l and raw y-axis coefficients

    b_j=l(1−j rt z/(2√N))/(1−rt/(2√N)),    j=±1.

They are in [l,h] for large N, implemented by equal scalar deletions within each group as in 1950 C. Inactive outcomes remain untouched. The table needs no current setting or source label. It uses the disclosed first-block history just once. Policies that avoid first-block signals are covered separately by their information cost.

## AT1951C · PROVED · Strict directional information loss
Work at fixed realized history when differentiating a conditional likelihood. Except at finitely many clipping boundaries for each N, the derivative of z in y is √N/C on the good histories G={m₀≥N/4, |√N(y−ŷ)|<C}, and zero elsewhere. Its derivative in x is zero. The likelihood is continuous and piecewise smooth so integration by parts has no boundary jumps. Action kernels, including independent private seeds, are parameter free given the recorded past and seed. They contribute no score.

Write F=1/(1−r²)+1. A first-block signal has Fisher trace 2l F+o(1) uniformly on the prior square and a reference has zero. In the second block on G the y probabilities for a signal are b_j(1+j y) for identity and b_j[1−j(x sin θ+y cos θ)] for reversal. Their y derivatives tend respectively to j l(1−γ) and −j l(1−γ): in the latter case the reversal term contributes −j l(1−rt/C) and the gain derivative contributes −j l γ. Their x derivatives vanish in the limit. For the x probabilities the y derivative from rotation is O(|y|+|θ|), hence tends to zero; the x derivatives tend to ±j l according to the setting. The limiting miss derivative is zero by summing opposite signs, and its probability is bounded away from zero. For references only the two y coefficients contribute, with limiting trace 2l γ². Repeated labels within a group do not change the trace. Thus on G every second-block action has trace at most

    2l [F−H]+o(1),     H=2γ−γ².

Off G the bound is 2l F+o(1) since derivative feedback vanishes. Uniformity follows from the bounded derivative products, the shrinking square and the positive limiting probabilities. These conditional traces add in expectation by martingale orthogonality of the scores.

Let b=Pr(m₀<N/4) under the joint prior. On this event at least N/4−1 first-block trials were references. Also Pr(G)≥1−b−120/C². Dividing total expected information by 2lN therefore gives at most

    F−b F/4−H Pr(G)/2+o(1)
    ≤ F−(H/2)(1−120/C²)+o(1) ≤ 2−r²+o(1).

Here F/4≥H/2, F≤2+2r² and H≥8r². The prior adds only 2π²√N. The two-coordinate integration-by-parts bound of 1948 B yields

    liminf N M_N ≥ 1/[2l(2−r²)] > 15/4.

The same argument applies along any subsequence with the stated angle allowance. The excess lower bound is small; it proves strictness, not its optimal magnitude.

## AT1951D · PROVED · Joint threshold and scope
For the full delayed-feedback model of this phase with the classical setting channel of 1950 reinstated,

    N M_N → 15/4    iff    √N d_N → 0 and √N Θ_N → 0.

Sufficiency is 1950 D. Necessity follows by selecting a positive lower allowance on a subsequence, using 1950 F for setting leakage and B–C for angular drift. Each obstruction already works with the other imperfection absent. In particular Θ_N=1/√N with no setting leakage gives the ideal leading constant for fixed angle by A, but a strict penalty with delayed feedback. The ability to read earlier preparation choices and outcomes is a model assumption. This theorem does not assert the same penalty for a time series fixed in advance or a device with no history access.

## AT1951E · NUMERICAL · Scope
[Code](checks/control.py), [output](experiments/control.txt). Exact rational controls test limiting score coefficients and inequalities. They are not finite-N estimates of the asymptotic penalty. No laboratory drift model or priority verdict is supplied.
