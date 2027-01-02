# One tag, two different statistical effects
## Record check
[Sources](bibliography/), [LT2706E](../phase-2706-loss-tags/LAW.md), [MR2704E](../phase-2704-matched-reference/LAW.md), [HC2703](../phase-2703-hidden-calibration/LAW.md), [EP2698](../phase-2698-eight-phases/LAW.md). Reopen the upper-bound overlap by lower bounding one deployed estimator. Priority pending.

## TA2707A · CONDITIONAL · Interfaces
Both arms receive tag J indicating both final independent masks are one. J is generated independently of occupancy before the logical AND with each occupation. This requires a separate record of detector availability, not an inference from a zero current. For C–F retain the free-orientation Q comparator of TO2705 and the matched unknown-orientation I procedure of MR2704E, which does not use J. The question is about that fixed procedure, not all interacting estimators. Compare worst squared risks.

## TA2707B · PROVED · Exact ideal simulation
Consider an ideal dual port with pre-mask words 10,01,00 of probabilities p+,p−,1−s, s=p++p− known and parameter independent. No false clicks. Conditional on either detected click the chance of J=1 is η since the other mask is independent. Conditional on 00 it is η²(1−s)/(1−ηs), omitting null events. This simulates the full tagged experiment from the untagged record and independent coins, even conditionally on settings. In the ideal loaded disk s=t² since exactly the two-survivor sector is routed to one port. This equivalence applies to any decision rule. In contrast LT2706B gives a strict increase in center information for balanced parity at 0<η<1. Voltage noise, unknown s and double occupancy can invalidate the ideal simulation. The next comparison does not assume it for actual capture.

## TA2707C · PROVED · A finite admissible point
Use a boundary target of norm b=.1, n=50000 copies per block, zero drift and dark counts, nominal finite PL2699 loading, exact decoder, phase switches and density gates, and a fixed exogenous dephased orbital. Keep private randomized bases, signs and axes. Slots within each block are iid. Write t=.912, η=.012, q=t²η, e=.000121. Before final thinning the actual state differs in trace norm by at most e from ideal common vacuum attenuation by PL2699C, contractivity and unitary invariance. In the latter comparison state the basis average multiplies the disk by .4, with mean norm .04 in both blocks for the HC2703 statistic Z. Antipodal sign averaging and the difference observable give actual mean norm ≤.04+√2 e/t² < a=.0403.

For the actual recorded bits the indicator of exactly one click has pre-thinning effect with eigenvalues 0,η,η,2η(1−η). Subtract ηI to bound its trace error by ηe. The ideal probability is q. Therefore, for either block,
4(q−ηe)/q² ≤ E|Z|² ≤ 4(q+ηe)/q²,   |Z|≤2/q.
The centered sample mean has total variance between .008 and .00802 by subtracting the squared mean before dividing by n.

## TA2707D · PROVED · Fourth moment
For independent centered real two-vectors X_i=Z_i−E Z_i, write σ²=E|X_i|² and M=201>2/q+a. In the expansion of the fourth power of the sum norm, singleton indices vanish. The all-equal terms total at most nM²σ². The three pairings each contribute at most n(n−1)σ⁴ by the scalar product inequality and independence. Thus the centered mean has fourth moment at most 3(.00802)²+M²(.00802)/n² < (.1187)⁴. By the L⁴ triangle inequality both uncentered block means A,B have fourth root moment below .159.

## TA2707E · PROVED · Projection correction
The fixed raw estimate is X=.9 conj(A)B. For a boundary target v and disk projection P,
|PX−v|² ≥ |X−v|²−|X|⁴/b².
Indeed at u=|X|/b≥1 the possible reduction divided by b² is at most (u−1)(u+3)≤u⁴, since u⁴−u²≥2(u−1)≥2u−3. Inside the disk no correction is needed. Independence gives |E X|≤.9a², E|X|²≥.81(.008)² and E|X|⁴≤.9⁴(.159)⁸. Hence the fixed I estimator has worst risk at least
.01−.18a²+.81(.008)²−100(.9)⁴(.159)⁸ > .009732.

## TA2707F · NO-GO · Fixed comparison reversed
LT2706D's physical full-line Q procedure using J gives worst risk below .009716. Thus with J that Q procedure strictly beats the fixed MR2704E procedure in worst risk. Without J, TO2705 gives the reverse strict comparison against all such untagged Q procedures. The change concerns an enhanced detector interface. There is no inference that Q beats optimal I, that I cannot exploit real leakage, or that a physical detector exposes its loss mask. No shots were discarded.

## TA2707G · NUMERICAL · Controls
[Arithmetic](checks/control.py), [output](experiments/control.txt). Rational simulation identities and moment bounds.
