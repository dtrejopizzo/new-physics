# CLOSED · A sharp onset for radial calibration

## Record check

Reopen [1197-3](../phase-1197-contrast-hull-law/FINAL-MEMO.md). Use the [1194B](../phase-1194-adaptive-reference-law/FINAL-MEMO.md) polar score together with a binary posterior residual. A linear correction suffices to detect the onset. The [metadata screen](bibliography/) is not a priority audit. The [check](checks/threshold.py) tests one boundary-radius example.

## CPT1198A · PROVED · Statement

Use the 1197 ideal experiment with fixed 0<c<1, gain magnitudes in [c,c+2A/√N], A fixed positive, one unknown phase per block, m tending to infinity, arbitrary B with N=Bm, and independent flagged survival η>0. Paths are fixed independently of the private schedule. Let R_N be minimax squared disk risk. Put

    d=√(1−c²),   S(r)=√(1−c²r²)+1+r,
    F(r)=S(r)²/η + A²r²,   r₀=argmax over [0,1] F.

The maximum is unique and positive: in t=r², S² expands into an affine term and positive multiples of √t, √(1−c²t) and √(t−c²t²), giving strict concavity and infinite initial slope. Then

    η A² r₀ ≤ d S(r₀)  implies  lim N R_N = F(r₀)/c².
    η A² r₀ > d S(r₀)  implies  limsup N R_N < F(r₀)/c².

The benchmark F(r₀)/c² is the sharp cost when asymptotically negligible radial reference information is acquired in the least favorable local tests below. Above threshold an optimal receiver must acquire a nonvanishing amount of such information. This need not mean a literal fraction of designated pilot slots in a general instrument. The exact supercritical minimax value is open. The threshold is unique as A increases: the maximizing radius varies continuously and is nondecreasing by comparing the two objectives at different A, and S(r)/r strictly decreases.

## CPT1198B · PROVED · Orthogonal lower bounds

Set b=c+A/√N, δ=A/√N. Use a common gain v=b+δH for a fair sign H throughout the run, and one common unknown pilot angle θ. Independently localize signal radius s near cr for fixed 0<r<1 with a smooth squared bump supported strictly inside (0,c). Give signal angle φ and θ independent uniform priors. The target is x=(s/v)e with unit vector e at φ−θ and tangent f. This is a prior over valid targets and nuisance values. Allow arbitrary history-dependent single-copy measurements. Scores below are for the continuous parameters at the actual H.

Define g_N=d²/(ηN) times the expected sum of conditional pilot Fisher informations for v, holding θ fixed. The support is interior for large N. By the disk weighted trace bound in 1194B, each pilot satisfies

    (1−v²) I_vv + I_θθ/v² ≤ η.

Thus g_N≤1+o(1). Along any subsequence with limit g, the weighted score with columns √(1−s²)e, f/s, −f/v has second moment at most ηN(1−g)+o(N) after including the prior and divergence. Here and below the statement with g refers to the subsequence. Indeed signal and pilot scores add conditionally and radial pilot cost subtracts from angular capacity. Its pairing with estimation error by parts tends to E[(√(1−s²)+1+s/c)/c] for the fixed bump.

Now condition on the continuous parameters for the purpose of a proof statistic only. Write M_j for the posterior mean of H through shot j and Z=e(H−M_N). Then E||Z||²=1−E M_N². The projection of the error onto Z has inner product

    δ E[s(1−M_N²)]/(b²−δ²),

since the estimate is a function of data and 1/v=(b−δH)/(b²−δ²). This statistic is orthogonal to the likelihood part of the weighted score: both angle columns are tangent, while the signal radial score is independent of H at fixed continuous parameters and observed history. In fact the overlap with the prior and divergence term is O(1) for fixed bump, sufficient after scaling the score by √N. To avoid any small-norm exception one may orthogonalize the weighted score against Z: the subtracted term has bounded norm by Cauchy–Schwarz on that prior and divergence term alone, so its error pairing is o(1) for any sequence with bounded N times worst risk. Other sequences cannot lower the limiting bound.

The posterior is a martingale starting at zero. Signals give no update at fixed s,φ. On a pilot, the predicted law is the affine disk law at v'=b+δM_{j−1}. Bayes' rule gives the increment δ(1−M_{j−1}²) times the radial likelihood score at v'. For every fixed action its Fisher information there is at most (1+O(δ)) times that at v: the affine density w(1+v u) has |u|≤1 and denominator uniformly away from zero after dividing by w. Hence

    E M_N² ≤ δ²(1+O(δ)) E Σ_pilots I_vv
             = η A² g_N/d² + o(1).

Project onto the two orthogonal statistics and add their squared contributions. For the binary term use the minimum s in the bump. After shrinking the bump this gives the following lower bound on liminf N R_N for each r, with minimization covering all possible subsequential g:

    (1/c²) inf_{0≤g<1} { S(r)²/[η(1−g)]
                   + A²r² max(0,1−η A² g/d²) }.

More explicitly, before localization replace S by its bump average at s/c and r in the second term by the lower support endpoint divided by c. The blow-up at g=1 keeps minima away from that endpoint. Thus no limit of the policy itself is required. Take r approaching one from below if needed. This convex objective is minimized at zero under the first inequality in A by its right derivative. Independently of A, policies whose g_N tends to zero for every such bump attain no lower cost than the benchmark. Any fixed strict improvement requires g_N bounded away from zero for sufficiently close fixed interior bumps near r₀.

## CPT1198C · PROVED · Causal upper bound

Fix 0≤g<1 and a correction coefficient λ in [0,1], taking λ=0 when g=0. Use signal radial and tangent and pilot tangent fractions a,b₁,f proportional to √(1−c²r₀²), 1, r₀, summing to 1−g. Reserve g for pilot radial measurements. Use the preliminary estimates of 1197B with h=ceil(m^(3/4)) shots per preliminary coordinate. In each block randomly partition the remaining slots into the prescribed groups with bounded rounding. The nominal contrast for all estimators is b, the midpoint. Use independently normalized survivor means as in 1197B.

Let p be the unit pilot direction, u the preliminary signal direction and w the preliminary pilot direction. Form Y from the two signal means divided by b as before. Let T and P be the pilot tangent and radial means along iw and w. Use

    Z=w[1+iT/b−λ(P/b−1)]/C,
    C=E_nominal[cos α+sin²α−λ(cos²α−cos α)],   α=arg(p/w).

Omit P when λ=0. The nominal expectation uses a uniformly rotated preliminary frame and the known midpoint, so it is independent of p by rotational symmetry. Reflection cancels the imaginary component, and C=1+O(1/h) by the preliminary direction bounds. Report the projection of the average of Y conjugate(Z) across blocks.

Here are uniform error details for arbitrary deterministic slot contrasts. Conditional on the preliminary record, every group has mean contrast averaged over the same remaining population b+z, |z|≤δ. Survivor positions are exchangeable, and division by the nonempty probability preserves these means exactly. For products of distinct group means the difference from the product of the population means is O(δ²): two positions are distinct and the population covariance of the slot gains is bounded by δ². This also follows by conditioning on nonempty groups, whose count events are independent. Therefore E Y=(1+z/b)xp. For Z the nominal conditional mean at z=0 differs from p by O(1/h+|w−p|²), in root mean square O(1/h). Changing the preliminary pilot law from nominal to actual changes its expectation by O(δ/√h): the preliminary likelihood ratio has chi-square divergence at most exp(O(hδ²))−1=O(hδ²) by 1197C and h=o(N). The coefficient of z/b in the conditional mean of Z is w(i sin α−λ cos α)/C, differing from −λp in mean norm by O(1/√h). Consequently the block product bias is

    (1−λ)(z/b)x + O(δ/√h+δ²).

The z=0 nominal cancellation here is exact, essential when the number of blocks grows arbitrarily fast.

For variance, conditional on allocation and preliminary data, the final batches are independent. A batch of size n proportional to m with varying means within O(δ) of its nominal mean t has variance (1−t²)/(ηn)+o(1/m): condition on the binomial count and use the uniform-subset variance formula of 1196B. Conditional product means fluctuate by O(δ) from assignment and by O(1/h) in root mean square from nominal pilot orientation. To control this term even for one block, the assignment variance is O(δ²/m) by sampling without replacement and bounded product derivatives. After averaging assignment, the orientation-dependent perturbation has root mean square O(δ/√h+δ²) after removing its deterministic first-order part above. Thus these fluctuations contribute o(1/m). The squared signal tangent projection averages o(1) uniformly even at x=0, by the preliminary signal error. The independent product variance identity of 1197B now gives the following bound for limsup N times risk at radius r, uniformly over r:

    (1/c²) { [(1−c²r²)/a + 1/b₁ + r²/f + r²λ²d²/g]/η
              + r²(1−λ)² A² }.

The zero-over-zero term at g=λ=0 means zero. The variance terms use independent blocks and the bias terms use the worst aligned block biases. This proof uses known survival and ideal quadratures, not the finite thermal controller.

## CPT1198D · PROVED · Matching and strict improvement

For g=0 the bracket is affine in r², tangent to F as a function of r² at r₀² (differentiate S²). Thus its maximum is F(r₀), since the derivative is zero at an interior maximum and nonnegative at the right endpoint. Together with B this proves the first assertion.

For the second assertion use λ=ηgA²/(d²+ηgA²). At a chosen design radius r replace r₀ in the three proportions by r. The optimized bracket at that radius is

    H_g(r)= S(r)²/[η(1−g)] + r² A²d²/(d²+ηgA²).

For each fixed g choose the positive maximizer of H_g as the design radius. The same tangent argument gives a uniform upper bound max H_g. Its derivative at g=0 from the right is S(r₀)²/η−r₀²ηA⁴/d²: the maximizing radii converge to r₀ by compactness and uniqueness, so sandwich the difference quotients at those radii and at r₀. This derivative is strictly negative precisely in the second case. Thus a sufficiently small positive g beats the benchmark. No optimality of linear shrinkage above threshold is inferred.

## Example and next decision

At c=3/5, η=1 the maximum is always at r=1 and the transition is A²=56/25. The exact normalized limit N R_N/4 there is 7. For A²=4 the [rational example](experiments/threshold.txt) gives an upper bound 225/29 with g=22/225. Determine whether nonlinear adaptation to the posterior can sharpen the supercritical bound. Hardware, priority and all four program gates remain open.
