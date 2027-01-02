# Two observed contrasts replace one hidden overlap
## Record check
[Design](DESIGN.md), [screen](bibliography/), [OC2570E](../phase-2570-overlap-cost/LAW.md), [PI2569B](../phase-2569-pair-information/LAW.md). Reopen the fixed receiver ambiguity with an independent local rail setting. The finite test below is a calibration experiment.

## RA2571A · CONDITIONAL · Hidden block
In the ordered source representation retain only parity blocks as in PI2569A. Each odd diagonal label block has trace p/2 and each even one (1−p)/2. Even coherence is zero. The odd 10,01 block is exp(iβ)D/2, with D trace class on K tensor K. All other parameters are constant under the encoded β=2φ. Fix the origin so x=Tr D>0 is real. Put y=Tr(SD) with S the internal swap. Do not factor labels from rails. Assume independent pairs, label-blind processing, and trusted calibration at the specified origin when used. This is not implied by access to an arbitrary unknown source.

## RA2571B · PROVED · Exact feasible region
For dim K≥2 the attainable complex contrasts before choosing the origin obey exactly

    |x+y| + |x−y| ≤ 2p.

Indeed for swap projections P± write d±=Tr(P± D)=(x±y)/2. Compress to each swap sector and trace labels. Positivity of the resulting odd two by two matrix bounds |d±| by the sum of its diagonal entries using the geometric mean. Add both bounds. Conversely choose orthogonal unit label vectors in the two sectors and form odd blocks on each with equal diagonals |d±|/2 and 10,01 coefficient exp(iβ)d±/2. These are positive. Fill remaining odd mass equally and incoherently, and add the specified even weights. The construction works inside continuous label space using two orthogonal normalized wave packets. For real x,y this gives the full square |x|,|y|≤p. In particular even-sector overlaps cannot impose y=xκ without extra structure.

## RA2571C · PROVED · Observable comparison
The reduced rail state has t=x in PI2569B. Its local XX sign has mean x cos β. The four-port odd sign −s0 s1, scored zero on even events, has mean Re(exp(i(β+α))y) by the ordered amplitude exchange of OC2570B. The odd frequency is p. For fixed known response angle the best phase information ratio to separable rail effects is |y|²/(p x²) by PI2569C with odd contrast |y|/p. This compares label-blind rail effects with the specified physical interferometer. If y has an unknown freely varying phase this is an oracle ratio. For real positive y of unknown magnitude the same local supremum is attainable by quadrature and radial pilots.

## RA2571D · NUMERICAL · Paid directional certificate
For the general complex case certify only the fixed-response ratio. Use 25000 decoded pairs to measure the XX product mean X at β=0 and 25000 others for the signed four-port mean Y at β=α=0 and odd frequency P. Issue a positive certificate only if

    P ≤ .513   and   Y − .725 X ≥ .026.

For any null |y|²≤p x², if p>.725² the first gate has probability at most exp(−50000(.725²−.513)²). Otherwise the population contrast difference is nonpositive. Hoeffding for the independent signs in [−1,1] gives probability at most exp(−25000·.026²/(2(1+.725²))) for the second gate. Use the larger bound, with no independence assumption between Y and P. For OC2570E's favorable device p=.5,x=.30,y=.27, the true difference is .0525. Failure is bounded by the sum of exp(−50000·.013²) and exp(−25000·.0265²/(2(1+.725²))). Both directional risks are below .005. The other device x=.45 is inside the null. Silence is not a negative certificate. This spends 100000 decoded electrons on the comparison alone, without a simultaneous unknown-phase estimation guarantee.

## RA2571E · NO-GO · Unknown exchange angle
At x=.30,p=.5,y=.27 the region in B is strict. Hence y can rotate locally while x stays fixed and all even blocks stay fixed. On unknown signal shots the four-port law is invariant under β→β+h, y→exp(−ih)y. Its efficient phase contribution therefore vanishes with a free response angle and no calibration. The local rail law still varies. This counterexample persists with exact knowledge of p and both magnitudes. A separate known-phase run or a physical symmetry is needed to interpret the oracle comparison as an attainable gain in this model.

## RA2571F · NUMERICAL · Replay
[Check](checks/control.py) encloses tails and verifies both competing examples. No experimental measurements or hardware losses included.
