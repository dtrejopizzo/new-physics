# CLOSED · Calibration through an unknown occupation transition

## Record check

[731-1](../phase-731-paired-standard-order/FINAL-MEMO.md) assumes a preserved occupation. The search included hidden Markov models, repeated readout and back-action. [Search limits](bibliography/README.md). The transition box, low-load restriction and constants were chosen in analysis. [Rational check](checks/disturb.py), [receipt](experiments/disturb.txt). No priority or device claim.

## DRO1 · PROVED · Identification from two ordered tables

Use the stationary repeated experiment of PRS1. Each reference j has initial occupation probability r_j with r₀≤0.01 and r₁≥0.99. Conditional click probabilities at occupations zero and one are l=d and h=d+η with the same bounds as PRS1. After the first read the occupation jumps from zero to one with probability α and from one to zero with probability β, both unknown in [0,0.1]. Conditional on the initial occupation, the transition is independent of the first read error. The second read is fresh. All parameters are common across the two reference types. The pair costs two reads, with no intervening decision. The signal still costs one. This is an occupation model, not a derivation of coherent quantum back-action.

For first and second bits Y,Z the conditional laws given the initial state are products with success pairs (l,u),(h,v), where u=l+ηα, v=h−ηβ. Write D=v−u≥0.72. Each reference law is a mixture of these products. In the coordinates (E Y,E Z,E YZ) the two measured tables determine a line. Along its affine extension parameterized by mixture fraction r, the covariance is r(1−r)ηD. Hence its only product points are the two conditional laws. Order them by first mean and read off l,h,u,v, then r_j,α,β. Explicitly, parametrize by the first mean. The second and joint means are affine functions of that mean and independence is a quadratic with leading coefficient D/η≥0.8 and root spacing η≥0.9. The first means differ by at least 0.882. The inverse is smooth locally with uniform bounds on feasible tables by these gaps. The transition and the first-read error need not have the same probability.

A valid diagonal quantum instrument realizes the model on a two-state level. For read value y and initial and final occupations k,j use Kraus operators sqrt(P(y|k)P(j|k)) |j〉〈k| with k,j summed within each reported outcome. Their adjoint products sum to identity over all indices. The instrument discards occupation coherence and permits reservoir exchange. This realization does not specify microscopic reservoir dynamics.

## DRO2 · PROVED · Efficient cost with unknown disturbance

Use coordinates ξ=(l,h,x,r₀,r₁,u,v), with x=(h−l)z and the disk target z. For a signal with ideal probability c+bᵀz the observed probability has column t=(1−c,c,b) in the first four coordinates. Write G for the target derivative in those coordinates. The last two columns of G are I₂/η. All four other nuisance derivatives vanish. Assume two independent signal slopes, repeatability, private classical feedback and the common calibrated signal transfer of CAD1.

At the design point define the frozen functions

    W_l=(Y−l)(v−Z)/D,        W_h=(Y−h)(Z−u)/D.

Both have mean zero conditional on either initial occupation. For any desired two-vector coefficients L,H of dl,dh, assign to reference types 0 and 1 respectively the centered vector functions

    T₀=[r₁ L W_l − (1−r₁) H W_h]/(r₁−r₀),
    T₁=[−r₀ L W_l + (1−r₀) H W_h]/(r₁−r₀).

Their summed frozen expectation derivative is L dl+H dh. Indeed taking the indicated combinations of tables isolates the two conditional products. Mixture-weight derivatives vanish by conditional centering. On the lower product W_l differentiates to dl and on the upper product W_h differentiates to dh. Across both tables these are the unique centered functions for that derivative: the six table coordinates and the six reference parameters are locally related by a smooth inverse from DRO1. This argument uses ordered outcomes.

Define the local root cost as the infimum of

    Σ_signal σ_i ||a_i|| + √2 (||T₀||₂ + ||T₁||₂)

over finite lists, where σ_i is signal bit standard deviation and the pair norms use the respective probability laws and Euclidean vector norm. Impose

    Σ_signal a_i t_iᵀ + [L,H,0,0] = G.

With C the supremum of this cost over feasible parameters, the adaptive minimax squared disk risk satisfies lim N R_N=C².

### Proof

At an interior point consider the norm on full derivative matrices obtained by representing a matrix as a sum of frozen expectation derivatives of centered vector functions, charging each function its RMS norm times the square root of its trial cost. It is finite by the invertible reference tables and two spanning signal slopes. It is positive definite by bounded scores at the fixed interior point. Combining repeated labels by the triangle inequality cannot increase cost. For the target this is exactly the formula above: a centered binary function is a vector times its centered bit, and the remaining derivative uniquely determines the two pair functions.

A supporting matrix at the target derivative pairs with it to the norm. On each action its product with the likelihood score has RMS norm at most the square root of trial cost, by testing the dual inequality on that centered product itself. The localized prior proof in [CAD1](../phase-730-calibrated-design-order/FINAL-MEMO.md) now applies in eight real coordinates. In detail, a cube of half-side N^(−1/4) at a fixed interior point fits eventually, its score covariance is 10√N times identity, and projected conditional data scores add orthogonally with total second moment at most N(1+o(1)). Uniformity follows from bounded signal columns with a common interior probability floor and two smooth positive pair tables. Integration by parts pairs the target's average derivative with the supporting matrix. Squared Cauchy–Schwarz gives the squared norm lower bound after scaling risk by N.

Boundary points also contribute to this lower bound. Move along a segment of length fraction s toward a fixed interior point in ξ. The domain is convex since all constraints on u,v are linear in l,h and ||x||≤h−l. Each conditional table atom is a product of three probabilities including mixture weight, so the new table probabilities dominate (1−s)³ times the old ones. Signal deviations dominate √(1−s) times the old. For bounded-cost near-minimizers at the moved point, ||L||+||H||=O(s^(−1/2)). To see this, condition T₀ on Y and the initial lower occupation, averaging Z. This gives r₁ L(Y−l)/(r₁−r₀) there. Its squared norm in expectation costs at least a fixed multiple of s||L||² since the lower product has weight ≥0.99 and the moved first Bernoulli variance is at least s times the interior variance. The upper occupation of T₁ gives the analogous H bound. Consequently transferring the same L,H back changes the frozen function values by at most O(√s) by the uniform denominator bounds. Probability domination bounds their old norms by their moved norms times (1−s)^(−3/2) plus O(√s). The signal columns are constant. Correct the O(s) change in G using two fixed independent slopes and the two reference coefficients. This proves the boundary cost is no larger than the interior supremum.

For attainment use order N^(2/3) pilot reads split among the two tables and two independent signals. As in PRS2, bounded sample moments and a nearest feasible net give fourth estimation moment O(N^(−4/3)) using DRO1 and linear inversion. At each pilot point choose near-optimal finite coefficients with fractions proportional to RMS norm times square root of cost, allowing positive slack. The finite-cover construction of PRS2 applies because the displayed pair functions vary smoothly with the design point and the matrix constraint admits a fixed bounded right inverse. Use costs one and two in rounding. On fresh data add the empirical mean of each frozen function to the pilot target, then project. The derivative constraint gives conditional bias O(||pilot error||²) with constants uniform for a fixed cover, and scaled conditional variance differs from the pilot design by O(||pilot error||) plus vanishing pilot and rounding terms. Sending the cover slack to zero proves the upper bound.

## DRO3 · PROVED · A paid gap with up to ten percent flips

Restrict the common signal action class to real nonnegative magnitudes of load q≤0.17 with the same mirror detunings as CAD2. The entire rested FSO2 command class satisfies this cap: c(t)≤1−exp(−t) from the filter equation, hence q≤∫c²≤−1/2+2/e−1/(2e²)<0.17 by 1/e<0.368 (exponential series through degree six). Keep two independent slopes.

For a unit correction of the gain derivative take L=−1,H=1. Let a,b,c,d denote upper bounds 0.001,0.09,0.091,0.154 on Bernoulli variances at l,h,u,v respectively, using u≤0.101 and v≥0.81. By conditional independence the second moments of W_l on the lower and upper products are bounded by a(1+c/D²) and (1+b)d/D². For W_h the bounds are (1+a)c/D² and b(1+d/D²). They are at most 0.00118, 0.324, 0.176, 0.117 in that order. Mixing and taking square roots gives RMS bounds 0.067 and 0.57 for W_l across references 0,1, and 0.42 and 0.345 for W_h. Thus the gain correction costs at most

    √2 (0.067+0.01·0.42+0.01·0.57+0.345)/0.98 < 0.63.

For each shifted signal the change in design column is (δ,−δ,0,0) where δ is the spectral mass removed from the sea. Correct by adding L=−Σ δ_i a_i and H=Σ δ_i a_i. All signal click probabilities are at most 0.171, where the Bernoulli standard deviation has derivative ≥0.87 throughout the range. By CAD2 the signal cost decrease is at least 0.87 η Σ δ_i ||a_i||. Since ||b_i||≤4δ_i, tracing the disk derivative constraint gives Σ δ_i ||a_i||≥1/(2η)≥1/2. Thus

    C₁₀ ≤ C₀ − (0.87·0.9−0.63)/2 = C₀ − 0.0765.

This is a conservative asymptotic scaled root-risk gap. The load cap differs from PRS3. Comparing the two numerical lower bounds cannot establish a benefit from disturbance.

## DRO4 · NO-GO · Outcome-dependent transitions

Allow arbitrary transition probabilities conditional on both the initial state and the reported first bit. Start at strict interior parameters with all conditional transition probabilities strictly inside (0,0.1) for flips. Perturb l slightly with η fixed. Preserve the first means by changing r_j=(m_j−l)/η. At the new weights solve the invertible two-by-two mixture system separately for every joint table cell to recover two perturbed conditional tables reproducing the old observations. They remain positive and normalized by continuity, with first means exactly the new l,h. For each initial state and first outcome, subtract the new l from the resulting second conditional click probability and divide by η. This recovers a valid occupation probability after transition since all original flip bounds had strict slack. For exactly two independent signal slopes adjust z as in PRS1 at an interior disk point. All laws then coincide for different targets, including under feedback. This obstruction is for the enlarged transition model and the specified two-signal menu.

## Next dependency

Test whether additional measured controls or a third read identify outcome-dependent back-action. The physical noise instrument, stability across trials and finite-sample design remain open.
