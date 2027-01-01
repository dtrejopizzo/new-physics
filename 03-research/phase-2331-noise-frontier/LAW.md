# A variable false-click ceiling
## Record check
[2330 F](../phase-2330-noisy-bin/LAW.md) left declining noise open. Local record and context searches for vanishing and declining false clicks found no uniform transfer. [Screen](bibliography/). The boundary differences below address the single false bit, which is not controlled by interpolating the two endpoint experiments.

## NF2331A · CONDITIONAL · Scope
Use 2330A with known ceiling 0≤p=p_n≤min(1/2,1−b_min) on both offsets. Individual rates and positive contrasts can remain unknown and predictable. Also consider the subclass with fixed disclosed false-only probability p on each rail. Keep matched signal and blank readout, conditional independence, private settings, exact flag, complex Lipschitz slack and the compact positive stationary temperature interval. Constants below are uniform in p. Suppress fixed log powers. Use expected absolute error for the normalized gated late-bin probability.

## NF2331B · PROVED · Frontier
At each θ, with α=arctan(θ)/π, the minimax risk in either experiment has order up to logs

    max(n^(−2α/5), p^(1/4) n^(−1/8)).

Indeed [2328 E](../phase-2328-coincidence-floor/LAW.md) gives the second lower bound with uniform constants by choosing the smaller scale there. [2326 D](../phase-2326-common-carrier/LAW.md) gives the first by simulating the readout. For p=n^(−s) times a fixed admissible constant the ideal exponent is retained exactly when s≥max(0,8α/5−1/2). This is a power criterion, not a device-specific finite-sample threshold.

## NF2331C · PROVED · Recombining the boundary terms
Use the two mass expansions, separated shifted factors and local windows of [2329 B–D](../phase-2329-dark-bin/LAW.md). Write t for the sum of shifted indices. A high positive group D has scale r=k=J/h. A low group L has scale r=1/h. Treat pure shifted pairs as L with r comparable to one. On a given coordinate and output piece, the two ordinary factors use the same window on the two sides. The mixed case uses the window square and the low label L. All bounds below are before the separated exponential cost unless indicated.

On each chain of windows approaching one endpoint, order from coarse to fine. For an L term write its form as w_j B_j where w_j is its value on two constant output functions and B_j the normalized form. Here the arguments are the actual output functions before multiplication by the window, including a shifted output if present. For mixed terms w_j is the integral of the squared window. For ordinary low terms it is the sum of squared low coefficients of the constant function, comparable to h_j by the zero coefficient and Parseval. In both cases B_j(1,1)=1. Decompose the finite sum exactly as

    (Σ_j w_j) B_0 + Σ_{j≥1} (Σ_{l≥j} w_l) (B_j−B_{j−1}).

Choose the dyadic chains with a fixed number of central windows treated individually at scale one. Successive supports have a common enclosing interval of length O(h_j), and the tail weight is O(h_j). Each difference is therefore a bounded combination of the original unnormalized measurements at comparable scales. It cancels a constant pair exactly. The D terms are unchanged.

## NF2331D · PROVED · Improved omission
Put a=max(r₁,r₂), b=min(r₁,r₂), R=a^(3/2)b^(1/2), rounded upward dyadically. Each recombined tuple before separating shifts has mass at most C exp(−αt)/R. If the larger scale belongs to D, use the a^−2 bound of 2329D. It applies to each constituent separately and a²≥R. Otherwise the larger scale is a fine L difference of length h=1/a, apart from harmless bounded scales. Denote the other length by g=1/b when it is L.

Here are details of the cancellation with spectators. In the fine coordinate restrict both output amplitudes to the common enclosing interval and subtract their respective averages there. Apply the other coordinate's windowed low analysis, D analysis, or windowed mixed output on the appropriate side first. These maps are L² bounded up to the shifted decay factors. The fine-coordinate derivative of each resulting amplitude has L² norm bounded by the incident H¹ norm times those factors. For a shifted leg in the fine coordinate use the pointwise shifted bound also for one derivative up to logs. This follows by differentiating the omitted Cauchy integral in 2311C at height y bounded away from zero, gaining at most a factor O(1+t); choose the Taylor truncation there with extra polynomial accuracy so differentiating its remainder within each fixed cell is negligible. Window chains never cross a cell boundary.

Thus the subtracted part has L² norm O(h) times the energy norm by the interval difference inequality. For the unsubtracted part the L² norm on the rectangle is O(√(hg)) times that norm when the other rail is L by 2329D, including pure shifted maps. For another D at scale b the corresponding bound is O(√(h/b)) by the same D spectator sup estimate there (a shifted fine leg can use the stronger 1/b bound). These statements include the side's shifted exponential factors. The fine difference form with its tail weight has bounded L² operator norm and annihilates the pair of averages, also for vector-valued averages by tensoring. Expanding with at least one subtracted factor gives O(h√(h/b)) as required. All estimates average over the incident ensemble by the second moment bound. Unlike the original rectangle estimate this gains a factor √(b/a) when a low window is much smaller than its companion.

## NF2331E · PROVED · Conditional score costs
Keep R≤n^(1/5). Use 2329E's calibration at k_c comparable to n^(1/5)R^(−1/4), using unequal anchor scales and contrast monitors from 2330C. Because R dominates both rail scales and the old calibration proof uses only the individual operator bounds (D costs one from H¹ to H¹₀, L costs √r), the same contracted bias O(R n^−2/5) holds. The corrected multiplier has additional slope D₀=n^(1/10) R^(−3/4) up to logs and height O(n^−1/10). For D, r≤√R whenever the larger scale is D. When the larger scale is L the D scale is the smaller and also satisfies r≤√R. Thus this height is O(1/r).

For one corrected row only, divide its physical scale by 1+D₀/r. Leave the opposite row unchanged and polarize after these separate scalings. On ordinary low rows the correction slope contribution after baseline scaling is O(hD₀); on mixed local and global rows it is respectively O(hD₀) and O(h^1.5 D₀); on D rows it is O(D₀/k). Hence the original caps hold. The common interpolation strength is chosen after both factors are set. The conditional score range acquires the factor 1+D₀/r once, not twice.

For each rail the root second-moment costs, including the Fourier sampling weight, are bounded by the following two terms before that correction factor:

    clean contribution     r^(3/2)
    false contribution     √p r³.

For L the clean bound is 2329F. The inverse product of the two row scales is h^−3 for low ordinary, h^−5/2 for mixed and bounded for pure shifted. For D the product inverse times J is J k²/h=k³. The clean D calculation of 2329F still applies: the scaled sum has the same envelope bounds and the same O(1/k) unscaled perturbation, since the correction was only shrunk. Thus the simultaneous clean term uses the joint band average there, not an assumption of independent signal electrons.

To justify multiplying the costs, each ideal bit X and observed bit X' satisfy E[X'|X]≤X+p. Bound the squared observed signal-blank difference by the sum of observed bits on that rail. Conditional independence of the two readouts bounds the flag-weighted product by the ideal product of sums, two single sums each times 2p, and 4p². The first uses 2329F, the singles use its individual overlap and blank bounds, and the last uses only the inverse scales. Offset cancellation in the mean remains exact by 2330C. Strength interpolation contributes only logs.

## NF2331F · PROVED · Uniform allocation
The clean product is at most R^1.5. The larger single false coefficient is a³ b^1.5≤R^2.25 and the double coefficient a³b³≤R³. Hence the single term is bounded by the geometric mean of the clean and double bounds. For the correction surcharge divide these three coefficients by the active r≥b. They are then at most R^1.5, R^2.25 and R^2.5 respectively, the last since a³ b²≤a^3.75 b^1.25. After multiplying the surcharge by D₀, the root sampling error plus calibration bias, before restoring exp((1−α)t), is bounded by

    n^−1/2 (R^1.5 + p R³) + n^−0.4 (R + √p R^1.5 + p R^1.75).

Use one cutoff per monomial. Write s=−log p/log n, taking p=0 by dropping the terms containing p. For each pair (d,c) in

    (2.5,0.5), (4,0.5+s), (2,0.4), (2.5,0.4+s/2), (2.75,0.4+s)

require R^d exp t ≤ n^c. A failed cutoff costs at most n^(−min(c/d,cα)) by D. On retained terms the corresponding error R^(d−1) exp((1−α)t) n^(−c) obeys the same bound by comparing log coefficients. Each cα≥0.4α. Each c/d≥min(0.2,0.125+s/4): for the last two compare affine expressions at s=0 and s=0.3, then use monotonicity. Keeping the noise factors in these last two cutoffs matters; dropping them would leave an artificial 0.4/2.75 limitation.

Sum over the polylogarithmic tuples. The temperature fit, common denominator, mass clipping and pre-truncation inverse comparison of 2330E apply because the calibration moments have the same effective gain floor and the proxy return is bounded on each summed L² contraction. The cutoffs themselves do not require knowing θ. This proves B. The claim is asymptotic and supplies neither a laboratory noise specification at a given finite budget nor protection against common-mode false coincidences.

## NF2331G · NUMERICAL · Checks
[Exact checks](checks/control.py) verify the boundary recombination, scale inequalities and exponent comparisons on finite grids. No finite grid replaces the analytic proof. Independent accuracy and priority audits remain open.
