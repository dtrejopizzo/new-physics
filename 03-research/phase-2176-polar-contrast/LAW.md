# Finite reconstruction from an angle and a bounded radius
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PC2175](../phase-2175-phase-cost/LAW.md), [CI2174](../phase-2174-coincidence-inverse/LAW.md), [separable certificate](../phase-2171-coupled-gap/LAW.md). The tuning grid is exploratory. No priority claim.

## PA2176A · CONDITIONAL · Interface and allocation
Use the same four physical flags and independent fair spectator assignments as CI2174. The two fixed unknown spectator efficiencies are in [e,1]. Here e denotes a lower envelope only. The separate signal survival q=.9702 remains known. Use the XS2172 fixed tensor with singlet fraction ≥.7375, common marginal s of norm ≤R=.15 throughout the physical ball, independent pairs, p in [.47,.53] and common occupied rotation π+δ with |δ|≤.2. Assume trusted loading, charge and terminal analysis. Dedicate m pairs to exchange and n=20000−m pairs to the fair conjugate terminal. Retain only double survivors for each cell. The choice m=2000 costs at most 80000 electrons counting spectators, 190000 terminal or exchange gates and 20000 spectator assignments. No external references or fitted efficiencies are required.

## PA2176B · PROVED · Exact polar contrast
Write v=s_x+i s_y and let g_i=(1−p)/(1−pη_i) for detector efficiency η_i. Put g=(g₁+g₂)/2. For the physical 00 and 11 cells the conditional transverse population means from PC2175B obey

    (V00−V11)/2 = g (1+exp(iδ))v/2 = g cos(δ/2) exp(iδ/2)v.

Thus an unknown efficiency changes the radius but cannot rotate this contrast. With g₀=.47/(1−.53e) the radius lies in [.995g₀,1] by the cosine bound. Set r=(1+.995g₀)/2. Rotate the sample contrast by −δ̂/2 and divide by r. For the axial estimate take the weighted sum of conditional sample means in cells 00,11 and the pooled discordant cell, with respective weights .38,.41,.21. Each axial mean equals s_z. Return zero if any required cell is empty and otherwise project onto the ball. No estimate of the unknown transverse direction enters the construction.

## PA2176C · PROVED · Exchange calibration without a ratio of fitted means
Keep only surviving pilot pairs with one spectator click. Restore the source order for the sign of H as in PC2175D. Conditional on the physical discordant cell, the expected signed H is k g_i sin δ where i is the missed detector. The switch averages the skew part. Pooling cells therefore gives a multiplier in [.625g₀,.70]. The second moment is at most .85 since z≤.70 in XS2172B. Let c=(.625g₀+.70)/2. Divide the pooled pilot mean by c, clip to [−.2,.2] and take arcsine for δ̂.

Write x=pη₁,y=pη₂ and a=q² min{2u(1−u): u=.47e or .53}. The pilot success probability q²(x+y−2xy) is at least a since the discordance probability equals x(1−x)+y(1−y)+(x−y)². For M Bernoulli trials with probability ≥b, the expected reciprocal count restricted to positive counts is bounded by

    f(M,b)=(1+3/(Mb))/(Mb)

by the shifted-binomial argument in CG2171E. Conditional on a positive count the selected outcomes have the iid pooled law. Thus the expected squared half-angle error with the positive-count indicator is at most

    L=(25/96)[.85 f(m,a)/c² + ((.70/c−1)/5)²].

This uses the derivative bound for half arcsine on the clipped interval. It allows unequal rates without inserting either rate in the estimator.

## PA2176D · PROVED · Joint finite risk
For the three data cells let

    b₀=q²(1−x)(1−y), b₁=q²xy, b₂=q²(x+y−2xy),
    U₀=[.35+(14/15)2g₀(1−g₀)] f(n,b₀),
    U₁=.35 f(n,b₁), U₂=(.35+14/15) f(n,b₂).

Indeed the mixed occupation probability given 00 is at most 2g₀(1−g₀) by monotonicity in vacancy probabilities above one half. PC2175B bounds each conditional coordinate second moment. Within the pooled discordant cell the same upper bound holds by averaging. Conditional on counts the data cell means are independent. Angular rotation preserves total transverse variance. Removing the nonempty indicators after bounding the variances yields the total variance contribution

    .38²U₀+.41²U₁+.21²U₂+(U₀+U₁)/(2r²).

For true radius ρ=g cos(δ/2), the exact squared multiplicative bias is (ρ/r−1)²+2(ρ/r)[1−cos((δ−δ̂)/2)]. Independence of calibration and data bounds the integrated contribution by

    R²[((1−r)/r)²+L/r].

There is no triangle cross penalty between radial error and angular error. Add 4R² times [(1−a)^200+Σ(1−b_j)^200] for empty cells, conservatively using 200≤m,n. Multiply the sum by N=40000 to compare to the scaled bounds. This finite estimator has a fixed radial bias. The bound is not an asymptotic consistency statement.

## PA2176E · PROVED · Continuous nuisance coverage
At fixed y each data probability is affine in x. Both f(n,b) and (1−b)^200 are convex in b on (0,1). All coefficients on these functions are nonnegative. Therefore the upper bound is separately convex in x,y and is bounded on the enlarged rectangle [.47e,.53]² by its four corner values, by applying the one-variable chord inequality twice. This avoids combining three incompatible rare-cell denominators. Lower envelopes e are design choices. The result holds uniformly for all actual efficiencies between the selected envelope and one.

## PA2176F · NUMERICAL · Decision
[Exact replay](checks/control.py), [output](experiments/control.txt). Rows give e in thousandths, columns give scaled ceilings in hundred-thousandths at m=1000,1500,2000,2500,3000. For m=2000 and e=.95 the uniform upper bound is below 6.9351, improving the earlier certified upper bound 30.309. This is not a direct ordering of the actual risks. For e=.98 the ceiling is below 5.7379 against the CG2171 free-allocation separable floor above 5.78. That floor still applies: its comparator already knows the true occupations, can simulate the switch and any fixed click efficiencies and has the same terminal menu with incomplete pairs erased. The latter gap exceeds .72 percent. Neither result requires the local limit or a separate precision mean certificate.

## PA2176G · PROVED · Why a fixed envelope leaves bias
At δ=0 any deterministic radial divisor d>0 has worst absolute multiplicative error at least (1−g₀)/(1+g₀) over the allowed rates. Both g=1 and g=g₀ occur, and minimizing the larger endpoint error equalizes them at d=(1+g₀)/2. This concerns only the fixed-divisor contrast. CI2174 shows that the radius can be learned from other outcomes.

## PA2176H · OPEN · Next
For [ .95,1 ] the new risk guarantee still overlaps the separable floor. Test data-dependent radial correction using conditional singlet frequencies, including its covariance with the estimated direction. Detector quality guarantees, physical switching, experimental validation and independent priority remain open.
