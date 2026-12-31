# Conditional measurement settings and the price of a feedback bit
## Record check
[Design](DESIGN.md), [screen](bibliography/), [hybrid register](../phase-2063-diffuse-tail/LAW.md), [packet](../phase-2027-calibrated-clocks/LAW.md), [tangent](../phase-2035-programmable-risk/LAW.md). The mixed-difference test, Gaussian quantizer and one-bit limit were developed after design. Independent proof and priority review open.

## SM2064A · PROVED · Experiment
Use DT2063A–B at one operating point, b fixed, full rank. Keep the entire remote record for inference. Only one of k messages can reach the register before a single POVM converts it into classical data. No additional quantum system correlated with the remote bits is available. Write F for the hybrid optimum, F_k for this restricted optimum over all POVMs and encoders. No physical latency is assumed. Randomized encoding cannot improve the optimum: for each record select the best of the given settings since its joint probability and derivative carry the same parameter-independent routing weight. Hidden randomness can be revealed for an upper bound. Shared random seeds average complete designs.
Thermal spectators can be traced into the POVM since they factor to first order. Vacuum, singles and double occupation of the active modes can be resolved first since the state and derivative are block diagonal and refining outcomes never decreases Fisher information by Cauchy. Only singles require a choice. Rephase the bright-dark tangent a to be positive. If a=0 or s=0 a common counting basis suffices. Otherwise use
    C=b(1−b), t=s/(2C), A₀=1+(1−2b)t, A=A₀+U, D=A²−t²>0,
with U=u·z and V=w·z as in DT2063. On singles the state divided by the remote background probability B is C(A I+t Z), bright positive. The score modulo an identity term is h X+g Z with
    h=a/(CA),   g=[d(1+U)−sV]/(2CD).
Indeed h is the off-diagonal score and g is half the difference of the two diagonal ratios of DT2063B.

## SM2064B · PROVED · Exact finite optimization
For each message take a probability distribution on the unit circle (x,y) of X,Z components with mean zero. Its effects are (I+xX+yZ) times their probability weights. Every POVM can be replaced by one of this form without loss: drop the imaginary component of each normalized effect because both matrices are real, then refine any interior disk point into a chord mixture. For general outcome spaces use half the trace as the dominating probability measure. For remote record r the deficit per unit effect weight, excluding B(r), is
    l_r(x,y)=2C D (h y−g x)²/(A+t y).
To verify, subtract the squared probability derivative divided by the probability from Tr(state times score times effect times score). The scalar score cancels. The remaining numerator after division by 2C and multiplication by A+t y is
    [A(h²+g²)+t(2g(hx+gy)−y(h²+g²))] · (A+t y)−[A(hx+gy)+tg]²
which expands to D(hy−gx)².
Thus F−F_k is the minimum of E_B min_m ∫l_r dμ_m. Three atoms per message suffice. For each fixed record partition minimize the corresponding summed linear cost with mean zero. The convex hull of (x,y,cost) on the circle is compact by affine elimination to four atoms, including limits of finite sums. Four positive weights admit a dependence preserving mass and both means. Move to an endpoint in the nonincreasing cost direction. There are finitely many partitions, so a minimum exists.

## SM2064C · PROVED · Exact saturation and a strong-bank bound
Zero loss requires each message to use only the two antipodes parallel to (h,g) of every assigned record, and those two outcomes suffice. The minimum alphabet size is exactly the number of distinct ratios g/h. Define for each message class the matrix
    K=Σ_class B(r)(A−t) (−g,h)ᵀ(−g,h).
Then the deficit is at least 2C times the minimum sum of smaller eigenvalues over partitions into at most k classes, since D/(A+t y)≥A−t. This applies at arbitrary remote strengths under full rank. Distinct ratios within one class force a positive contribution.

In particular, with two or more positive u_i, one message suffices exactly when d=0 and every w_i=0 (still assuming a>0). A constant ratio implies
    d(1+U)−sV = c (A−t²/A).
The left side is affine in the bits. Taking the mixed difference at two positive ports forces c=0 because 1/A has strictly positive mixed difference for two positive increments, by its strictly increasing derivative. Averaging gives d=0 and independence then forces w=0. The converse follows from A. A single positive port instead requires comparing only its two ratios, since zero excess has zero derivative.

## SM2064D · PROVED · Continuous packet with exponential alphabet
On the clean PR2035A path split a fraction γ in (0,1) to the register with endpoint delays, equal branches and common clock zero. Its amplitude is √(γ/2)(W₀,W₁). Then s=γ V_packet is constant and a=γ|det[W,W']|/2>0 by CL2062D and TC2059H. Send the other fraction to the positive sign CC2027A pair, counting both outputs with equal powers, with additional passive splitting into thermal inputs if desired. For arbitrary positive proportions summing to one one may instead count just one of the two equal outputs split in those proportions, discarding the other port. All counted excesses are proportional to a single u>0 with slope w≠0 since the signed sine term has nonzero derivative E. These are finite gates on a continuum packet, with one prepared electron per trial.
Then V=(w/u)U, d=0. The ratio is a nonzero constant times U A/(A²−t²). Its derivative apart from that constant has numerator
    A₀ A²−(2A−A₀)t²=A₀(A−t²/A₀)²+t²(A₀²−t²)/A₀>0.
Hence different subset sums require different messages. With n equal fractions the minimum is n+1. Fractions 2^i/(2^n−1) for i=0,...,n−1 require 2^n messages, or n fixed-length bits. This is a requirement for exact local Fisher saturation and does not assume finite precision can resolve exponentially small changes.

## SM2064E · PROVED · Fixed feedback budget
Consider n equal copies of one remote port as in D with fixed total u,w, fixed b and fixed k. Let G be standard normal and
    D_k=inf_{c₁,...,c_k} E min_m (G−c_m)².
Then
    lim n(F−F_k) = [s² w²/(2 C² A₀ (A₀²−t²))] D_k.
Here F and F_k refer to the n-port experiment. In particular the leading cost is independent of a for fixed a>0. It is not uniform as a tends to zero.

Proof. Under B let L be the number of clicks and Y_n=(L−nb)/√(nC). Then U=u Y_n/√(nC), V=w Y_n/√(nC). On bounded Y_n sets,
    h→h₀=a/(C A₀),  √n g→β Y_n,  β=−s w/(2C√C (A₀²−t²)),
where the second arrow denotes vanishing difference. These follow by substitution and uniform positive denominators. Globally √n |g|≤constant times |Y_n|. The standardized binomial converges in law to G. For completeness its characteristic function is the nth power of 1−ξ²/(2n)+O_b(|ξ|³/n^(3/2)) by the bounded centered summands. To see distribution convergence directly add independent normal noise of deviation ε. The Gaussian Fourier integral gives densities by averaging its translations, with integrable dominating transform exp(−ε²ξ²/2). Thus densities converge on bounded intervals by dominated convergence and tails are uniformly small by variance. Removing the smoothing changes distribution bounds by shifts ±√ε and tail probability at most ε by Chebyshev, proving the assertion. The fourth moments are bounded by DT2063D. Couple by inverse distribution functions of the same uniform variable. Strict continuity of the normal distribution function gives almost sure convergence by bracketing each limiting quantile.

For the upper bound use antipodal measurements with y/x=β c_m/(h₀√n). The scaled minimum loss tends to 2C(A₀²−t²)β² min_m(G−c_m)²/A₀. It is bounded by a constant times 1+Y_n², uniformly integrable by the fourth moments. Take expectations and the infimum.
For the lower bound pass along a subsequence attaining the lower limit. By B use at most three atoms per message, padding zero weights. Extract limits of weights, axes and √n y in the extended real line. Discard zero limiting weights for a lower bound. Any message with a positive limiting weight at infinite scaled y has divergent scaled cost at every finite limiting G. For each other message all surviving x tend to ±1. Its scaled cost has lower limit at least
    2C(A₀²−t²)/A₀ times Σ weight (h₀ lim(√n y)/lim x−β G)².
The weights sum to one. Jensen bounds this below by a single squared deviation at the weighted mean. The finite minimum preserves the lower limit inequality. Fatou now gives the matching bound, including the possibility that every message diverges. Simplifying proves the formula.

## SM2064F · PROVED · One bit
D₁=1 by centering. For two distinct centers the nearest-center partition is a threshold z. Replacing each center by its cell mean reduces the loss to 1−φ(z)²/[Φ(z)Φ(−z)], where φ,Φ are normal density and distribution function, by integrating xφ(x). The reciprocal of the subtracted fraction equals
    ∫₀^∞∫₀^∞ exp(−(r²+s²)/2+z(r−s)) dr ds.
Symmetry replaces the last exponential factor by cosh(z(r−s))≥1. The minimum is at zero and the two conditional means ±√(2/π) attain it. Thus D₂=1−2/π. One bit saves 2/π of the leading no-feedback deficit. This fraction is not a gain relative to total information.

## SM2064G · NO-GO · No uniform message lower bound from port count
Take the same core but use two remote ports with equal real endpoint combinations at zero phase. Their slopes vanish by evenness on the path, so one common measurement attains F by C despite nonzero remote intensities. Such ports are obtained by splitting a single real output. Thus count multiplicity alone cannot imply a penalty. Neither communication latency nor the cost of learning the operating point is included. Next price the conditional choice with finite memory survival and control time.

## SM2064H · NUMERICAL · Verification
[Code](checks/control.py), [output](experiments/control.txt). Exact examples check the single-effect identity, message multiplicities and finite one-bit losses. Finite tests do not certify optimality at finite n or novelty.
