# CLOSED · Common loss and the value of the second count

## Record check

[Design](DESIGN.md), [literature](bibliography/), [disk source](../phase-083-correlation-disk/FINAL-MEMO.md), [adaptive baseline](../phase-082-adaptive-rails/FINAL-MEMO.md). The lossless parity simulator cannot simply be reused because 00 and 11 now have different weights.

## MA1 · PROVED · Sharp local passive ceiling

Use the two-electron disk rho_t=(I+t_1 X+t_2 Y)/6 of CD1, embedded in the four positive-band rails over the common independent exterior. Before any setting-dependent operation each signal rail passes through vacuum attenuation of probability transmission e in (0,1]. Only transmitted ports are accessible. The loss ports are traced out. The common exterior is independent of the signal and may include the filled sea. This is upstream loss, not a model of arbitrary noise after measurement.

For any complex two-plane of signal modes, write h for the two-vector of expectations of X,Y in its occupied Slater vector. Then ||h||<=1. In the order 00,01,10,11 the reduced state is diagonal with probabilities

    p00 = 1-e+k(1+s),   p01=p10=e/2-k(1+s),   p11=k(1+s),
    k=e²/6,   s=h dot t.

Indeed uniform loss commutes with orbital rotations. Both marginal occupations scale by e and the joint one by e². The total charge symmetry and scalar one-body matrix ensure diagonality after loss. The full-line two-step passive Fisher trace at t=0 has exact maximum

    I_0(e) = k² [1/(1-e+k) + 2/(e/2-k) + 1/k]
           = e²(3-2e)/[(3-e)(6-6e+e²)].

Here the first destructive occupation may determine the second, as in AR1. No further observed modes, hidden copies or later use of the first mode are allowed.

### Conditional proof

Condition on all private random seeds. For each first result b, pull its selected second mode back to the input, orthogonal to the first mode. Project both to the signal and complete to a two-plane as in AR1. The **first** basis vector in both planes is the normalized projection of the first measured mode whenever nonzero. Thus its projected weight l in [0,1] is common. When l=0 choose any completion containing the second projection. The whole joint record for the corresponding fixed pair is a classical channel on the two occupation bits U,V by diagonality and exterior independence. Given these bits, the first click probability is l U + a, where a is the exterior contribution independent of the plane and bits. The same formula holds at l=0. This follows by expanding the first number operator and using zero first moments of the occupation words.

The first outcome is ancillary since Prob(U=1)=e/2 for every plane. Conditional on b, reveal U to the observer as an upper bound. Its posterior weights depend on l,a,e,b alone. In particular they are the same functions of b for both plane choices. Conditional on U,b, the second record is a fixed stochastic transformation of V given U, since the probability of b given the two words does not depend on V. Zero-probability branches may be removed. By conditional score contraction, the Fisher trace is at most the weighted sum of the conditional V traces. At the origin the contribution for each U is bounded by its unit-direction value, independent of which plane was selected. Summing over b restores the original U weights. This yields the four reciprocal probabilities above. A fixed extremal plane of FR2 with ||h||=1 attains it. For e=0 both experiments are constant.

The argument also gives, uniformly for ||t||<=r<1, the bound

    I_r(e) = k² [1/(1-e+k(1-r)) + 2/(e/2-k(1+r)) + 1/(k(1-r))].

Use the minimum possible denominator in each word separately before summing the posterior weights. This off-centre estimate need not be sharp. Adaptive choices across independent shots sum at most N times this bound by conditional centering.

## MA2 · PROVED · Two distinct efficiency thresholds

For a lossless paired receiver after the same attenuation, measure the negative product of the two CD1 signs in direction n. Its mean is e² n dot t by the four-field rule. The single signs are fair because the input one-body matrix is scalar. Thus the Fisher trace at the origin is e^4. This compares this specific receiver to the optimized two-count passive class. It is not a converse for every possible paired receiver. Uniformly randomized orthogonal settings give half each trace along each axis for both optimal centre designs.

For common upstream transmission, strict gain is equivalent to

    P(e) = -3 + 2e + 18e² - 24e³ + 9e⁴ - e⁵ > 0.

Substitute e=x/(1+x). Multiplication by (1+x)^5 gives coefficients in ascending order (-3,-13,-4,12,8,1). Dividing by x² gives a strictly increasing function for x>0, negative near zero and positive at infinity. The unique crossing lies strictly between 0.4949 and 0.4950 by the [exact check](checks/). For an ideal passive receiver **exempt** from the loss the threshold instead solves e^4=1/2, or e=2^(-1/4). At e=4/5 the paired setting beats the matched passive ceiling but loses to the ideal passive ceiling. There is no contradiction with CACT4, which tested a different sufficient visibility.

If both arms receive a herald of intact total charge, the intact probability is e². Conditional on loss the remaining state is independent of t by the scalar one-body density and fixed original charge. An ideal flag identifying the intact shots without resolving rail labels therefore multiplies both lossless information values by e². The common-loss crossing disappears in that changed experiment. This control requires a new resource.

## Next test

The centre Fisher comparison does not guarantee a minimax result. Use the uniform bound with a calibrated common loss, including unknown phase, finite aperture and all calibration shots. Distinguish slope loss from an unpriced oracle on the passive side.
