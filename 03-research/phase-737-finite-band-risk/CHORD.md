# Which input laws can witness a switching advantage?

## Record check

[737-12](POSTERIOR.md) raises the common-law question. The adaptive interval proof is preserved. Here fixed policies may use the entire band. Searched chord, one-dimensional prior and oracle segment across routes, research and context. [Priority limits](bibliography/README.md), [check](checks/chord.py), [receipt](experiments/chord.txt). The four rows and numerical thresholds were selected after exploratory basis comparisons. All inequalities are checked directly without assuming an optimal basis.

## FBR16 · PROVED · Exact inverse modulus for the disk

Write θ=(d,η,b) with ||b||≤η, .9≤η≤1, 0≤d≤.001 and d+η≤1. The desired target is z=b/η. Let F be the true four-row response matrix of the following pulse and detuning pairs in the zero-based FBR4 convention:

    (2,−10), (2,4), (2,6.75), (3,−10).

For each nominal row (1,c,X,Y) of A set M=.001+c+||(X,Y)||+3ε, ε=.0000004 as in FBR7. Thus p≤M<.2. Write S=diag(√(M_i(1−M_i))) and H(v)=|v_η|+||v_b||. These fixed scales upper-bound the standard deviations of one click. They are not local Fisher scales.

For any nonsingular F the sharp global Lipschitz constant of target reconstruction in the response distance D(θ,θ')=||S⁻¹F(θ−θ')||∞ is K/.9, where

    K = max_{σ∈{−1,1}⁴} H(F⁻¹ Sσ).

Indeed the maximum of the convex function on the unit cube occurs at some vertex. The identity z'−z=(δb−z δη)/η' gives the upper bound. Conversely fix a maximizing direction v=F⁻¹ Sσ. Take interior gains tending to .9 and interior targets approaching a unit vector making v_b and −z v_η parallel with the same orientation (arbitrary if either vanishes). Fix d=.0005. For each interior base point a sufficiently small displacement along v remains admissible. Taking the directional limit first, then the boundary limit, gives K/.9. This proves sharpness for the metric, not for statistical risk.

The actual K lies between 34.37 and 34.38. To see this, let B=A⁻¹, C=max H(B Sσ) and E=1.42ε max H(Bσ). The first column is exact and each remaining entry error is at most ε, hence H(B(F−A)v)≤E H(v). Since E<1, Fv=0 forces H(v)=0 and then v_d=0. Applying both triangle inequalities to BFv gives C/(1+E)≤K≤C/(1−E). The [program](checks/chord.py) checks all sign choices and verifies B by rational cofactors within 10⁻³⁵. The extra 10⁻³⁰ in its E is harmless. With 48 decimal digits, entries below 10000, scales below one and E<.001, rounding in the remaining cube operations is below 10⁻²⁸. FBR7 covers the underlying quadrature.

## FBR17 · NO-GO · No single straight segment can supply the required prior

For any known segment L in the feasible affine coordinates choose the one row attaining the largest standardized absolute slope along it. Its detuning and pulse are fixed before data. A nontrivial segment has nonzero slope by invertibility. Repeat that one row N times, clip the empirical click frequency to its interval on L, and invert on L. For any truth on L, D between reconstruction and truth equals the absolute error in that one standardized response. Clipping contracts and the Bernoulli variance bound gives expected squared distance ≤1/N. The same result for a singleton is immediate. Therefore

    worst squared disk risk on L ≤ (34.38/.9)² / N < .01460 at N=100000.

This includes every two-point prior, arbitrary unequal weights and all continuous priors on a segment. The row can depend on the prior support. The result is not a uniform policy for unknown segments.

More generally let δ² be the prior mean of squared D-distance to L. For each truth choose a closest point on L. Relative to that point the standardized empirical mean has conditional squared error at most 1/N plus squared distance to L by centering. Projecting and using the triangle inequality in root mean square gives

    Bayes risk ≤ (34.38/.9)² (√(1/N+δ²)+δ)².

At δ≤.00023 this is below .0169, even if some inputs lie far from L. Replacing the average squared distance by its supremum gives a uniform version. Hence a prior proving a floor above .017022 must have more than this residual spread about every feasible affine segment. This necessary condition is not sufficient. It concerns the four input coordinates together. A line in z alone need not be a line when calibration varies.

## FBR18 · NO-GO · The entire translated support is easy at one outside frequency

Even the convex hull of the two [FBR15](POSTERIOR.md) boxes admits a fixed estimator with worst squared disk risk below .005222. No knowledge of the realized box, translation or calibration is supplied. Every point in the hull equals a+t v+e, 0≤t≤1, where a is input 8 plus the box center, v=input 27 minus input 8, and |e| is bounded componentwise by w=(.00003,.00005,.01,.02). This follows by convexity of the common translation box.

Use only pulse 2 at −10. With nominal first row r, project (empirical click fraction − ra)/(rv) onto [0,1] and return the disk coordinates of the corresponding center segment point. The nominal response gap exceeds .00958. Bias in the response is at most |r|·w+3ε. Its variance is at most S₁₁²/N. By clipping and the target difference identity, root risk is bounded by

    [H(v) √(S₁₁²/N + (|r|·w+3ε)²) / |rv| + H(w)] / .9.

The receipt evaluates its square. This rules out the FBR15 prior even without the translation oracle for the unrestricted lottery comparison. It leaves the original interval result intact because −10 is outside that interval.

## FBR6 · OPEN

The numbers above are upper bounds on support-specific fixed procedures. They neither certify a full-disk policy nor compare exact mixed and fixed optima. For the full-band dual, screen prospective priors for distance to response lines and for low-risk single rows before attempting the adaptive posterior recursion. Distinct hidden directions must remain difficult under the same law.
