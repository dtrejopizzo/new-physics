# One pair budget for source certification and continuous reconstruction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [collective converse](../phase-2181-lossy-audit/LAW.md), [nested covariance and binomial rule](../phase-2180-source-audit/LAW.md), [channel and adaptive floor](../phase-2179-singlet-feedback/LAW.md), [adaptive menu](../phase-2178-adaptive-readout/LAW.md), [source embedding](../phase-2167-exchange-standard/LAW.md). Grid, budgets, constants and count tiers were chosen exploratorily. No priority claim.

## JA2182A · CONDITIONAL · Joint decision problem
Keep the independent pair experiment of LA2181A. Each pair carries two orbital registers with equal unknown marginal s throughout |s|≤.15 and fixed physical tensor T. Put h=−tr T/3 and S₀=(1+3h)/4. The occupation probability p lies in [.47,.53], each unknown spectator efficiency in [.95,1], independent clicks have no false positives, occupied rotations are π+δ about z with |δ|≤.2, and independent signal survival is q=.9702. Keep the logged fair spectator switch, trusted control and erasure of incomplete pairs.

One record must deliver both a declaration and an estimate. Require declaration probability ≤.05 at h≤.686 and ≥.95 at h=.70 uniformly in the nuisances and marginal. Compare the unconditional worst reconstruction risk 2N E|ŝ−s|² at h≥.686 to the separable minimax risk for the same N pairs and AR2178A menu. The comparator need not perform an audit and may know the actual occupations. The alternative class has S₀≥.7645. The stronger endpoint has S₀=.775. The conditions differ deliberately: quality certification is a test, and estimation is scored even on trials without a declaration. Below we also bound the selected risk at the power endpoint.

## JA2182B · PROVED · Acquisition without a second run
Use N=94500 pairs. For m=1800 initial pairs record the complete-pair spectator flags and perform the clicked π corrections and conjugate cube readout of SC2179D. Use these pairs for click calibration and the audit. For n=N−m=92700 further pairs follow SA2180B with exchange probability .17 on discordant flags only. Keep the two fixed halves of 46350 each. Every complete double click across all N therefore receives cube readout. Its singlet probability conditional on the flags is S₀ since a common rotation preserves the singlet. Conditional on which pairs are complete double clicks the singlet indicators there are independent Bernoulli S₀. This statement does not condition on the realized audit decision or the pooled cube observations.

## JA2182C · PROVED · Angle calibration
Write x=p(η₁+η₂)/2. Let x̂ be the average of the two click bits per complete initial pair, averaged over such pairs. Use the signed exchange mean Y on the remaining pairs and rotate the transverse estimate back by

    ℓ̂ Y,    ℓ̂=1.6 x̂−.03.

Return the zero estimate if the initial count or pilot count is zero, either half has fewer than 5000 data pairs or either half lacks a double click. Still run the audit. Conditional on a positive initial count B, x̂ is unbiased with variance ≤1/(8B): ordering by detector gives independent Bernoulli variables under the fair routing. The initial sample is independent of the remaining pairs. Define f(j,p')=(1+3/(jq²p'))/(jq²p'). By the SA2180C shifted reciprocal calculation the variance cost with the positive-count indicator is at most Vℓ=1.6² f(m,1)/8.

Keep SC2179D's discordance probability P, exchange mean k g sin δ and second moment ≤.85. With ℓ=1.6x−.03 the expected angle on positive counts is ℓ k g sin δ. By independence of the pilot and the initial estimate, the variance contribution including the product of fluctuations is bounded by

    L=(ℓ²+Vℓ) .85 f(n,.17P) + .0196 Vℓ.

Indeed |k g sin δ|≤.14. Conditional means do not depend on the positive counts. On each rectangle replace ℓ by its upper endpoint for variance and use both endpoints in the angular bias of SC2179F. The coefficient error before multiplication by .2 is bounded by the largest endpoint difference between the interval for arg(m_signal)/δ and [ℓ_min k_min g_min×149/150, ℓ_max×.70 g_max]. Here m_signal denotes the SC2179D complex multiplier, distinct from the initial sample size.

## JA2182D · PROVED · Shared risk envelope
Apply SA2180B's opposite-half product estimate to the n main pairs with t=1.006 and b=1.40. The calibration statistic in each half is its double-click singlet mean minus its data singlet mean. Keep the raw axial mean, rotate as in C and project onto the ball. The additional calibration uses the initial flags only. The dependence between the amplitude fit and reconstruction is exactly that of SA2180C. In its notation, for K data pairs the variance of the calibration difference is bounded by Z/K and its covariance with the transverse mean is (Sμ−ρS₀μ₁)/K. Dropping the second term would discard the nested sample cancellation.

For clarity, with SC2179D's vacancy contrast J₀, w=1−.17P and y=p−x,

    0 ≤ J₀=2(1−p)(.83x−y)/w ≤ .83/(2×.90).

Thus even at b=1.40 the positive logarithmic derivative of the gain in z=1−cos δ is ≤1.40×.70×.83/(4×.90×1.006)<.24. The decreasing radial endpoint argument of SC2179F remains valid. The other channel bounds are unchanged from SA2180D. With its linear variance coefficient A, coordinate second moment ceiling V, and F=f(n/2,w), unconditional variance is bounded by AF/2+2b²VZF². With λ the mean transverse gain modulus and E the angle bias bound of C, add .15²[(1−λ)²+λ(L+E²)] before multiplying by 2N. The independent pilot rotation preserves total transverse variance conditional on allocation counts. The audit does not enter the estimator.

All count failures together cost less than 10⁻⁹ in scaled risk. Indeed the initial mean count exceeds 1600, pilot mean exceeds 7000, both data means exceed 38000 and both reference means exceed 8000. Apply the SC2179F exponential bounds, using 5000 for each data cutoff. The replay encloses the continuous nuisance range with 76 intervals each in p and mean efficiency and the same unequal-efficiency bounds as SA2180E.

## JA2182E · NUMERICAL · Equal resources
Recompute SC2179C at prior radius .052 and N=94500. The floor is 18/[(3/4)q² I+42/(N×.052²)] with the same integrated envelope evaluated at this radius. The prior information is charged once. The [exact replay](checks/control.py) gives [outward bounds](experiments/control.txt) in millionths:

| Experiment | Scaled risk |
|---|---:|
| Separable adaptive reader, no audit required | ≥3.333497 |
| Joint procedure, h≥.686 | ≤3.223332 |
| Same procedure, h=.70 | ≤3.102963 |

The first two bounds separate by more than 3.30 percent relative to the floor. The row indices after the ceilings are the zero-based worst rectangles. The comparison concerns minimax risk under the specified menu. It neither ranks individual states nor establishes the minimum entanglement needed.

## JA2182F · PROVED · Count-dependent audit
Let K count complete double clicks among all N. The mean is at least μ=N q²(.4465)². Use the largest k in {17000,17400,17600} not exceeding K and the first k such pairs. If none qualifies, make no declaration. Apply SA2180F's exact randomized upper-tail rule at size .05 with null singlet probability .7645 and alternative .775. At boundary j the declaration probability is (.05−Pr_null(count>j))/Pr_null(count=j), using a fresh independent coin. Declare above j, never below. Conditional on the selected tier the size is at most .05 by binomial monotonicity. The rule can use the same singlet records already entering the estimator.

For the ascending tiers let P_i be their exact endpoint powers with P₀=0. The replay checks increasing powers and returns boundaries 13087, 13394, 13548. The unconditional power is the sum of (P_i−P_{i−1})Pr(K≥k_i). Bound each availability below by 1−exp[−(μ−k_i)²/(2μ)]. For positive x the reciprocal of the degree-54 Taylor sum for exp(x) bounds exp(−x) above. The resulting power is at least .950629. Audit rows give k, boundary, conditional power floor and unavailability ceiling, the latter two in millionths.

## JA2182G · PROVED · Selection and a restricted converse
At h=.70 the scaled conditional mean squared error given declaration is at most 3.264115 by dividing the unrounded unconditional ceiling by the unrounded power floor. This uses only nonnegativity. The endpoints in E and F are rounded separately. At h between .686 and .70 no comparable conditional bound follows from size and endpoint power. The equal-resource comparison in E is unconditional on both sides.

Now restrict the audit, but not reconstruction, to flags, independent survival and outcomes from complete double clicks. At p=.47 and η₁=η₂=.95 and at the isotropic center, at most 89000 pairs give mean double-click count at most ν=89000 q²(.4465)². Truncate to no declaration if K>17300. By SA2180G the lost power is at most exp[−(17300−ν)²/(2×17300)]. The truncated test is simulable from 17300 ideal pairs and parameter-independent randomness, including the flag sequence at these fixed nuisances. The ideal power at size .05 plus this tail is at most .949102 by the integer recurrence. Hence any such joint procedure needs at least 89001 pairs. This restriction excludes settings or messages that leak other state-bearing outcomes into the audit. It applies to the fixed acquisition here.

## JA2182H · OPEN · Resource boundary
For the fixed collision model the joint budget lies between 25860 and 94500 pairs by LA2181D and B–F. If only complete double clicks carry source information into the audit, the range narrows to 89001–94500 pairs. These are bounds on minimum budgets, not an exact optimum. The upper construction consumes 189000 incident signal electrons plus spectator resources. There are at most 189000 individual correction flips and 94500 terminal pair analyses. A pair is one trial here. No conclusion about a 100000-electron cap, physical gate speed, independent priority or the macroscopic frontier follows. Next test whether the non-double-click outcomes can certify quality with a substantially smaller budget without corrupting the estimator. The joint record is one concrete protocol, not a general uncertainty law.
