# CLOSED · Finite-shot ten-phase risk with paid calibration

## Record check

[Coverage](bibliography/). SI1300B compared Fisher matrices. Here compare finite estimation risk directly. Numerical design choices followed exploratory screening. A preliminary uniform denominator bound was too loose. The final argument uses a mixed fourth moment. All claims DERIVED.

## CR1301A · PROVED · Passive risk floor

Use the SI1300A six-mode ten-block family, r=3/10, 100000 independent input shots. Each unknown angle φ_j is estimated on the circle. Loss is the average over j of squared chord |exp(iφ̂_j)−exp(iφ_j)|². Compare worst expected loss over the full phase torus. The benchmark may use arbitrary joint classical processing of preassigned single-copy Slater-effect POVMs, with recorded randomization, perfect hardware and all shots for science. The measurement schedule must be independent of the science outcomes. The bound includes biased estimators. It excludes adaptive and collective quantum receivers.

Give the phases independent uniform priors. For coordinate j let R_j be its integrated risk and I_j its integrated transcript Fisher diagonal. Integration by parts on the circle gives E[sin(φ̂_j−φ_j) score_j]=E cos(φ̂_j−φ_j)=1−R_j/2, since the estimator depends only on the data. Full rank on the input sector at r<1 bounds the score for any nonzero effect there. Cauchy–Schwarz and sin² t≤2−2 cos t give I_j R_j≥(1−R_j/2)²≥1−R_j. Thus R_j≥1/(1+I_j). Conditional on the schedule, scores add with zero cross terms by independence. By SI1300B the integrated trace per shot is at most f(r)/4 where f(r)=1−√(1−r²). Jensen gives the minimax lower bound

1/(1+2500 f(.3)) > .00860.

The same lower bound holds for the worst individual coordinate risk. No lower bound for arbitrary phase-adaptive passive experiments follows from phase averaging.

## CR1301B · PROVED · Shared calibration of ten complex gains

Use 75000 science and 25000 calibration shots. Each shot receives a trusted diagonal mask of independent uniform fifth roots on the six input modes. The same unknown stationary instrument then reports at most one label j and score ±1, or an erasure. Write Y_j for that signed score, zero otherwise. Denote the signed observable by O_j and its second-moment effect by F_j. Include capture and all gate and label errors after the mask in the instrument. Assume independent repeated uses, and no side information revealing mask or preparation. The two response requirements are

|g_j|=|⟨A_j|O_j|B_j⟩|≥.95,    q_j=Tr_sector(F_j)/20≤.11

for every j. Offsets may be arbitrary and different across labels. These are design conditions. The estimator does not require their values.

For science average 2Y_j exp(−iχ_j), χ_j=(1_B−1_A)·θ. For calibration draw a uniform perfect matching on six modes and prepare the Slater product of equal real superpositions on its three edges. Multiply the same score by zero if A_j fails to choose one endpoint per edge. Otherwise multiply by the known ±1 sign of the complementary amplitude product in ordered Fock coordinates. Each word belongs to 3! of 15 matchings. Hence the mean signed calibration coherence is (6/15)/4=.1 and the average dephased calibration density is uniform, since (6/15)/8=1/20 per word. The same masked trials serve all ten estimates.

By FM1299A the science and calibration score means are respectively .03 g_j exp(iφ_j) and .1 g_j. In both batches the complex second raw moment vanishes: twice the target character cannot equal any occupation difference modulo five. The mean square modulus is at most 4q_j by mask dephasing and the possible zero calibration multiplier. Estimate exp(iφ_j) by the phase of the science mean times the conjugate phase of the calibration mean, using any unit fallback at zero.

## CR1301C · PROVED · Uniform finite risk

For either batch rotate and scale each score by dividing by its true mean for analysis only. Write the normalized sample mean as 1+X+iY. For batch size n and mean modulus lower bound d, put V=.22/(nd²), H=1+2/d. The centered coordinates per trial have variances ≤nV and zero covariance by B. Their absolute values are ≤H. Independence and expansion of the four sums give

E[X²Y²] ≤ V² + H² V/n².

Indeed only the same-index fourth moments and the separate XX and YY pairs contribute, since XY covariance vanishes. The real lower tail at −a is bounded by exp(−a²/(2(V+Ha/(3n)))). For completeness expand the centered real exponential at a positive argument t for the negative deviation. Moments of order k≥2 are bounded in absolute value by variance times H^(k−2). Since k!≥2·3^(k−2), the log moment generating function is ≤nV t²/(2(1−Ht/3)). Multiply over n trials and take t=a/(nV+Ha/3).

On X>−a in both batches, the chord error is bounded by the absolute difference of Y/(1+X) between batches, since arctangent and unit phase are 1-Lipschitz. Each ratio differs from Y by at most |XY|/(1−a). The leading difference of imaginary parts has second moment V_s+V_c or less by batch independence. On the complement use squared loss four. The resulting upper bound is

(√(V_s+V_c)+Σ_b √(V_b²+H_b²V_b/n_b²)/(1−a_b))² + 4Σ_b exp(−a_b²/(2(V_b+H_b a_b/(3n_b)))).

With d_s=.0285, d_c=.095, a_s=.45, a_c=.25 the [rational check](checks/local.py) gives risk <.00572 on every coordinate, uniformly in the instrument class and all phases. Thus worst average squared chord risk is more than one third lower than the passive lower bound at the same shot count. This is an expectation bound, not simultaneous coverage or a ratio of experimental observations.

## CR1301D · PROVED · Physical inclusion and identifiability boundary

For SI1300D with identical attenuation SI1300E and erasure on wrong number, g_j has modulus s³ and q_j=w/10≤.1. Allow arbitrary fixed per-block analyzer phase offsets. Suppose further that label routing, parity coupling and readout give a channel within .01 output TV uniformly on all sector inputs of this offset model. Then q_j≤.11 and |g_j|≥s³−.02 since a signed observable difference has operator norm ≤.02 by its extremal expectations. Thus s≥.99 suffices. For example integrated angular generator errors summing to .01 across unitary stages suffice for this TV tolerance by Duhamel and purification. Classical label corruption with probability ≤.01 also suffices alone. Combined errors must share the allowance.

The matched finite positive-band model AT1284C supplies an example of high s with independent residuals. Masks can be applied as channel phases before capture if the complementary baths are independently phase invariant. Operation time, storage and the extra pointer remain separate costs. This comparison uses 100000 receiver runs and up to 100000 additional pointer electrons. It does not assert equal elapsed time, equal hardware or independent validation of q and gain. The 25000 Slater shots estimate the unknown complex response directly. They do not certify the preparation standard itself.

If the apparatus distinguishes calibration from science, an unknown phase rotation of the science response can cancel any change of φ_j while leaving calibration fixed. Such rotations are implemented by block-diagonal unitaries on the ten pairs. Even full outcome probabilities can then coincide. Absolute phase therefore requires a common instrument and trusted relative preparation.

## OPEN

Extend the comparison to outcome-adaptive passive receivers. Bound drift and mask errors without an oracle reference. Price elapsed time and test physically realizable four-parity coupling. No priority or experimental claim.
