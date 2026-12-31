# CLOSED · Necessary saturation and a strict split at the boundary

## Record check

[357-1](../phase-357-decision-span/FINAL-MEMO.md) reopens with feasible command changes. [Search](bibliography/). Priority OPEN. Use the normalized GCO1 envelope and the exact TRW1 decoder. The switch displacement and rational enclosures were chosen after examining the grouped rows. These are mathematical design comparisons.

## SPL1 · PROVED · At least seven commands saturate at any local maximum

Call a command saturated if |u′|=S almost everywhere on the open set |u|<P. This permits rail plateaus and does not impose finitely many switches. Consider a code locally maximizing the full decision objective under arbitrary sufficiently small feasible Lipschitz perturbations with fixed common start. Pick an optimal decoder using just the span of mean differences, as in GCO1. If this decoder fails to achieve the individual maximum for setting i with positive probability, its command must be saturated.

Indeed suppose the contrary. There is a closed subinterval inside the open set with a positive amplitude margin and a measurable subset of positive measure on which |u′|≤S−δ for some δ>0. This follows by a countable exhaustion and union over positive rational margins. Take bounded functions supported on this subset and integrate them from the left endpoint. Impose zero total integral and orthogonality of the filtered perturbation to every old mean difference. These are finitely many homogeneous linear constraints. Indicators of more disjoint positive-measure pieces than constraints give a nonzero solution. Extend its primitive by zero outside the interval. Scaling down preserves peak, slope and both endpoints. The cascade is injective so the output perturbation is nonzero.

Change only setting i. The old projections still give exactly their old laws. In the new orthogonal direction all other settings have the same mean. After subtracting that common offset the likelihood ratio for i is a nonconstant Gaussian exponential, independent of old projections conditional on the setting and unbounded above. For each old observation all settings have positive posterior. Wherever the old decoder missed the individual maximum, sufficiently high new likelihood makes a table scoring the individual maximum strictly better. This set has positive probability. Keeping the old decision elsewhere gives strict improvement at arbitrarily small perturbation. Conversely if the decoder already maximizes setting i almost surely, an orthogonal split of that setting alone need not be tested for the necessary condition. It cannot improve by increasing its weight, but decreasing that weight might help other settings.

The [enumeration](checks/split.py) finds at most five individual hits per deterministic local table. All conditional Gaussian laws are equivalent, so all nonsaturated settings of a locally maximizing code must be hit simultaneously almost surely by the chosen decoder. At least seven of the twelve indexed commands must therefore be saturated, counting repeated commands with multiplicity. This also holds at the attained global maximum. In particular any two repeated nonsaturated commands with conflicting targets admit a strict split. The claim is about the command envelope in the setting channel, not a quantum uncertainty inequality.

## SPL2 · PROVED · A saturated repeated drive can still be split

Take D=4 in [TRW3](../phase-353-triangle-reward/FINAL-MEMO.md). Retain the ±g groups. Split the tie group into A={4,6}, B={9,11} in the zero-based edge order in the checker. Write f_w for the tie response with descending ramp starting at w=1.5, f=f_w. Move A to w+ε and B to w−ε with ε=.003. Both commands remain rail or slope saturated. They start at zero and finish their descent before D. Keep the original decoder and original two projections. No extra observation is needed for the following improvement.

Use orthonormal coordinates along g and the transverse part of f, so g=(r,0), f=(a,b), b>0. Let p,q,s be the original likelihoods of g,−g,f. The [check](checks/split.py) verifies available four-group rows, in integer payoff units:

| Order | positive | negative | A | B |
|---|---:|---:|---:|---:|
| p>s>q |108|22|22|22|
| p>q>s |108|44|22|0|
| s>p>q |80|22|36|36|

For q>p exchange the first two and last two columns. The six rows attain TRW1 exactly before the split. Thus A minus B as a function of observation (y,z) equals 22 times

    F(y,z)=sign(y) [ z < ((a²+b²−r²)/2 − r|y| − ay)/b ].

Let G be its expectation without the factor 22, under a unit-covariance Gaussian of variable mean, keeping the decoder fixed. At mean f, the [receipt](experiments/split.txt) uses .159<r<.16, |a|<.001, .13<b<.132. Differentiating the Gaussian density gives

    ∂₁G = E[(y−a)F] ≥ 2·.26 ∫₀^.8 t(.432−.5t) dt − .001 =: J,
    |∂₂G| ≤ .4.

For the first inequality the |y| term is nonnegative everywhere. On the indicated interval and its reflection the y density is above .26 by exp(−x)≥1−x. Conditional on y, the threshold minus b is at least −.17−1.25|y|. The normal density is at most .4, giving the displayed probability minorant. Differentiating the conditional normal CDF gives the second inequality. Differentiation is justified by integrable Gaussian derivative envelopes on compact mean sets.

Write h±=f_(w±ε)−f and h=(h+−h−)/2, m=(h++h−)/2. The following bounds use the full waveform norm except for coordinate subscripts:

    ||h±|| ≤ .17 ε,     ||m|| ≤ .2 ε²,
    h₁ ≥ .099 ε,        |h₂| ≤ .002 ε.

The first derivative in w of the drive is S times the indicator of the descending interval of length 2P/S. The cascade contracts the L² norm. Differentiating the filtered interval gives S times a difference of two shifted impulse responses. Each has norm at most √(3/2) by convolution with the unit-mass first pole. The central second difference divided by two is bounded by S√(3/2) ε². These derivative formulas follow by integrating the translated impulse over the moving interval. For the coordinate bounds the program uses the TRW3 squared-integral enclosure at all three switches. It evaluates ⟨g,f_w⟩ by polarization, then uses

    b (h±)₂ = (||f_(w±ε)||²−||f||²−||h±||²)/2 − a (h±)₁.

The same slope-jump and length bounds as TRW3 apply.

For each group the decoder reward lies in [0,36]. Its mean gradient has norm at most 36·.4 by the Gaussian shift TV bound. Its linear Taylor remainder is at most 36·.36 times squared displacement by the integrated second-derivative argument of GCO3. The net gain, including the common displacement and both remainders, is at least

    [22(.099 J−.002·.4)ε − 72(.4·.2 + .36·.17²)ε²]/16000 > 3·10⁻⁹.

Thus even the optimized decoder for the original triangular code is strictly beaten by four commands. This is an existence margin, not a macroscopic effect or an optimized switch schedule. The new affine span has dimension three: the two switching drives deviate from the positive ramp at distinct times and their differences from it are linearly independent by their ordered onsets. The negative ramp difference already starts at zero time. Injectivity preserves independence. The gain above uses only the original two-dimensional observation, so extra input dimension and extra measured dimension must be distinguished.

## OPEN

Can any active setting avoid saturation by always being individually hit? Determine whether a sharp optimality condition eliminates the remaining exceptions, and whether switches can accumulate.
