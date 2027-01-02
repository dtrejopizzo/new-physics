# Which offsets can a direct comparison afford?
## Record check
[Design](DESIGN.md), [screen](bibliography/), [DP2615](../phase-2615-direct-phase/LAW.md), [CT2614](../phase-2614-calibrated-torus/LAW.md). Reopen 2615-5 with paid input controls. Changes in the available preparations are explicit below.

## RP2616A · CONDITIONAL · Access
Keep the independent monitored streams and separate-encoder benchmark of DP2615. Write d=θ₁−θ₂. A direct shot has hit probability q and conditional sign mean v cos(γ+sd+α), v=2t_d, I=qv². Here γ is the differential analyzer offset, α a programmable phase, and s=1 for the original order. A dedicated standard s=0 replaces both inputs by equal known phases. Reversal s=−1 exchanges the signal paths upstream of the common analyzer, with fermionic sign convention fixed. Assume identical q,v and γ for the available choices, independent fresh counts conditional on phase, and no auxiliary phase record. Assume q,v unknown in fixed compact subintervals of (0,1). All settings cost one full preparation. The direct standard is distinct from the original monitored origin stream. No hardware switching time is inferred.

## RP2616B · PROVED · Static offset
For fixed γ the local information for (d,γ) per direct use is at most I times the outer product of (s,1), attained at quadrature by DP2615A. Average over histories and the uniform phase prior and let π_s be expected fractions within direct uses. Removing the nuisance by minimizing over the γ velocity gives effective information per direct use I Var_π(s). This is valid also for adaptive designs: the periodic score bound of DP2615B permits any γ velocity because the target does not depend on γ. The minimizing velocity is minus the mean slope times the d velocity. Equivalently the Schur complement acts only along the difference direction. Thus the same vector allocation bound holds replacing I_d by the optimized effective value.

With only forward and standard settings, the maximum is I/4, at equal counts. With reversal it is I at equal forward and reverse counts, since s²≤1. If only forward and o(N) dedicated standards are available, the total effective information is at most I times the expected standard count, hence o(N): even full use of the forward setting cannot improve the leading three-stream minimax coefficient. This follows also by setting the nuisance velocity to cancel the forward slope and retaining only the standard term.

For attainment when the optimal direct fraction is positive, train both selected settings at two quadratures with ceil(N^(2/3)) shots each as in CT2614F, estimating each combined phase and its magnitude. Estimate d initially from the monitored streams. Average the two estimated phasors after removing the fitted sd and normalize to estimate γ. Its wrapped fourth error moment is O(N^(−4/3)) by projection and the pilot moment bounds. Lock each setting separately to fitted quadrature. For slopes s₁,s₂ the difference of their one-step angular corrections divided by s₁−s₂ estimates the residual in d with first-order nuisance cancellation. Its variance for n direct uses is 4/[n I(s₁−s₂)²] to leading order, by equal allocation. The two reversed phases alone identify d only modulo π: (d+π,γ+π) has the same laws. The monitored preliminary estimate fixes the branch. Substituting this correction and rate in DP2615C gives the upper bound with charged training, including vanishing direct allocation by its rounding argument.

## RP2616C · PROVED · Arbitrary offsets lasting two direct uses
Now direct access is grouped in attempts. Each starts with a fresh exogenous offset, held for at most two consecutive direct uses. The second may be skipped after the first readout. Unspent preparations can be used elsewhere. The offsets are arbitrary fixed before private choices. Allow all three slopes. The sharp worst-case effective direct information per expected preparation is

    I_pair = q² v⁴/(1+q).

For the converse average over independent uniform offsets. The first sign is fair and the first hit carries no phase information. Given a first hit of sign b, the conditional second sign on a second hit has mean

    b (v²/2) cos((s₁−s₂)d+α₁−α₂).

This follows by integrating the two cosine factors; choices after the first outcome are held fixed in its conditional likelihood. Following a miss the second sign is uniform. Thus conditional information per second use following a hit is at most q v⁴ since the slope difference is at most two. For expected counts A of attempts and B of such second uses, B≤q A by fresh first-hit probabilities, and cost is at least A+B. The information bound q v⁴ B divided by cost is at most I_pair. Conditional score additivity and the DP2615B argument apply including history-dependent scheduling.

For attainment use slopes +1 and −1, continue precisely after a hit, and add a fresh private uniform common angle to both settings in each attempt. Ignore the private angle after applying it. This realizes the same integrated experiment for every offset path, including the first-sign conditional law. A fair quarter-turn grid suffices because the product has harmonics only up to two in this common angle. Use the original streams to fix the branch and select the difference of programmed phases for quadrature at twice the fitted d. The sign product on double hits has derivative of magnitude v² at alignment. Its null mean there makes the score orthogonal to rate and amplitude errors. For pilot fitting, a sublinear set of complete attempts at two programmed differences estimates the phasor (v²/2)exp(2id) via double hits, with the same fourth-moment rate as in CT2614F (clip the denominator below the guaranteed hit floor). Estimate q from first hits.

For an allotted n direct uses start attempts while at least two uses remain. Their lengths 1+Bernoulli(q) are independent across attempts. The number started has expectation (n+O(1))/(1+q) by summing expected lengths against predictable start indicators. At alignment the sum of the attempt scores has variance q²v⁴ times this expected count by conditional orthogonality. For a precise one-step update with fitted parameters, sum the signed products (zero without double hits), choosing polarity for positive slope, and divide by the fitted q²v² times the number of attempts. To avoid a random denominator one can instead divide by fitted q²v² n/(1+fitted q). Indeed the centered product sum is a martingale with variance (q²+O(error²)) times the expected count. The count fluctuates in mean square by O(n) about n/(1+q), by the same orthogonality for centered lengths and at most one unused use. Multiplying this fluctuation by the O(error) mean product contributes O(error²/n) in mean square after division, and rounding contributes O(error²/n²). The remaining linear term cancels the initial difference error up to O(error²). Here error is the sum of absolute pilot errors. Consequently the leading variance is 1/(n I_pair), with all remainder terms negligible after weighting as in DP2615C. Use at least two uses for each positive allocation, reserving a constant for rounding. The result is asymptotic and restricted to this reset protocol.

## RP2616D · NUMERICAL · Comparison
Use DP2615D with η=4/5, q=96/625, t_d=t_i=1/5, l=25/49 and equal rates. Relative to the original separate three-stream optimum the reductions in the leading risk coefficient are:

| Direct controls | Effective direct / monitored information | Risk reduction |
|---|---:|---:|
| Static, matched standards | 49/25 | (9.9317%,9.9318%) |
| Static, reversal | 196/25 | (19.7656%,19.7657%) |
| Two-use resets, reversal | 10752/64375 | 0 |

[Integer checks](checks/control.py) use the symmetric formula of DP2615D. The last ratio is below 1/2, so the optimum excludes the direct route. This is not a general statement about all detectors.

## RP2616E · NO-GO · Nonreciprocal offset
If the two orders have unrelated unrestricted static offsets and no dedicated standards, their two combined phases may both be held fixed while d varies. Granting these combined phases to the receiver leaves the three-stream lower bound unchanged. Unknown direction-dependent phase is therefore a genuine obstacle even when loss and contrast are matched.

## RP2616F · PROVED · Decision
Use the direct route precisely when I_eff(1/I₁+1/I₂)>1 by DP2615B. At equality no positive weight improves precision. This uses the interface-specific rates above; the direct route changes precision but cannot replace the monitored origin. [Receipt](experiments/control.txt). Full-state comparison, independent priority and actual switch reciprocity remain open.
