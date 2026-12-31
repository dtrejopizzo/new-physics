# A unique memory transmission crossover
## Record check
[Design](DESIGN.md), [search](bibliography/), [intrinsic risk and moment bounds](../phase-2032-intrinsic-risk/LAW.md), [capture model](../phase-2027-calibrated-clocks/LAW.md). The bracket, direct allocation and linear correction were selected after analysis. Priority open.

## MC2033A · PROVED · Physical channel and risk
Retain IR2032A including the stationary box, |θ|≤0.8, N=100000 and squared phase loss. Compare always-direct totals with always-stored captures. Allow both to select signs and off trials adaptively, using private randomness. After capture, independently mix each stored annihilator a with a fresh vacuum mode c as √λ a+√(1−λ)c, completing by the orthogonal second row. Here λ is known probability transmission, additional to the capture efficiency. Equal mixing commutes with rotating the two system modes if one rotates the vacuum inputs too. In the bright/dark basis each occupied input independently survives with probability λ by the one-particle rotation. Thus the product occupations have means λ(b+V+τU), λb, or both λb on off trials. The output is diagonal in the known basis since tracing the lost modes kills the cross terms. Eigenbit simulation as in CC2027A covers subsequent joint readout with classical setting control. No coherent superposition of settings, bypass or access to lost particles is allowed.

Write M(λ) and D₀ for the two minimax risks. The direct experiment is independent of λ. This is a conditional physical model with equal total transmissions even at staggered clocks, for instance by deliberately attenuating the better path. It omits thermal injection and phase drift.

## MC2033B · PROVED · Continuity and least favorable priors
Project reports to the compact phase interval. Pure policies are finite trees of settings and compact terminal reports. Their risks are continuous jointly in policy, parameter and transmission by the finite product formula. Mixed policies are distributions over these trees. A finite grid in parameters approximates worst risks uniformly by uniform continuity. On each grid the attainable mixed risk vectors form a compact convex hull. Separating that hull from the open orthant strictly below its minimax value gives nonnegative weights summing to one after normalization, hence a prior attaining the grid value. Taking a weakly convergent subsequence of grid priors on the compact box gives a prior attaining the full value: each fixed policy's integral passes to the limit and is at least the limiting grid value. The reverse bound follows by averaging. Mixed optimal policies exist by compactness of probability measures on a compact metric space and lower semicontinuity of worst risk. Uniform continuity also passes through infimum and supremum, so M is continuous. It is positive by considering two distinct phases with common positive probability of all-zero records uniformly over policies. At λ=0 it is 0.64 by the two endpoints and the zero report.

## MC2033C · PROVED · Strict ordering under thinning
Fix λ₂>λ₁≥0 and use a least favorable prior at λ₂. Its phase variance is positive by B. For any such prior, one bright setting at λ₂ improves strictly over the prior mean. Indeed for μ=Eθ the covariance of θ with U−y(μ)V/R is
    E[(θ−μ)V(y(θ)−y(μ))]/R > 0
by IR2032A. To cancel b in the observed means one can use dark as well as bright bits: if both sign records had constant posterior mean, θ would have zero covariance with both bright-minus-dark differences and hence with this linear combination. Thus at least one setting has a varying posterior mean.

Simulate each low-transmission observation by independently thinning each high-transmission bit with retention λ₁/λ₂. With feedback, changing an earlier simulated outcome may change later settings. We therefore condition one step at a time.

Use backward induction. For a fixed prior and remaining horizon let the optimal Bayes value at each transmission be defined by minimizing over the next setting and averaging the continuation value. At horizon zero it is prior variance. At horizon one, choose a low-transmission optimal action. Its posterior mean varies for λ₁>0 by the strict one-shot gain. On the low all-zero outcome every raw outcome has positive conditional probability under thinning, so the raw posterior mean cannot be determined by the thinned record unless constant. Conditional variance decomposition gives strict improvement. For λ₁=0 use the high one-shot gain directly. For horizon greater than one simulate just the first low action and outcome by thinning. Each positive-probability posterior still has positive phase variance because every possible low cell has strictly positive likelihood everywhere (at zero only the empty cell occurs). Apply strict induction to the remaining trials conditional on that thinned outcome, ignoring the raw first bits. This proves strict Bayes improvement. Evaluating at the high least favorable prior proves M(λ₂)<M(λ₁).

## MC2033D · PROVED · High transmission
At λ=0.99 use the estimator in IR2032C unchanged. For analysis divide both empirical means by λ, which cancels in their ratio. Replace W(x) throughout its variance bounds by x(1/λ−x), the rescaled thinned variance. The covariance sign persists because 1/λ−2(b+V)>0. Individual summand bounds grow by 1/λ. The caps for L and B respectively are now
    variance 0.0077, 0.000082 and summand 0.00071, 0.000061.
Use |L|≤0.66, |B|≤0.07 on the good event and |B|<7 globally. Both tail exponents exceed 27. With these substitutions the moment and whole-cell proof IR2032D–H gives M(0.99)<0.006887, below D₀>0.006894. The same ratio rule needs no knowledge of λ for this guarantee.

## MC2033E · PROVED · Paid direct calibration
Allocate n=96000 balanced signal shots and m=4000 off shots. Denote the total by K. Estimate U by mean τK on signals and V by signal mean K minus off mean K. The latter removes 2b. Return the projected 1.004 R Uhat/Vhat for positive denominator and zero otherwise. Use L,B as in IR2032C with these new estimates. Set v=0.174, b₁=0.054, W(x)=x(1−x),
    j=[W(b₁+v)+W(b₁)]/(nv²),
    B₂=j+2W(b₁)/(mv²), L₂=R²j+w²B₂.
These are variance caps by the same monotonicity and covariance sign as IR2032C since the dark variance cancels from the sign covariance. Expand totals into their two independent latent bits. The absolute term bounds are m_B=1/(mv), m_L=max((R+w)/(nv),w m_B). Use the fourth moment recursion of IR2032D. On G={|B|≤0.24} the inverse-square remainder coefficient is at most 5 since (3+2B)/(1+B)² decreases there. Globally |B|<13. With T=10^(−11) bounding the tail by Bernstein,
    E_G e² ≤ L₂+2(m_B L₂+13√(L₄T))+5√(L₄B₄)=J.
This follows by restoring the signed mixed third moment as in IR2032E. The uniform deterministic bias bound β for |1.004 y−θ| is below 0.001409 by H. Projection and the triangle inequality in mean square give
    D₀ ≤ (1.004√J+β)²+3T < 0.011100.
The initial uncorrected bound using bias 0.0045 gave only 0.011668.

## MC2033F · PROVED · Low transmission converse
On the IR2032B path only the bright mean varies. Write p=0.054+0.9·0.214922 and s=0.9·0.019050. At λ=0.53 the per-shot information is at most λ²s²/W(λ(p−s|θ|)). This holds for adaptive schedules by conditional score orthogonality. Since 1/W(x)=1/x+1/(1−x) is convex, the same prior chord and integration by parts give
    M(0.53) ≥ 1/{Nλ²s²[0.7/W(λp)+0.3/W(λ(p−sw))]+π²/w²} > 0.011239.
Thus losses can reverse the minimax ordering even with optimized stored settings.

## MC2033G · PROVED · Single crossing
B–F give a unique λ* in (0.53,0.99) with M(λ*)=D₀. Above it storage wins, below it direct counting wins. For exponential transmission exp(−t/τ) with fixed holding duration t this translates to a unique threshold in t/τ between −log(0.99) and −log(0.53). This is not a measured lifetime or a sharp numerical threshold. A hybrid with costless bypass can always choose direct counting and cannot exhibit this strict reversal against direct. Unequal losses, other clocks and physical control bandwidth remain open.

## MC2033H · NUMERICAL · Arithmetic
[Code](checks/control.py), [output](experiments/control.txt). The inherited coefficient bounds are from IR2032H. The high-transmission bound uses its 800 cells. For the direct bias, each of 8000 cells brackets y by monotonicity, alternating sine sums of degrees seven and nine and cosine sums of degrees six and eight with outward k bounds. Endpoints of the resulting rectangle bound the linear difference. The exploratory low-end floors use the worst endpoint before applying the sharper chord. Rational arithmetic and outward integer roots only.
