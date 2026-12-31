# CLOSED · Adaptive calibration strictly improves the fixed-information frontier

## Record check

Reopen [1199-2](../phase-1199-nonlinear-reference-correction/FINAL-MEMO.md) and [1198-1](../phase-1198-critical-pilot-threshold/FINAL-MEMO.md). Keep their critical contrast interval, exogenous paths, arbitrary block resets with m→∞, independent erasures and per-shot classical history. Extend the converse beyond endpoint priors before comparing an early stopping policy. [Screen](bibliography/) incomplete. [Checks](checks/) illustrate one tail bound.

## ACS1200A · PROVED · Exact benchmark at every fixed radial information level

Use c in (0,1), d=√(1−c²), A>0, b=c+A/√N, δ=A/√N, survival η>0. Gains have magnitudes in [b−δ,b+δ]. Let S(r)=√(1−c²r²)+1+r. Compare worst risks in units Nc² times squared complex error. For g in [0,1) define

    k=ηgA²/d²,
    M(k)=inf_ψ max_{|t|≤1} E[(ψ(√k t+Z)−t)²],   Z standard normal,
    J(g)=max_{0≤r≤1} { S(r)²/[η(1−g)] + r² A² M(k) }.

Here a fixed-information sequence means the predictable sum of pilot radial Fisher information multiplied by d²/(ηN) converges in probability to the same constant g under every fixed localized continuous prior of 1198B at the two endpoint signs. These priors have signal radius s inside (0,c), independent uniform angles and constant gain v=b±δ. The condition concerns actual information, not simply predetermined pilot counts. The sharp asymptotic cost in this class is J(g). For g=1 the continuous score lower bound diverges.

### Scalar decision problem

Clip outputs to [−1,1]. For a prior π on this interval the posterior mean is the ratio of the integrals of t and 1 weighted by exp(√k yt−kt²/2) against π. It is bounded and continuous. A maximizing prior for Bayes risk exists: probability laws on the compact interval are weakly compact and Bayes risk is the infimum of continuous affine prior risks (the risk of every bounded rule is continuous by Gaussian translation). Its posterior mean ψ is minimax. Indeed mix the prior with mass ε at any t. The perturbed posterior mean ψ_ε converges pointwise to ψ. The new Bayes risk is at least (1−ε) times the old Bayes risk plus ε times the risk of ψ_ε at t. Maximality and dominated convergence give the claim. M(k) is continuous by uniform total variation continuity of the translated normals on bounded k intervals. At positive k the posterior mean tends to the upper support endpoint u as y→+∞: compare mass below u−ε with the positive mass above u−ε/2 using the exponential weights. This needs no assumption that u=1.

### Lower bound

Extend 1199C to any fixed prior π on H in [−1,1] with v=b+δH, independent of the continuous prior. The same predictable convergence holds under every H, including zero. Indeed on the same data path the radial information sums after normalization differ by O(δ) uniformly since pilot probabilities are affine and v stays away from one. Likelihood ratios between two fixed H values have second moment bounded by exp(O(Nδ²)) by the bounded per-shot score and iteration. Thus Cauchy–Schwarz transfers convergence from an endpoint uniformly. The signal experiment at fixed s and angles has no H dependence.

Under H=0, write T_N=δ times the summed pilot radial score at b. Its conditional variance sum tends to k. It converges to a centered normal of variance k by the bounded-increment characteristic function proof of 1199C (degenerate at zero). The log likelihood ratio for H=t against zero is

    t T_N − t² k/2 + o_P(1)

uniformly over |t|≤1. Expand log(1+tδ score) with summed remainder O(Nδ³) and replace squared scores by their conditional means via the bounded square martingale. Under the mixture the expected posterior variance of H given data and the continuous parameters therefore tends to the Gaussian Bayes risk. Explicitly under zero, integrate likelihoods against 1,t,t² times π to obtain L₀,L₁,L₂. The desired expectation is E₀[L₂−L₁²/L₀]. The integrand converges in distribution by the expansion and is dominated by L₀ with uniformly bounded second moment. Its limit is the same integral for the Gaussian shift, including k=0.

Use the orthogonal projection proof of 1198B with the residual e(H−E[H|data,s,angles]) and its continuous score. The only change in the target pairing is the expansion 1/v=1/b−δH/b²+O(δ²), uniform in H. Thus the residual pairing is δ/b² times the expected product of s and the conditional variance, up to O(δ²). Localizing the bump around cr gives the radial term r² A² times Gaussian Bayes risk in the stated units. The continuous term is S(r)²/[η(1−g)] since bounded predictable fractions converge also in mean. The radial signal score is independent of H at fixed data and continuous parameters, and both angle columns are orthogonal to e as before. Choose the maximizing scalar prior, then maximize over r by continuity. This gives J(g).

For g>0 the bounded continuous minimax rule above is available in 1199A and the attaining design has the required information convergence by 1199C. For g=0 use 1198C with no radial batch and the midpoint rule, M(0)=1. This completes the benchmark.

## ACS1200B · PROVED · Strict separation by a single stopping decision

Assume the strict supercritical condition ηA²r₀>d S(r₀) of 1198A, where r₀ maximizes J(0)'s inner objective. There is a causal sequence with

    limsup Nc² · worst risk < min_{0≤g<1} J(g).

Indeed J is continuous and diverges at one. The linear rule gives M(k)≤1/(1+k), and 1198D gives a strict improvement over J(0) for small positive g under the displayed condition. Choose an interior minimizer g. Let a,b₁,f be the positive signal radial, signal tangent and pilot tangent fractions summing to 1−g in the attaining design of 1199A. Write

    V(r)=[(1−c²r²)/a+1/b₁+r²/f]/η ≥ 1/(η b₁).

### Two stages

Divide the chronological run into equal halves up to rounding. If a block is bisected treat its halves as separate blocks, with independent preliminary estimates. For odd B the cut is at the midpoint of one block, so all lengths still diverge. Use segment-length weighted averages within each stage and the preliminary costs of 1199A. The same proof applies: sums of squared length weights divided by segment lengths equal the reciprocal stage length, and all uniform remainder bounds use the shortest segment length.

In stage one use the fixed design. Form its standardized radial statistic Y₁ using the stage size in place of N in the prefactor, but keeping the original midpoint b. If Y₁ exceeds a fixed threshold T, omit the final radial batch in stage two and renormalize the other three fractions by dividing by 1−g. Otherwise continue unchanged and obtain Y₂. Always average the two uncorrected complex estimates with equal weights. Apply the 1199A correction with scalar report u on stopping and ψ((Y₁+Y₂)/√2) otherwise. The threshold is chosen before data collection. The preliminary radial orientation measurements remain paid even when stopping.

For any subsequence pass to limits r and t₁,t₂ of the target modulus and the stage-average contrast deviations in units δ (excluding preliminary slots). The two stage statistics in the continuing design converge to independent unit normals with means √(k/2)t_i. The stage-average target deviation is t=(t₁+t₂)/2. Crucially the second stage has the same first-order midpoint bias on either branch because the assignment is uniform across all remaining slots. The private allocations can be coupled to independent potential second-stage experiments for the two branches given the fixed path. The threshold has zero boundary probability. The mixed moment argument of 1199A applies to the indicator as well: condition on the preliminary data, masks and assignment, use independence of the radial and remaining linear bits, and remove the negligible centering errors by truncation around T. The scaled remaining noises have uniformly bounded fourth moments by the batch estimates in 1199A and 1197B. Their conditional total variances converge in mean to the same deterministic trace at the given r even when orientation at zero is random. Thus choosing the branch by Y₁ does not bias the first-stage noise.

In units Nc² the resulting preprojection limiting risk relative to continuing on both stages has change

    −Pr(Y₁>T) g V(r)/2
    + r² A² E[1_{Y₁>T} ((u−t)²−(ψ((Y₁+Y₂)/√2)−t)²)].

The first term comes from scaling all remaining variances by 1−g on the second half. The comparison uses the unprojected risk of the continued rule, which is bounded by J(g) for every limiting path. Projection only decreases the stopped risk.

### Uniform tail control

The absolute scalar difference in the expectation is at most 4|u−ψ|. Given Y₁=y>T, the expectation of that absolute difference tends uniformly to zero as T increases, since the second mean lies in a compact interval and ψ has the stated limit. Choose finite T so that after multiplication by A² the conditional cost is below g/(4η b₁). Then the gain is at least g Pr(Z>T+√(k/2))/(4η b₁)>0 uniformly. This includes adversarial changes between stages. Compactness of the subsequence parameters proves the strict worst-risk separation. The proof does not quantify the best stopping time or imply a practically large improvement.

## ACS1200C · PROVED · A conservative example

For the particular 1199 example c=3/5, η=1, A=2, g=22/225 and k=11/18, the minimax scalar rule is tanh(√k y) and u=1. At Y₁>8 the conditional scalar penalty in the above units is at most 8A² exp(−2√(k/2)·8+2k), using 1−tanh z≤2 exp(−2z) and the Gaussian exponential moment. The saving is at least g/[2(1−g)]. The [exact check](checks/stop.py) lower bounds the exponential denominator by a Taylor sum and verifies conditional margin above 0.03. Integrating the unit normal density on [8,9] with mean of magnitude below one gives probability above 3^(−51). The [receipt](experiments/stop.txt) is therefore a very small positive bound on improvement in N R/4 against this particular J(g). This g need not minimize J. The general result in B is existential.

## Next decision · OPEN

Determine the unrestricted adaptive value or a quantitatively meaningful stopping gain under finite detector constraints. The separation compares limiting information classes under ideal state-level attenuation. It does not establish the four-pillar goal, a device advantage or priority.
