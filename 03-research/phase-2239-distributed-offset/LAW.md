# Distributed calibration in one acquisition
## Record check
[Design](DESIGN.md) and [search](bibliography/). Route 2238-9 reopens because references now span the train. All schedule choices and tilt searches below are post-design analytical tuning, with no observed samples.

## DO2239A · CONDITIONAL · Resources
Retain the [ten-port law and path](../phase-2238-static-exchange/LAW.md) including uniform common rotations per cell, static shared offset δ, target θ, independent efficiency .97 and one electron per active slot. Start with 64 idle slots. Repeat 100 times the sequence 432 forward, 12 idle, 432 reversed, 12 idle, 96 zero-contrast references, 12 idle. Finish with 336 idle. This uses 100000 slots including 9600 references. Assume continuous operation over 432 active positions and settled switching within twelve slots. Brightness evolves even during gaps. The longer runs change the engineering assumption from 2238.

## DO2239B · PROVED · Local information
For each signal center in the first 216 positions of its segment use the next 144 neighbors, otherwise the preceding 144. They all belong to the same orientation. The odd test, conditional zero covariance, path recursion and nuisance projection of SE2238B–F apply without modification since every neighborhood has that same stationary law and both signs have 43200 centers. Thus the record has efficient information at least 86400 D²/V in that notation, uniformly over δ and θ at the specified brightness law. The separable oracle bound remains 2500. This concerns the record, not the efficiency of the following estimator.

## DO2239C · PROVED · Observable decision
Represent a port by exp(iα), null by zero. Sum separately to F,R,Z for forward, reversed and reference. Estimate θ by the argument of
F conjugate(Z) + conjugate(R) Z,
using zero in a tie. Write e for the reference argument minus δ reduced to [−π,π]. Count Z=0 as bad. Given the path and reference reports with |e|<β<π/2, divide by |Z| and project along θ. The projection is a sum of independent real port projections in [−1,1]. Each has mean cB cos(e)/2 and second moment c/2 by grid orthogonality, c=97/200. A positive total suffices for error strictly below π/2. If signal offsets differ from δ by at most γ per slot, the mean is at least cB cos(β+γ)/2 when β+γ<π/2, assuming exogenous offsets and unchanged reference. This robustness concerns only the quarter-turn decision.

## DO2239D · PROVED · Reference tails
The good reference cone is the intersection of two open half-planes with inward normals at δ±(π/2−β). Failure is covered by two nonpositive projection events, each with single-site mean cB sin(β)/2 and second moment c/2. No independence of these events is used.

## DO2239E · PROVED · Markov certificate
For a projection X as above with mean at least cBs/2 and 0<t<3, the exponential series, |X|≤1 and k!≥2 times 3^(k−2) for k≥2 give
E exp(−tX) ≤ 1+d−tcBs/2, d=ct²/[4(1−t/3)].
Use the transition T with rows (8999,1)/9000 and (9,8991)/9000 and W=T diag(1+d,1+d−tcs/2). Starting at stationary row (.9,.1), multiply by the following cycle matrix to power 100 then sum the entries.
* Reference tail per side, W^96 T^900, shifting the starting point by stationarity.
* Signal tail, W^432 T^12 W^432 T^120.

Indeed the exponential dominates the indicator of a nonpositive sum. Given the entire path and good reference, the signal estimate uses a fixed direction and the bound holds uniformly over those reference reports. Dropping the good-event indicator after bounding conditional probability permits unconditional path averaging. This avoids replacing the conditional path by an independent copy. Add both reference tails and the signal tail.

## DO2239F · PROVED · Finite arithmetic
For degrees h between 0 and 90, the code uses x=3.14159 h/180 and x−x³/6+x⁵/120−x⁷/5040 as a lower sine by monotonicity and the alternating remainder. The decimal lower bound for π follows for example from π/4=4 arctan(1/5)−arctan(1/239) by tangent addition in the first quadrant, retaining four alternating terms for the first and one for the second. Every matrix entry is rounded up on a grid of step 10^(−36) at initialization and multiplication. Nonnegative entries preserve the enclosure. The minimum over deterministic tilt bounds is valid because each bounds the same probability.

## DO2239G · NO-GO · Limits
With unconstrained differential offsets the simultaneous phase shift and opposite path shifts of SE2238G leave even distributed data invariant. Distribution cannot identify θ under that model. With common offset there is still a dark-reference floor. Let H=T diag(1,0). The path probability of all references dark is the stationary row times (H^96 T^900)^100 times the ones vector. Half this positive mass lower bounds minimax quarter-turn failure by the antipodal argument of SE2238I.

## DO2239H · NUMERICAL · Verdict
[Replay](checks/control.py) and [results](experiments/control.txt). The local bound is 2511.535 or higher. At β=65 degrees, reference tilt .032 and signal tilt .012 the two tails cost at most 53671 millionths each and the signal 17080. Hence worst-case failure ≤.124422 versus >.435 for the contiguous schedule. With γ=5 degrees choose β=60 degrees to get ≤.136882. These are bounds, not observed rates. No global comparison against separable risk has been established.

Exploration retained in the output includes marginal cone tests and a looser five-degree union for the forward-minus-reference estimator. For the latter, error at least h implies either one absolute error ≥h or opposite signs with absolute errors summing to ≥h. Cover each orientation by thresholds i and h−5−i for i=0,5,...,h−5, dropping zero thresholds. Each positive one-sided threshold is covered by its outward angular tail half-plane. The joint matrix includes 456 unweighted slots between forward and reference and 12 afterward. The final rows instead scan β for the combined estimator. Trying 216 neighbors in the same moment recursion gave only 2446.220 rounded down, insufficient to certify the local gate. This does not rule out that alternative.

The antipodal floor rounds down to .000242. Indeed the first reference starts dark with probability .9, there are 9500 internal dark transitions, and each of 99 gaps requires returning dark after 901 transitions with probability .9+.1(899/900)^901 by the two-state recursion.
