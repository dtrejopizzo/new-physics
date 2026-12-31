# Optimal recovery does not determine the coherent memory exponent
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1993 A–B](../phase-1993-flagless-scores/LAW.md), [1989 B](../phase-1989-matched-recovery/LAW.md), [1988 A–E](../phase-1988-periodic-weights/LAW.md). Internal dependencies remain subject to independent audit.

## SR1994A · PROVED · Risk
Use exactly 1993A on the smaller inclusion with λ=1/64, 0≤b≤1/20. Write g=√(1−b²). Let E be the infimum over normal recovery channels carrying ω to Ω of the largest of the four half predual distances between recovered ν and μ. The same infimum holds for uniform mean loss. Indeed simultaneous quarter turns about Z cyclically permute the four labels and preserve both references. These product automorphisms extend normally by reference invariance. Average the four conjugated channels. Convexity bounds every new loss by the old mean. This argument also applies without the reference constraint. Below either convention can be selected throughout, separately.

## SR1994B · PROVED · Thermal comparison
For a summable real transverse sum D=Σ d_i P_i (one axis), the reference Jordan functional J(D)=ω({D,·})/2 satisfies

    max |d_i| ≤ ||J(D)|| ≤ E_sign |Σ d_i ε_i| / g,

where ε are independent fair signs. Test P_i for the lower bound. On finite products with density R the Jordan density equals √R D √R/g by checking each single spin off-diagonal matrix entry. Splitting D into positive and negative parts bounds the trace norm by Tr R|D|/g. Measuring the common axis gives the fair product law. Tensoring the untouched reference preserves the functional norm by contractivity and restriction. Pass by absolute summability. If one coefficient dominates the sum of all other magnitudes, averaging its sign gives exactly its magnitude in the numerator.

## SR1994C · PROVED · Shift sandwich
Suppose w₁≥1/2. Then

    a−c w₁/g ≤ 2E/λ ≤ (a−c w₁)/g.

Indeed the full opposite-sign distance is at least λa by testing the hidden P, the visible distance at most λc w₁/g by B. Triangle inequality and contraction give the lower bound even for the mean. For the upper bound map input site one to H and site i+1 to output i. This bijection preserves the product reference and extends to a normal isomorphism by the product GNS isometry with dense range. The residual coefficients are a−cw₁ and c(w_i−w_{i+1}). The latter sum to cw₁, below the former. Apply B. Thus the shift is globally optimal at trace. At positive bias its excess risk is at most λa(1/g−1)/2. It beats the Petz error λa/2 throughout this range since c w₁≥1/8 and g>99/100. Optimality of the shift at positive bias is undecided.

## SR1994D · PROVED · Gram control
For the matched Gram pair of 1988E the periodic head x exceeds 51/100 by substituting that value in x²+H(1−x)² and using monotonicity. Its upper bound in C lies strictly below the dyadic lower bound since a(1−g)≤ab²<c(x−1/2). Thus matching Gram and Petz errors alone does not match optimal recovery.

## SR1994E · PROVED · Exact matching by transverse variation
Fix any finite m≥2, k=m+1. Take n=k+1 prefix sites with u_i=2^(−i)/(1−2^(−n)). Attach the normalized dyadic tail T of mass ε to (1−ε)u. For the other experiment attach the normalized periodic tail T' of 1988E of the same mass. Prescribe its first weight y₁=(1−ε)u₁+t. Solve

    Σ_{i=2}^n y_i^j = Σ_{i=1}^n ((1−ε)u_i)^j − y₁^j + ε^j Σ_i (T_i^j−T'_i^j),   1≤j≤k.

At ε=t=0 the remaining Jacobian is Vandermonde times k!, invertible. The implicit function theorem gives a continuous solution on a neighborhood. Fix ε>0 small and δ>0 small enough that throughout |t|≤δ both heads exceed 1/2, all prefix ratios and the junction are below 2/3 and all weights positive, by strict slack at zero and vanishing junction ratio. The first equation normalizes. Power sums match through k. Grouping word indices by equality partition gives equal product-reference moments by inclusion-exclusion on distinct sites, since each block contributes a single-site expectation and a weight power. Signal expectations insert at most one more score. Adding the common hidden term preserves equality.

For fixed b the optimal risk is continuous in weights. Each channel's loss changes by at most λc times the ℓ¹ change by contraction and ||J(D)||≤||D||, uniformly through the infimum. Whenever a(1−g)<cδ, C puts the periodic risk strictly above the dyadic one at −δ and strictly below at δ. Hence some t matches the optimal risk exactly. Indeed any match satisfies |t|≤a(1−g)/c. This is pointwise in b, with no assertion of a common root for both channel conventions or for all temperatures. Petz error remains identical.

## SR1994F · PROVED · Separation survives tuning
Use 1988A after the coherent dimension limit. Its bounds on both powers are uniform here in the finite prefix. Specifically in 1988C the exceptional prefix contraction contributes a fixed multiplier at each b, disappearing upon division of log costs by log dimension. The subsequent block defects and multipliers depend only on the normalized periodic suffix. The first-site gap is uniformly ≥2/5 and the finitely many prefix weights are bounded away from zero on the compact parameter interval. In 1988D one may retain the entire prefix coherently (fixed dimension factor), applying the tail construction to the remaining sites. In the squared score residual of 1988B this leaves zero prefix error and multiplies tail cost by squared tail mass, with the untouched prefix in its thermal purification. The transfer constants use the common amplitude and unit weight sum. The same reasoning covers the extra hidden prefix and visible amplitude cλ. Thus neither bound requires a bias threshold depending on the chosen root. The dyadic and periodic corrections to ln(2)(β±−2)−b² have opposite strict signs at order b⁴ by 1988E. For every sufficiently small positive b even the two envelopes are disjoint on each level despite exact recovery matching. This concerns delayed-question Shannon regret and trace recovery, leaving relative entropy loss and simultaneous matching of several recovery metrics open.

## SR1994G · NUMERICAL · Controls
[Exact arithmetic](checks/control.py) checks D and finite sign averages at trace. [Output](experiments/control.txt) does not certify the infinite memory theorem.
