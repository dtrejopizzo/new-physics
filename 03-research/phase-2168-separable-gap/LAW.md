# A finite separable benchmark for the exchange standard
## Record check
[Design](DESIGN.md), [screen](bibliography/), [ES2167](../phase-2167-exchange-standard/LAW.md), [readout](../phase-2165-additive-flags/LAW.md). All risk numbers mean N times squared Euclidean Bloch error in expectation. No priority claim.

## SG2168A · CONDITIONAL · Matched experiment
Keep the ES2167 continuum embedding, N=40000 electrons in 20000 independent pairs, equal marginals s throughout the radius R=.15 ball, independent local collisions and losses with q=.99×.98. Compare the internal standard to sources separable across the two orbital registers, with any known real correlation tensor T independent of s, physical and separable for every s. Both use the same fixed laboratory axes. The comparator may use the conjugate tetrahedral pair record on every pair, or the exchange measurement on any subset chosen before current flags. Unsuccessful pair counts are erased. No additional local rotations, partial-survivor analysis or collective remeasurement. All classical estimators including biased ones are allowed. We even reveal true occupations and fix p=.5 and δ=0 for the lower bound. This comparison constrains the input correlations and the receiver. It does not compare all possible quantum measurements or source preparation costs.

## SG2168B · PROVED · Geometry of admissible tensors
Write D_i=diag(±1,±1,1) with equal transverse signs, determined by occupation i. For the eight vertices v put

    d_v=1+vᵀD₁ T D₂ v,   g_v=(D₁+D₂)v.

Require |d_v−mean_v d_v|≤ε for every occupation pattern. Diagonal tensors have ε=0. Off-diagonal part of operator norm ≤ε suffices. For any separable mixture, tr(D₁ T D₂)≥−1 since each product contributes a dot product of two vectors of norm ≤1. Thus mean d_v≥2/3. The means for matched and mixed occupations are respectively a and b with a+b=2+2T_zz/3. Nonnegative probability of both spins down at s_z=R gives 1−2R+T_zz≥0, hence a+b≥23/15. The class is nonempty, for instance T=0 is realized by the equal mixture of one polarized register of vector 2s and one maximally mixed register in the two orders.

## SG2168C · PROVED · Integrated score bound
Given occupations and double survival, the raw vertex probability is 3(d_v+g_v·s)/32. The residual singlet probability is constant in s. Exchange outcomes also have no marginal term since H and H² have only constant and bilinear terms. Thus granting all pairs to the tetrahedral reader upper bounds information. Give s prior density proportional to (1−|s|²/R²)² in the ball. By radial integration E s_j²=R²/9 and the prior score in each coordinate has squared mean 14/R²: after scaling to unit radius the radial normalization integral is 8/105, second moment integral 8/315, and for the prior score the numerator is 16/15.

For matched occupations |g_v|²=4 and each squared coordinate is 4/3. For mixed occupations only the axial coordinate survives with square 4/3. Put f=1 or 1/3 respectively. Symmetry of the prior averages the reciprocal denominator to the expectation of

    1/d_v + (g_v·s)²/[d_v(d_v²−(g_v·s)²)].

Writing x for the vertex mean of d_v, expand 1/d_v exactly as 1/x−(d_v−x)/x²+(d_v−x)²/(x²d_v). After averaging the reciprocal is at most

    j(x,f)=1/x+ε²/[x²(x−ε)]+4fR²/[9(x−ε)((x−ε)²−4fR²)].

All denominators are positive for ε≤.1. The factor (3/32)×8×(4/3) is one. Multiplying by q² covers erasures. The same bound holds for either fixed terminal phase because each tetrahedron is an antipodal representative set of the cube and the integrated terms are even. The orientation is not selected by the source.

## SG2168D · PROVED · Separable risk floor
For fixed f, j is decreasing and convex in x since each term is a positive product of reciprocal positive affine factors with positive slopes. The difference j(x,1)−j(x,1/3) is decreasing by the convergent geometric series in 4fR²/(x−ε)². Thus the largest sum j(a,1)+j(b,1/3) under the preceding relaxed constraints occurs at a=2/3,b=13/15: reduce the sum of arguments to 23/15, maximize the convex function at an endpoint, then assign the smaller argument to the larger f.

Set I=q²j(2/3,1), Z=q²[j(2/3,1)+j(13/15,1/3)]/2. Matched and mixed patterns are equally likely. Per-pair integrated Fisher diagonals are at most I/2,I/2,Z. Any adaptive selection within the menu obeys the same upper bound because exchange contributes zero and the fixed coin tetrahedral information dominates pointwise. Conditional scores are orthogonal by zero conditional mean. For n=N/2 the joint prior and outcome score thus has second moment ≤n times the corresponding bound plus 14/R². Integrating the derivative of the joint density against estimator minus coordinate gives one by the vanishing boundary term. One may project estimators onto the ball first. Cauchy–Schwarz in each coordinate yields the uniform worst-risk floor

    2[2/(I/2+P)+1/(Z+P)],   P=14/(nR²).

This argument uses no unbiasedness condition. Unknown occupations and collision phase cannot lower this minimax floor since the easier revealed subexperiment is included.

## SG2168E · PROVED · Perturbed paired source
Allow T=−κI+E with operator norm of E at most η, [κ_min,κ_max]=[.68,.69] and η=.001. Any physical such source suffices. In fact the unperturbed minimum eigenvalue is at least (1−.69−2R)/4 and the nine Pauli perturbations cost at most 9η/4 in norm. The marginals are unchanged. Retain ES2167 estimation clipped to the new interval. Rotations preserve the error norm. The mean of 2H²−1 shifts by at most η, and that of H by at most η since each uses a single diagonal or half the difference of two off-diagonal entries. Thus the scaled strength error increases by at most √m η, and the scaled ordered-flag numerator error by at most √m q² η/2 since flag disagreement has probability ≤1/2. Use κ_max+η for the H² variance bound. In ES2167D substitute these enlarged errors before the ratio bound. The data first moment is unchanged, and each tr T/3 term shifts by at most η. Add η to A and ηS to T₀ in ES2167E. These are finite-budget perturbation bounds. Fixed mismatch may leave an asymptotic bias.

## SG2168F · PROVED · Trusted entanglement check from the same counts
Among the 17000 data pairs retain double survivors with both spectator clicks. A click certifies occupation under the assumed absence of false positives. Equal local rotations preserve the singlet projector. Its observed double-A frequency therefore has expectation (1−tr T)/4, at most .5 for separable pairs, at least .7 for both tested entangled classes. Reject separability when at least 2500 such pairs occur and their singlet frequency exceeds .6. The independent count has per-trial probability q²(ep)²>.19. By the bounded-variable exponential bound of FB2164D the probability of too few hits is below exp(−60). Conditional on sufficient hits the false positive probability is at most exp(−50) and the missed detection probability at most exp(−50) for the stated alternatives. This needs trusted charge assignment, loss independence and Bell analysis. It does not exclude arbitrary classical outcome simulators or demonstrate contextuality.

## SG2168G · NUMERICAL · Strict gaps
[Exact replay](checks/control.py), [output](experiments/control.txt). Rational lower bounds and upward roots, with √3000 bounded by 55. For diagonal separable sources the floor exceeds 6.8194 while the original ES2167 protocol has upper bound below 6.7323. For ε=.10 the separable floor exceeds 6.5376 while the perturbed stronger source of SG2168E has upper bound below 6.4006. The second comparison changes the allowed κ range. The original bound alone does not settle ε=.10. Both use 3000 calibration and 17000 reconstruction pairs on the entangled side. These are finite minimax separations for this menu only.

## SG2168H · OPEN · Boundary
The score bound uses fixed correlations. If T varies with s then the singlet and exchange outputs can themselves encode the target. Likewise highly anisotropic tensors outside the stated envelope can assign small probabilities to informative vertices. Next optimize the separable converse over all physically admissible fixed tensors without the diagonal restriction. Independent priority, device validation and unrestricted classical controls remain open.
