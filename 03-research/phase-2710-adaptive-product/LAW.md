# Adaptive acquisition and the product of two score walks
## Record check
[Sources](bibliography/), [FE2709F](../phase-2709-feedback-envelope/LAW.md), [hidden axis](../phase-2702-private-bases/LAW.md), [joint tag](../phase-2707-tag-asymmetry/LAW.md). Replace list domination by the actual sequential likelihood. The exact recursion below also applies at fixed radius. The strict comparison is a small-radius result for a specified channel.

## AP2710A · CONDITIONAL · Experiment
Use the ideal one-click comparison of TA2707B, not its finite taper perturbation. Both pilot and unknown disk radii are bounded by b, with radius-b pilots, unknown fixed common orientation, exact controls, no dark counts and no drift. Draw a fresh private passive encoding per use and average as in PR2702. The hidden axes are exogenous. For a lower bound choose iid isotropic axes, which produce the same averaged record even conditional on the chosen encoding. For achievability ignore the encoding labels after inversion. The ideal port measurement in any planar direction is available by phase switching. The joint availability tag is simulable by TA2707B.

In complex coordinates the pilot and target are b exp(iα) and r exp(iβ), 0≤r≤b. Estimate v=r exp(i(β−α)). Choose either stream and a unit complex direction n predictably. The outcome Y=0 has probability 1−q, and Y=±1 has probability q(1±c Re(conj(n)w))/2 for the selected laboratory vector w. Here q=.912²·.012 and c=.4. This follows by the two-survivor probability times click efficiency and the PR2702 contraction. Smaller pilot amplitudes can be simulated by random sign flips. No extra copies or access to a simultaneous reference.

## AP2710B · PROVED · Exact boundary recursion
For r=b use independent uniform laboratory angles. Conditional on history the posterior factors as in MR2704B. For normalized posterior densities p₁,p₂ the terminal Bayes loss is b²(1−|m₁m₂|²), where m_j is the first circular moment of stream j. Recursively minimize the predictive average of the next value over stream and phase. Each update multiplies only the selected density by the corresponding A probability and normalizes it. This gives the exact boundary minimax risk: conditional expectation proves the recursion by induction, and independent uniform shifts of the two measurement coordinate systems with the relative shift undone on output make risk constant on the angle torus. Each posterior is a trigonometric polynomial of degree at most the number of observed clicks. Positivity for cb<1 and compact actions give minima by continuity at every finite depth. This is not a numerical evaluation at 100000 slots.

## AP2710C · PROVED · Leading law for the whole disk
At fixed N let b tend to zero. Under the zero-signal law accumulate complex sums S₁,S₂, adding Yn only to the selected stream. Define V_N as the supremum of E₀|S₁S₂|² over all causal policies. Then the minimax squared error is
R_N(b)=b²−b⁶ c⁴ V_N/16+O_N(b⁷).
For clarity, conditional on any seed and realized history the likelihood ratio for a stream of radius x is a product of factors 1+xc Y Re(conj(n)exp(iθ)). At x=b the posterior first moment is bc S_j/2+O_N(b²) by angular integration. Uniformity follows since the omitted terms are bounded by (Nbc)² exp(Nbc)/2 and the denominator is at least (1−bc)^N. The joint likelihood differs from one by at most exp(Nbc)−1. B and posterior least squares therefore give the lower bound uniformly even for b-dependent policies.

For the upper bound independently randomize the two angular origins as in B. In randomized coordinates use the estimate b³ c² conj(S₁)S₂/4, undo the relative shift and project to the disk. For any fixed r its risk is bounded by the unprojected average over independent uniform angles. The posterior target mean for this average is b r² c² conj(S₁)S₂/4+O_N(b⁴) by the same expansion at radii b,r. No knowledge of r is used by the rule. Expanding the square, replacing the second moment by its zero-signal value with O_N(b) error, yields
r²+(b⁶−2b⁴r²)c⁴ E₀|S₁S₂|²/16+O_N(b⁷).
The main part increases in r² for sufficiently small b since |S_j|≤N. Set r=b and optimize. This establishes the disk law, also separately for fixed allocations. The constants grow with N.

## AP2710D · PROVED · No extra samples
Initialize the zero-law value at zero remaining trials by |s₁s₂|². At each backward step maximize over which coordinate to update and the direction of its increment, with probabilities 1−q,q/2,q/2 for 0,+n,−n. The initial value with N remaining trials is V_N. The expected conditional increase of the product at each step is q times the other squared length. The sum of squared lengths has expectation kq after k trials, so V_N≤q²N(N−1)/2. For any preassigned schedule the product expectation is exactly q²k(N−k) for k pilots, by the same increment identity even if directions adapt. Hence the best fixed schedule has value q² floor(N²/4). Changing only phases cannot improve the leading coefficient at a fixed schedule.

## AP2710E · PROVED · Strict feedback gain at N=100000
Let n=N/4 and μ=nq. Measure n pilots and n targets along fixed directions in their respective randomized coordinates. Write S,T for the real zero-law sums. Spend the remaining 2n slots on the smaller absolute sum, breaking ties arbitrarily. The final product expectation is
μ²+2μ E max(S²,T²)=3μ²+μ E|S²−T²|.
Conditional on K nonzero outcomes among the first 2n, S+T is a fair walk of length K. To compute the joint law with S−T, the assignments of clicks to streams are hypergeometric, not independent fair labels. Instead condition on the separate click counts i,j. Keep the first l=min(i,j) clicks from each stream. Discarded signs are independent and centered. For a rigorous bound use the following correction for unequal lengths.

For the retained walks S₀,T₀, conditioning on them and using Jensen gives E|S²−T²|≥E|S₀²−T₀²|−E|i−j|. Given l, the l pairs are independent. The count H of matching signs is binomial(l,1/2). Conditional on H, the sum and difference are twice independent fair walks of lengths H,l−H. For a fair walk of length k let f(k) be its expected absolute value. Then f(k)²≥.62(k−1) for k≥1: f(2j)=2j binom(2j,j)/4^j by telescoping the binomial sum, and f(2j−1)=f(2j) since an odd walk cannot be zero. The ratio f(2j)²/(2j) increases by factor (2j+1)²/[4j(j+1)] and exceeds .62 at j=10. The finite earlier cases are checked by exact arithmetic below.

For l>0, f(H)f(l−H)≥.62[2H(l−H)/l−2] by geometric mean at least harmonic mean on the two nonnegative lengths reduced by one (truncate at zero, or use denominator l and expand their product). Taking expectations and multiplying by four gives ≥1.24(l−5), also valid at l=0. Now E l=μ−E|i−j|/2 and E|i−j|≤√(2μ) by variance. Thus E|S²−T²|≥1.24(μ−5)−1.62√(2μ)>μ. This proves strict improvement over 4μ² for all sufficiently small positive b at the stated N. No feedback phase optimization was needed.

## AP2710F · OPEN · Original budget
The expansion is not uniform at b=.1 as N grows. Neither E nor B certifies a reversal against the tagged quadratic oracle at the original noisy point. The finite-window likelihood and adaptive acquisition at that radius remain open. The fixed-list comparison of FE2709 does not cover this midpoint policy.

## AP2710G · NUMERICAL · Controls
[Exact arithmetic](checks/control.py), [output](experiments/control.txt). Walk checks and gap constants only.
