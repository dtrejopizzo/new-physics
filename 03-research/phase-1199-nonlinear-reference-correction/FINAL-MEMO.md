# CLOSED · Pooled radial correction and a fixed-information optimum

## Record check

Reopen [1198-2](../phase-1198-critical-pilot-threshold/FINAL-MEMO.md) with a pooled statistic. Keep its critical model, notation c,d,η,A,N=Bm and arbitrary exogenous slot paths, m tending to infinity. The [screen](bibliography/) is preliminary. The [rational check](checks/nonlinear.py) certifies an example, without numerical integration. The fixed-information converse was added after deriving the estimator.

## NRC1199A · PROVED · Scalar transfer

Fix 0<g<1, k=ηgA²/d². For a bounded continuous real rule ψ set

    Mψ = max_{|t|≤1} E[(ψ(√k t+Z)−t)²],     Z standard normal.

The unrestricted minimax risk satisfies

    limsup N R_N ≤ max_{0≤r≤1} [S(r)²/(η(1−g)) + r² A² Mψ]/c²,     (1)

where S(r)=√(1−c²r²)+1+r. This is an achievable inequality. It does not assert equivalence of arbitrary sequential experiments to a Gaussian observation.

Use the preliminary and batch schedule of 1198C with the radial fraction g. Use the three other fractions a,b₁,f proportional to √(1−c²r₀²),1,r₀ with sum 1−g, where r₀ maximizes (1). It is positive. Use the nominal midpoint b=c+A/√N and the unbiased survivor means of 1197B. Within block j retain the **unprojected** product X_j=Y conjugate(Z₀) of 1198C with correction coefficient zero, including its nominal orientation normalizer. Separately keep the radial pilot mean P_j along the preliminary reference direction w. Define C₀=E_nom cos α for its angular error. It is known from the randomized preliminary design and independent of the true phase. Put

    X̄=average X_j,   V=√(ηgN)/d · (average P_j−b C₀).

Report the disk projection of X̄ [1−A ψ(V)/(b√N)]. This uses only classical summaries after the last shot.

### Joint limit

Let z_j be the mean contrast deviation from b on the post-preliminary slots in block j and t_N=√N average(z_j)/A. Along any subsequence one can pass to limits x and t of the targets and t_N. In the following centering formulas x denotes the actual target at each N. By 1198C,

    E X_j = x(1+z_j/b)+o(N^(−1/2)),
    E P_j = b C₀+z_j+o(N^(−1/2)).

For the second formula condition on the preliminary orientation. The change in E cos α from nominal is O(1/h) times O(√(h/N)) by the preliminary likelihood comparison of 1198C, with h=ceil(m^(3/4)). This centering is essential for unrestricted B.

For the scaled centered averages we need a Gaussian limit only for the radial component. The radial component before rescaling has variance d²/(ηg), independent in the limit of the product noise. The latter has total variance

    [(1−c²r²)/a + 1/b₁ + r²/f]/(ηc²),   r=|lim x|.

Here are details justifying the array limit. Condition on all independent preliminary batches, assignments and survival masks. The product of the two final complex estimates expands around their conditional means into a constant, two linear terms and a product of independent centered noises. The last term has second moment O(m^(−2)) by the binomial inverse-count bounds of 1196B. For either statistic the variance of its conditional mean is o(1/m). Indeed conditional survivor positions give contrast-average variance O(1/(Nm)) by finite population sampling, plus exponentially small empty-count terms. After averaging those positions, the orientation terms have variance O(h^(−2)+1/(Nh)+1/N²) by 1198C and the same cosine bound above. Thus the centered omitted terms vanish in scaled mean square by block independence.

In the remaining linear terms, groups with count below half the expected count can be dropped in scaled mean square: each block contributes at most a constant times exp(−Ω(m)) before scaling, with zero conditional mean. Each remaining individual centered bit has coefficient O(√N/(Bm))=O(1/√N). The radial bits occur only in V. Conditional variance sums converge in mean to the stated traces by replacing counts divided by m by their limiting fractions times η, and reference directions by the true directions, all with vanishing mean error uniformly per block. The squared signal tangent tends to zero as in 1198C. For a nonzero limiting x the signal axes after reference rotation converge to the target direction. At x tending to zero the orientation need not converge. In that case, if the conditional covariance fluctuates, one must still justify independence: the conditional characteristic function of the radial component converges in mean to the same deterministic Gaussian characteristic function, and the other conditional characteristic function is bounded by one. Thus even a mixture limit for the product component suffices. The Gaussian approximation here follows by expanding each centered conditional characteristic function to second order, with summed cubic errors bounded by the largest coefficient times a bounded sum of squares. Equivalently, conditional on the design the radial and product linear terms use disjoint bits. Their mixed expectations against bounded continuous ψ vanish by conditional centering of the product term. No unconditional Gaussian assertion about the product is needed.

Consequently V converges to √k t+Z. Bounded continuity gives convergence of the correction risk. For the mixed expectation one can replace V by its radial linear approximation plus its deterministic mean by tightness and mean-square convergence, then use Cauchy–Schwarz and conditional centering. Replacing X̄ by x in the small correction costs o(1) in scaled mean square. This yields the variance above plus r² A² Mψ/c² as a uniform upper bound by subsequence compactness. The resulting bracket is the affine tangent in r² of (1) at r₀². Its maximum equals the right side of (1) by concavity and the endpoint derivative condition, as in 1198D.

## NRC1199B · PROVED · Strict improvement throughout the upper regime

Clip the scalar linear rule √k V/(1+k) to [−1,1]. It strictly decreases risk for every t in the closed interval because both Gaussian tails have positive probability. Continuity and compactness make the improvement uniform. Hence Mψ<1/(1+k). The optimized linear envelope in 1198D has an interior minimizing g above its onset: its right derivative at zero is negative and it diverges at one. At this g the maximum in (1) strictly decreases, since the new maximizing radius is positive. This beats the best linear certificate of 1198D without claiming a lower bound on every conceivable linear protocol.

## NRC1199C · PROVED · Exact value at fixed radial information for 0<k≤5/8

Require that under every localized binary prior of 1198B the **predictable** sum of pilot radial Fisher informations, multiplied by d²/(ηN), tends in probability to g, the same fixed number for all such priors. This restricts the fluctuations of the information investment as well as its mean. The construction in A satisfies it: preliminary shots are negligible, radial pilot axes align in mean square, and tangent pilot axes contribute vanishing radial information per slot. On a surviving pilot at angle α to the reference the radial information is cos²α/(1−v²cos²α). The lost branch contributes zero.

In this class (1) is exact with ψ(y)=tanh(√k y). First, this is the scalar minimax rule in the stated range. It is the posterior mean for equiprobable endpoints. To check the worst case let T=tanh(k t+√k Z). Half the derivative of risk in t is

    t E[1−k+kT²] − E[T(1−k+kT²)].

For t≥0 the second expectation is at most kt times the maximum of (1−u²)(1−k+3ku²) on |u|≤1 by oddness and differentiation. For k≤1/2 the maximum is ≤1, since the expression is affine in k and the endpoints k=0,1/2 satisfy it. For 1/2≤k≤5/8 it is (2k+1)²/(12k)≤7/10 by convexity and endpoint evaluation. Gaussian integration by parts gives E[ZT]=√k E[1−T²], so E T²≥k(1−E T²)²≥0 and in this latter range E T²≥1/5 by contradiction. The derivative is thus nonnegative in both ranges. Symmetry places the maximum at the endpoints, establishing scalar optimality.

For the converse condition on the continuous prior coordinates as in 1198B. At the true sign H let S_i be the radial pilot score, zero on signals. Scores are uniformly bounded since c<1. With δ=A/√N the log likelihood ratio of the true sign to its opposite is

    2Hδ Σ S_i + 2δ² Σ S_i² + O(Nδ³).

This follows by taking minus the logarithm of 1−2Hδ S_i in the affine model. The second sum after multiplication by δ² converges to k since the centered square martingale has variance O(N) before scaling. The first term converges to a centered normal of variance 4k. Indeed for each sign and fixed Fourier argument, the product of conditional characteristic functions of the scaled score increments tends in probability to exp(−2k times the squared argument) by the bounded Taylor remainder and predictable variance assumption. Dividing the exponential of the partial sum by the corresponding product gives a mean-one complex martingale uniformly bounded for large N since each factor has modulus at least 1−O(1/N). This proves convergence of the unconditional characteristic functions under each sign, including the continuous prior draws.

Therefore the residual sign variance in 1198B tends to the endpoint Gaussian Bayes risk Mψ by bounded continuity of the squared posterior mean. The expected information fraction tends to g by boundedness. Apply the two orthogonal projections of 1198B with this residual instead of the linear martingale inequality. Localizing gives S(r)²/[η(1−g)] plus r²A²Mψ, all divided by c². Maximizing proves equality. Policies with random limiting investment remain outside this converse.

## Example and next decision

For c=3/5, η=1, A=2, g=22/225, k=11/18 the maximum remains at r=1. For a rational upper bound on scalar endpoint Bayes risk, regress the sign on Y=√k H+Z and Y³. The second, fourth and sixth moments are 1+k, 3+6k+k² and 15+45k+15k²+k³ by Gaussian expansion. Orthogonalizing the cubic against Y reduces linear risk by the squared covariance with H divided by its variance. The [receipt](experiments/nonlinear.txt) bounds the normalized N R_N/4 constant by 4608925/598328, strictly below 225/29. This uses cubic regression only to bound the endpoint Bayes risk, not as a uniform estimator.

Next test whether outcome-dependent radial stopping improves upon deterministic information. Actual detector constraints, priority and the joint program remain open.
