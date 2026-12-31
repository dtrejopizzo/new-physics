# CLOSED · One continuous line with charged calibration
## Record check
[Search](bibliography/). DERIVED. Reopen [1445-4](../phase-1445-invisible-memory/FINAL-MEMO.md). Use the same q=4 source on a chiral line and the same delayed quadratic score. The dimension cut applies at the question time within each attempt. Only the prescribed capture ports are accessible. No access to uncaptured line, preparation randomness, other time modes, extra correlated memory or future inputs. A finite classical history is free with no fixed size limit.

## CT1446A · PROVED · Exact packing in positive bands
In units of T use the common taper g=C sin^16(πu) on (0,1) of unit norm, zero elsewhere. Translate the time gates by 2n, n=0 through 99999. Use carriers 49+97j for j=0 through 15. All time ports are orthonormal by disjoint gates and the squared taper harmonics. To produce source orbitals let G denote the Fourier transform of g. Over a frequency cell of length 1/2 the fold Σ_k |G(ν+k/2)|² equals 2 almost everywhere. Indeed its Fourier coefficients are twice the inner products of g with its 2n translates, by Plancherel, and Fourier coefficients determine an integrable periodic function.

In each cell fiber discard entries outside [−48,48], then rescale the retained vector to norm √2. On a zero fiber choose one retained coordinate of that norm instead. This measurable operation produces a common spectrum F with the same fold. Rescaling costs at most the norm discarded in that fiber by the reverse triangle inequality. Integrating and using the derivative estimate of 1427 gives

    ||F−G||₂ ≤ 2 (8/48)^16.

Translate F to each carrier and apply the delay phase for the full translated pulse. The 16 bands occupy [1,1552]/T, are disjoint, and all translates within each band are exactly orthonormal by the fold. Each pulse is noncompact in time. The identical-marginal calculation of 1445 A still holds slotwise. Prepare the product on these orthogonal orbital groups, one electron per group, above one filled negative sea. Products of definite one-particle states have no off-block one-body terms, so total excess densities are sums. This is a statement about one-body marginals only.

For L=tH_j an explicit randomized preparation chooses a joint eigenvector of X, Z and H_j on the three label factors. In a fixed orthonormal product eigenbasis draw each vector with probability (1+t times the product of its three signs)/16. Insert that normalized orbital. This realizes the density exactly after forgetting the classical choice. The setting and draw must not leak. It specifies a density synthesis, not the microscopic source coupler.

Compare all time ports jointly with the ideal orthogonal source ports by the CAR swaps of 1445 D using 1600000 fresh reference orbitals for the proof only. All subsequent statistics including adaptive processing change in total variation by at most

    Δ=3·16·100000·2·6^(−16)<0.000004.

This is a whole-train cost charged once. It does not assert physical independence after gating. The comparison works conditionally for every externally generated label train, hence jointly with the evaluator's labels.

## CT1446B · PROVED · Blind calibration and a bounded-memory null
The first 30000 attempts use independent uniform settings j among the 15 Pauli products and independent t=±1 with equal probabilities. The remaining 70000 use fresh uniform settings and t uniform on [−1,1]. Disclose j only after storage on each attempt. Supply pilot labels to the evaluator for calibration and keep test t secret until reporting. Score a signed outcome S in {−1,0,1}, assigning zero to failed detection. For each of the 2^15 sign lists b compute the pilot mean of

    V_b=2 b_j t S−S².

Choose a maximizing list and require mean ≥0.69. Freeze the list. For the test report z=b_j S/3 and require mean W=2tz−z² above 0.0605. Both criteria must pass. The smaller-memory null may instead report any z in [−1/3,1/3] and may always pass calibration.

For a fixed stationary reset channel on ideal ports, the law of S conditional on j is affine in t by the input density, provided all processing is blind to t given the input and j. Therefore the test mean of W for fixed b is exactly the pilot expectation of V_b divided by nine: the linear term acquires the second moment 1/3, and the average S² is unchanged. This handles offsets, unknown signs and unequal efficiencies without estimating separate response coefficients. A fixed label-independent channel on the logical source before readout is allowed by linearity. With no advance j leakage it can also be composed into a competing encoder. Identical physical marginals are asserted only for the specified preparation.

The pilot score ranges in [−3,1]. By a union bound and the bounded-score estimate of 1445 D, passing with a selected true pilot mean below 0.62 costs at most

    2^15 exp(−2·30000·0.07²/16).

For the stationary receiver outside this event, conditional on a passing list, the test mean is at least 0.62/9. Test range length is 4/3. In contrast every common encoder with at most two quantum levels through the delay has conditional test mean at most 7/135 even with arbitrary classical history, by 1445 B–C and fresh inputs. The same concentration argument applies to this upper bound. Training data do not relax the dimension cut.

## CT1446C · CONDITIONAL · Power at a specified operating point
Keep the Markov capture of 1445 D with action 16 log 5, physical peak ≤27/√T, and slew ≤270000/T^(3/2) by the same calculation with highest carrier 1504. Allow T after each T gate to finish storage, delayed readout and reset. Assume ideal source states, complete reset without residual memory, and a stationary apparatus. The larger receiver uses 16 capture modes, 80 percent transmission, lossless retention and independent sign flips of probability 0.02, allowing reversed wiring per setting. This is a sufficient point to assess power. The decoder uses none of those response values. With correct signs the ideal-port pilot mean is 0.8(2·0.96−1)=0.736. Pilot rejection costs at most exp(−2·30000·0.046²/16).

[Receipt](experiments/local.txt). The false-positive bound adds Δ to the 70000-run upper tail at margin 0.0605−7/135. The false-negative bound adds Δ, pilot rejection, wrong-list bound and the lower tail at margin 0.62/9−0.0605. The resulting probabilities are at most 0.002772 and 0.004624 respectively. The 100000 attempts include failures. No claim of power for arbitrary stationary channels follows from the calibration guarantee.

Post-design change: the original thresholds 0.65 and 0.0575 with a true-mean cutoff of 0.57 gave a test-miss upper estimate of 68585 millionths and failed the one-percent goal. The thresholds above were chosen analytically after that check, without samples. Freeze before observation.

A score above the null is evidence against a specific memory and information-flow model. Covert metadata, unpriced extra rails and correlations with future settings can also break the null. The proof has no device-independent interpretation. Source control bandwidth, positive-band preparation tails outside the nominal train and material response still need pricing. Next test whether a calibrated, finite-duration injector can supply these modes without a label-dependent side channel. All gates OPEN.
