# CLOSED · Two phase scales and the price of readout
## Record check
[Screen](bibliography/). Reopen [1670 C](../phase-1670-risk-reversal/FINAL-MEMO.md). Schedules, offsets, estimator weights and attenuation range selected after exploratory minimax search. An initial enclosure treating stage gains separately was too loose. The shared input coordinate below is essential. Priority OPEN.

Use N=50000, R=.09, the ideal half-power Bell experiment of 1670 and the same squared loss for the two incident coordinates (x,y) in the square. Introduce independent input dephasing with common unknown transverse multiplier λ in [g,1], equivalently a random Z flip of probability (1−λ)/2 per electron. No gain pilots. This is not mixer drift. Use the fixed departing charge and Ly readout, controlled ±θ Lx interactions and arbitrary predictable memory rotations as in 1666. Hardware time, phase standards and gates remain ideal.

## TS1671A · PROVED · A terminal dimension floor
At y=0 the [1664 table](../phase-1664-joint-ramsey/FINAL-MEMO.md) gives identical departing outcome probabilities for either path independent of x. Therefore even with adaptive controls the entire classical history before a terminal memory read is independent of x. Condition on that history. For any qubit POVM with clipped scalar estimates, write A and B for the first and second operator moments. B≥A² by integrating (estimate−A) on both sides of each effect. Measuring A spectrally instead has the same mean and no greater error at every input. There are at most two reconstruction levels per history, even for an initially continuous POVM.

Fix λ=1 and prior masses 2/7,3/7,2/7 at −R,0,R. Even knowing the true point, assignment to the closest of two levels must combine two adjacent points or do worse. Their weighted within-cluster error minimized at the centroid is 6R²/35. This lower bound survives averaging over independent histories. Hence the one-terminal minimax risk is at least 6R²/35=.00138857… . The bound allows arbitrary terminal decoding but no other quantum link or intermediate memory reading.

## TS1671B · CONDITIONAL · Coarse and fine signs
Use two fresh Ramsey blocks of k=20000 and 30000 arrivals. For nominal phase span a=1.6 and 2.2 respectively set z=2θ=a/(kHR), H=.6. With u=λx/R the first sign s has mean Im[(c+i b R u)^k] using the functions of 1670 B. In the second block read the phase quadrature at offset −.63s, so the conditional mean of sign t is Im[exp(−.63is)(c+i b R u)^k] with the second setting. The choice of axis is implementable by rotating the qubit before readout. Return R(.40s+.33t) for x. No coarse outcome is discarded. For y divide the sum of all departing Ly outcomes by the sum of known slopes from 1659 A times mid=(1+g)/2. Both settings use the same local interaction regardless of the offset sign. The conditional y mean is slope times λy for any memory state, hence the centered outcomes are martingale differences with variances ≤1. The normalized y risk is bounded by
    ((1−g)/(1+g))² + 1/[NR² mid² (H−max z²/2)²].

For x use sign symmetry and cover 0≤u≤1 by 500 closed cells. For each block c≥c₀=1−Hz²/2 and Hz−z³/6≤b≤Hz. As in 1670 C the unshifted phase lies between
    kR(Hz−z³/6)(1−(HzR/c₀)²/3)u and kRHz u/c₀.
Modulus is between 1−k(1−c₀) and one by the characteristic function. The [check](checks/local.py) encloses sine by its degree-15 Taylor polynomial with absolute error ≤|angle|¹⁷/17! at the interval midpoint (alternating tail, angles below three in modulus), then adds the half-length by Lipschitz continuity. For cell [l,h] the true x/R lies in [l,min(1,h/g)]. Conditional squared error is convex in x/R and affine in the fine mean, so endpoint maximization bounds it. Average both conditional bounds using both endpoints of the coarse mean interval. This prices wrong signs and includes the continuum between grid points.

[Exact replay](experiments/local.txt) gives total risk ≤.164126 R² for g=.85, saving ≥4.2599 percent against every one-terminal strategy. At g=1 the saving is ≥17.2886 percent. This improvement uses a second reading. Unknown gain still gives an exact ambiguity between different inputs with the same attenuated coordinates.

## Correction · 2026-12-30
TS1671C · RETRACTED. The original argument below is preserved for audit. Four equal intervals give R²/48. The short-block upper remains valid but does not separate from this floor. See [1672](../phase-1672-calibrated-register/FINAL-MEMO.md). A and B stand. Original code compared U<R**2/12 and printed 27/40000. Corrected replay reports the overlap.

## Archived TS1671C · RETRACTED · Stress test with more readings
On the silent line any policy using two binary memory readings, including partial measurements, has risk ≥R²/12=.000675. Pre-sample the independent random seeds for all departing outcomes and controls, using their conditional laws given the earlier sign history. The laws do not depend on x, so conditioned on these seeds at most four scalar estimates remain. Under a uniform prior on [−R,R] the closest-level partition is into intervals. Each interval of length l contributes at least l³/(24R), and Jensen gives the claim. This does not cover arbitrary nonbinary intermediate instruments.

Instead use 500 fresh blocks of 100, z=.1, and read the same quadrature at each end. For w=λx the mean f(w)=Im[(c+i b w)^100] has derivative at least
    D=100(Hz−z³/6)c₀^99 [1−(99HzR/c₀)²/2] >3.805
by differentiating and bounding the cosine. Project the mean sign onto the range and invert, giving MSE ≤1/(500D²) for w. Estimate λy as above. Divide both by mid and add the worst gain bias in root mean square by Minkowski. The first Bernoulli replacement for c₀^99 yielded .000676602 and was inconclusive. Keeping the exact rational power gives risk ≤.000645267 at g=.85, below the entire two-sign floor.

Thus the two-scale result does not establish optimality of that schedule. Reset count is a resource. Next price its tradeoff with gain calibration and determine how the bound scales with reading alphabet. All gates OPEN.
