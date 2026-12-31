# Finite-sample separation for an odd electronic contrast
## Record check
[Design](DESIGN.md), [search](bibliography/), [CC2027A–C](../phase-2027-calibrated-clocks/LAW.md), [RS2030G](../phase-2030-robust-score/LAW.md). Path constants and the swap stress test were selected after analysis. No novelty assertion.

## CR2031A · PROVED · Decision problem
Keep the fixed continuum packet, aperture, two endpoint delays, balanced splitter, staggered clocks and quadrature signs of CC2027. At N=100000 independent preparations let the target be the delivered odd occupation contrast
    U=g S sin θ,     V=g(A+C cos θ).
Take the full stationary box b∈[0.028,0.054], g∈[0.9,1], θ∈[−π/2,π/2]. The calibrated optical coefficients satisfy 0.145<A<0.146, 0.069<C<0.070 and 0.019<S<0.0193. Risk is N times expected squared error in U, maximized over the box. We minimize over estimators and permitted schedules. The target is a continuous observable response in occupation units. Its sign tracks phase, its magnitude includes gain. It is not the packet phase itself.
For sign τ the stored rotation gives independent bright and dark bits X,Y of means pτ=b+V+τU and b. Direct occupation counts reveal K=X+Y and, if K=1, a fair ancillary port choice. This follows from equal squared entries of the rotation in the one-particle sector. Direct schedules can select either sign or off after every history, with independent randomization. Off trials depend only on b.

## CR2031B · PROVED · Feasible upper bound
Use 50000 shots at each sign. Estimate U by the average of τX across all trials. It is unbiased without measuring a calibration sample. With W(x)=x(1−x) the scaled risk is W(b+V)−U²≤W(0.270)=0.1971 by the upper coefficient bounds. The same record retains Y for the joint inversion of CC2027B. This bound pertains only to the odd component.

## CR2031C · PROVED · A difficult continuous subfamily
Fix b=0.054, V=0.195, and vary u=U over [−h,h], h=0.013. For any such u the equation
    (V−Ag)²/C² + u²/S² = g²
has a root between 0.9 and 1. At 0.9 the first term alone exceeds the right side since V>0.9(A+C). At 1 use (0.050/0.069)²+(h/0.019)²<1. The left side decreases strictly here, and V−Ag>0. Thus the normalized cosine and sine determine a physical phase, continuously. This is a path across possible stationary experiments, not drift within a run. Even revealing b and V along the path leaves u unknown.

## CR2031D · PROVED · Adaptive direct information
At p=b+V+τu the three cell probabilities are (1−b)(1−p), p+b−2pb and bp. Their Fisher information in u is
    I(p)=(1−b)/(1−p)+b/p+(1−2b)²/(p+b−2pb).
Write p₀=b+V. Each summand is convex. Throughout [p₀−h,p₀+h] the positive derivative of the first term is smaller than the magnitude of the negative derivative of the third, by the endpoint test in H. Thus either sign gives at most I(p₀−|u|). Conditional scores have zero conditional means so cross terms vanish. Randomization contributes zero score, as do off shots. The whole adaptive experiment has information at most N I(p₀−|u|).

## CR2031E · PROVED · Lower bound allowing bias
Use prior density cos²(πu/(2h))/h. It vanishes at both ends, integrates to one and has score variance π²/h² by integrating the squared sine. Its mean absolute argument divided by h is 1/2−2/π²<0.3 by integrating x(1+cos πx) on [0,1]. The convex chord gives average per-shot information at most
    J=0.7 I(p₀)+0.3 I(p₀−h).
Clip estimates to the support for the lower-bound calculation, which cannot increase path risk. Integration by parts of the joint density of record and parameter gives expectation one for the error times the joint score, because the error derivative at fixed record is −1. Conditioning on independent seeds reduces the experiment to a finite tree with positive outcome cells and bounded derivatives. The prior and conditional scores are orthogonal. Cauchy–Schwarz therefore bounds worst scaled risk from below by
    1/(J+π²/(Nh²)) > 0.2006.
This also bounds the original unrestricted estimators by clipping. Hence the ideal stored design reduces minimax contrast risk by at least 1.7 percent relative to the best direct policy at this geometry. The percentage is a bound, not an estimate of the optimal ratio.

## CR2031F · PROVED · Unknown symmetric label error
Allow independent classical swaps of X and Y with one common unknown probability e in [0,0.01]. Count the reported bright bit and divide the contrast by 0.995. Its expectation is (1−e)U/0.995. The mean reported occupation averaged over signs is b+(1−e)V≤0.270. By concavity the scaled variance is at most W(0.270)/0.995². Adding scaled squared bias gives
    [0.1971+N(0.005·0.0193)²]/0.995² < 0.2001.
Thus even this nuisance does not erase the certified risk separation. Perfect direct readout remains the comparator. Neither sign-dependent drift nor an unknown coherent rotation is covered.

## CR2031G · OPEN · Where the comparison stops
For known e the obvious correction divides by 1−e. Its variance bound W((1−e)0.270+e·0.054)/(1−e)² already exceeds the direct lower certificate at e=0.03. This failure of bounds does not imply an ordering reversal. In particular one may extract information from both reported bits. More importantly, optimizing other arm geometries changes the direct experiment. A lower bound for this fixed direct family cannot lower-bound risk over that larger design space. Intrinsic phase risk, memory bandwidth, storage losses and a macroscopic gain remain open.

## CR2031H · NUMERICAL · Rational verification
[Code](checks/control.py), [output](experiments/control.txt). All inequalities use exact fractions and π²<10. An initial h=0.0131 failed the sufficient endpoint test with rounded coefficient intervals and was reduced to 0.013 before certification. No sampled trials or fitted parameters enter the comparison.
