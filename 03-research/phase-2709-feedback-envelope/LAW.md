# Simulating selected feedback slots before observing the record
## Record check
[Sources](bibliography/), [TR2708](../phase-2708-tagged-record-limit/LAW.md), [LT2706D](../phase-2706-loss-tags/LAW.md). Reopen TR2708E by replacing data-dependent sample counts with dominating independent experiments. All priority pending.

## FE2709A · CONDITIONAL · Allowed controls
Use TR2708's hard prior and static error point. For each of the two angles prepare an ordered list of ordinary settings, including phases and any private controls fixed before observations. Condition on private seeds. Feedback may request the next unused ordinary setting of either list, or spend one flexible slot choosing either input and any allowed planar phase and private basis. Acquisition may stop early. No future observation is accessible. Pilot radius is b=.1. The only flag besides the words is the joint mask bit. The number N=100000 includes every executed slot. The Q comparison still grants Q the orientation. This analysis concerns worst risk, not a prediction under typical noise.

## FE2709B · PROVED · Allocation by itself
With zero flexible slots, suppose the final number of pilots lies in a fixed integer interval [l,u] for every history and all N slots are used. Generate both full lists of independent observations in advance, u pilots and N−l targets. Under the prior the unknown axes are independent and isotropic, drift is constant and the observations in either list depend only on its angle. Reading only the requested prefixes simulates the adaptive history by induction. Giving the estimator the entire lists can only reduce Bayes risk. This comparison does not condition on the realized stopping counts. With L from TR2708D, the total integrated angular information is at most (N+u−l)L. For any two independent list experiments with sum information B, TR2708B and E bound Bayes risk below by b²[1−g(B/2)²], g(x)=x/(2+7x/32). Thus width 3000 still gives risk above .009716. Interleaving decisions themselves can occur on every trial.

## FE2709C · PROVED · A common auxiliary observation
Let v=b(cos θ,sin θ) be either laboratory vector. Draw a unit vector z on the circle with density 1+c z·v relative to uniform measure. Its angle information is at most (bc)²/[2(1−(bc)²)] by antipodal integration as in TR2708D. The sign of z·n for any chosen unit n has expectation (2c/π)n·v by integrating the absolute cosine. Also E z=cv/2. These two uses will simulate a balanced binary component and a small residual component separately. The auxiliary laws are mathematical comparisons only.

## FE2709D · PROVED · Domination including finite aperture
Use t=.912, h=.012, e=.000121/2 and set m=t²/2−4e, l₀=.4·.9208. For either flag value there are two single-click words, weighted by h² for flag one and h(1−h) for flag zero. Before that weight their ideal intercept is t²/2 and slopes are opposite with magnitude (t²/2)l₀ along the selected direction. TR2708D bounds the perturbations of each intercept and slope by e. Remove from each pair the weighted laws m(1±l₀ n·v). Each residual intercept before weighting is at least 3e and slope norm at most (1+4l₀)e<3e. For other words retain their entire laws. Write residuals as a_i+s_i·v. They satisfy |s_i|≤a_i, Σs_i=0 and
Σ|s_i| ≤ 6he+2h²e+2he < .00001
by the pre-mask double and null slopes and flag-zero null bound of TR2708D.

Use a setting-independent draw with three branches. With probability 2hm<.010 use C with c=πl₀/2, report the sign port and sample the flag independently with probability h of one. This produces the removed laws. With probability p=.00001 use C with c=2. Choose numbers d_i between |s_i| and a_i summing to p, possible by the previous bound and Σa_i=1−2hm. Given z output i with probability (d_i+s_i·z)/p. Nonnegativity and normalization follow from the bounds and zero slope sum. This branch contributes d_i+s_i·v. In the remaining branch sample the normalized constants a_i−d_i. The auxiliary branch probabilities and z laws can all be generated before knowing the requested setting. Only the output processing depends on the requested setting. Since bπl₀/2<.058, the integrated information of this draw is at most
R=.010·.058²/[2(1−.058²)]+.00001·.2²/[2(1−.2²)].

## FE2709E · PROVED · Joint budget
Generate ordinary lists of lengths n₁,n₂ and two independent lists of f auxiliary observations each, one for each angle. Each flexible request consumes one pair, using the appropriate member and discarding the other. Conditional on past data the next pair is fresh given the two angles. Thus any such adaptive rule with those caps is simulated by independent lists. By B the risk is at least
b²[1−g(((n₁+n₂)L+2fR)/2)²].
For n₁+n₂≤N−750 and f≤750 it exceeds .009716, including a preplanned block of 750 fully adaptive trials placed anywhere, or history-dependent timing under the same caps. The comparison is against LT2706D's explicit Q risk below .009716. The allocation-only and flexible examples are separate sufficient budgets, not additive allowances.

## FE2709F · OPEN · Unrestricted feedback
The comparison grants unused samples to a hypothetical estimator. With f=N it is too loose to order the procedures. Neither 750 nor 3000 is a critical threshold. Feedback beyond the certified budgets and changing the physical port observable remain open.

## FE2709G · NUMERICAL · Controls
[Arithmetic](checks/control.py), [output](experiments/control.txt). Rational upper budgets using π<22/7, and lower risks. No sampled trajectories.
