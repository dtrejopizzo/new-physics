# Finite-budget partial separation

## Record check

[736-1](../phase-736-fixed-detuning-band/FINAL-MEMO.md) reopens at N=100000. See [metadata limits](bibliography/README.md), [certificate](checks/risk.py) and [receipt](experiments/risk.txt). All design numbers and band endpoints below were selected after exploratory grids, without any claim of optimality. An exploratory floating point inversion failed at singular designs. The initial certificate hardcoded four rows before correcting its three-row solve. Centered pairs failed near 2.114. Moving the center extended coverage, but an attempted extension to 7.5 stopped near 7.118. None of these failures proves feasibility for a competitor.

Use FDB1 throughout, with dimensionless frequency, four available shapes, common known transfer, fresh rested trials, no standards, unknown constant intercept d and gain η. Loss is squared Euclidean error on the continuous unit disk. Every nominal c,X,Y has error ≤ε=.000005 by the identical 8000-cell FDB1 enclosure. No frequency changes inside an aperture.

## FBR1 · PROVED · Three settings

Use only the third pulse (ramp pair 0,6) at −10, 3.25 and 8.25 for 25000, 42000 and 33000 trials respectively. Let A have nominal rows (c,X,Y). Use W given by the last two rows of its inverse divided by .955. Apply W to the three sample frequencies minus .0005 and project onto the disk. The check directly tests the inverse product to 10⁻³⁰. Before projection the nominal bias is bz+u with b=η/.955−1 and u=(d−.0005)W1. Write T_i for squared column norm of W divided by count. Variance trace is bounded by

    Σ T_i (.001+η(c_i+3ε)) + η Σ T_i (X_i,Y_i)·z

by independent Bernoulli variance ≤ mean. Add squared bias. Bound the quadratic part by b² and the linear term by the norm of its combined coefficient. The resulting expression is separately convex in gain and intercept, so test the four corners of the enclosing rectangle. Add 3ε times the Euclidean norm of absolute row sums of W to the resulting root risk by Minkowski for mean error. Projection contracts. Worst risk <.021064 including rounding. This prices shots, not reset or frequency settling time.

## FBR2 · PROVED · Deterministic band exclusion

For each leaf choose v=(v₀,v₁,V) with |v₀|≤.0005, 0≤v₁≤.049 and ||V||+l≤.89. In coordinates (d,η,ηz) take the two points

    (.0005,.95,−l V/||V||) ± v.

Both are admissible and half target distance is (.95||V||+l v₁)/(.95²−v₁²). This gives the lower estimate (||V||+l v₁/.95)/.95. The solver proposes directions by equating signed standardized shifts at the midpoint. Only direct checks determine acceptance.

For interval width L, coefficient interpolation allowance is e=ε+L²/32 since FDB1 bounds curvature by .17(1+1/(2π))<.25. At each endpoint form lower central mean P by subtracting (.95+1.42l)e from nominal and upper shift H by adding e times the absolute sum of the last three components to |av|. Throughout the cell the true central mean p≤.17 and the shift h satisfy

    |h|≤.04p,   h²≤q p(1−p),

where q is the largest endpoint H²/[P(1−P)] across all rows. Indeed P interpolates affinely, H bounds the interpolated absolute shift by convexity, and variance is concave and increasing here. The check uses P≥.00041 and H≤.0399P. For x≤.04², √(1−x)≥1−.501x by squaring. Apply this to both outcomes as in FDB2. Conditional affinity is ≥1−.501q for every adaptive pulse. Thus squared half-distance times (1−.501q)^200000 bounds worst risk from below. All 279 leaves covering [−10,7] exceed .02201 in the calculation, hence risk >.022.

For arithmetic, treat rounded v as exact decimals. The FDB1 coefficient allowance already includes quadrature and Taylor errors. In the remaining tests 48 significant digits suffice: inverse product residual is checked directly, W entries below 1000, nonzero ||V||≥10⁻¹² by quantization, P>.0004 and power derivative ≤200000. Even 10⁻³⁵ absolute error per bounded sum before division amplified by 10¹² and 200000 stays below 10⁻¹⁶. The final margins exceed 10⁻⁷.

## FBR3 · OPEN

The alternative pair depends on frequency. Do not average these worst risks over randomized initial frequencies. Neither a common prior nor a deterministic exclusion on (7,10] has been proved here. A fixed frequency with a smaller upper bound alone would not rule out a better switching design. Compare the explicit design with a multi-point lower certificate next.
