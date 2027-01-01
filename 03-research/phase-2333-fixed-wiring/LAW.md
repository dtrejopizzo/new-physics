# Fixed wiring with correlated masks
## Record check
[2332 F](../phase-2332-correlated-masks/LAW.md) rejected one naive score only. Project and context searches for fixed assignments, signal masks and routing necessity also located [2292](../phase-2292-private-port-routing/LAW.md) on a different routed null. [Screen](bibliography/). Here both physical roles are fixed. The ratio stability condition is an additional hypothesis, explicitly separated from the arbitrary drift obstruction.

## FW2333A · CONDITIONAL · Interface
Keep 2332A without swaps. Denote the signal and blank slots by 0 and 1. At prefix i let U_jr=1−D_jr indicate an unforced slot and c_j=(U_j0+U_j1)/2. Put

    Q_i(r,s)=E_i[U_1r U_2s],   C_i=E_i[c₁c₂]≥κ.

The conditional law may vary but for the positive theorem assume Q_i=C_i H for one unknown nonnegative matrix H fixed throughout, with average entry one. This includes stationary mask laws, as well as arbitrary predictable mixtures with an all-filled mask when the floor holds. Only the four conditional pair ratios must be stable. Keep the split ceilings √v and v. Zero drive is allowed and every such block counts. The task is the 2332 late-bin risk.

## FW2333B · PROVED · Threshold
Write g=max(2κ−1,κ−√v). If g>0 every entry of Q_i is at least g. Indeed when a given pair is not clear, c₁c₂≤1/2. Also c₁c₂−U_1r U_2s≤(S₁+S₂)/2 pointwise by changing one factor at a time. Take expectations. Both arguments work without stability.

For fixed positive margin g≥g₀, the minimax order over A is the routed order max(n^(−2α/5),(v/n)^(1/8)) up to logarithms. The upper proof follows below. The lower laws of 2332D and the clean model are stationary and their laws are invariant under both assignments. Thus the same lower bounds hold. Constants here may depend on g₀. At g≤0 the minimax risk is of constant order even for stationary disclosed masks by C. This is a worst-case threshold, not an assertion about each mask process.

## FW2333C · NO-GO · Full adaptive indistinguishability
For κ≤1/2 and √v≥κ fill only the first signal with probability κ, only the second signal with probability κ and all slots otherwise, independently between blocks. Then C_i=κ, split marginals are κ and the joint split probability is zero. Every attempt loses at least one signal. This law is stationary, so H exists even though H(0,0)=0.

Take the family of [2328 B–C](../phase-2328-coincidence-floor/LAW.md) at one sufficiently large fixed K and z=±1/2. True flags, each successful single count and all blank laws agree exactly. Conditional on the mask, the retained signal data contain at most one nonconstant bit. The independent blanks cannot restore its joint correlation. Thus every one-step law agrees at a common prefix even with the realized mask disclosed. Induction gives equality for all randomized adaptive histories at nominal hardware. The target gap is at least c/K²>0 independent of n. The triangle inequality forces worst expected error at least half this gap. In contrast the routed experiment of 2332 is consistent on this very class.

## FW2333D · PROVED · Learning the ratios
Reserve a fixed positive private probability in the calibration epoch for both drives zero. Ideal empty captures then give all zeros, so the mask is read exactly. Sum inverse-selection weighted pair vacancies over these blocks and divide by the average of the four sums. Bounded martingale increments give simultaneous absolute errors O(√n log n) about the predictable sums with failure O(n^−8). The average predictable sum is at least κ times epoch length. Hence the ratios estimate H to O(log n/√n) entrywise, uniformly under the allowed drift. Use fallback if the denominator is too small, clip entries below g₀/2 and take reciprocal weights W_rs. All other calibration stages use complementary private choices and inverse weighting on the same timeline, preserving the original mass tests.

Specifically, use the two **blank** slots for the paired polarizations of 2330C. Conditioning first on the mask, phase averaging removes offsets and leaves the paired physical gain times Q_i(1,1), at least g₀ times the original paired gain. Single-rail thermometry uses the marginal blank vacancy, which dominates Q_i(1,1). The thermometer stop of 2322C therefore leaves sufficient paired mass with the reduced floor. The anchor ratios, linear pilot and sketches only require a common integrated factor within each stage. No ratio estimate from the future is used for calibration. Zero-drive slots may be interleaved until the calibration epoch ends, even after other stages finish.

## FW2333E · PROVED · Signal correction and bias
Let x_jr be the ideal bit, Z_jr=U_jr(1−x_jr) the observed vacancy. Use the score

    Y Σ_{r,s} (−1)^(r+s) W_rs Z_1r Z_2s.

With exact reciprocal weights its mean conditional on the ideal bits equals C_i times the ideal flag-weighted product of differences. Thus the effective signal gain has a positive floor and is common to the two mass estimates. With fitted weights each cell factor differs from C_i by O(log n/√n) on D's good event.

To price this perturbation use independent private fourth-root polarization on both rails even for diagonal elements. For each ideal vacancy product the constant and single-bit terms cancel in expectation, including the flag, because the marginal of one rail is independent of the other command. The remaining joint ideal bit product may use signal or blank on either rail. After extrapolation and row rescaling each resulting polarized matrix element is bounded up to logs. Indeed 2309B expands the signal product into background and filtered contractions, with covariance norm at most one and unit incident trace. Signal-blank products factor conditional on the flag and use the same bounds. All unscaled local rows have bounded L² norm including correction multipliers. Interpolation errors can be suppressed to n^−10 as in 2330C.

For the summed mean this costs at most O(R/√n) up to logs per tuple before shifted amplification. In [2331 D–F](../phase-2331-noise-frontier/LAW.md) only positive groups require more than polylog labels, and their counts J are at most their rail scales. The product is at most ab≤R for ordered scales a≥b. Boundary differences have bounded coefficients. The extra cost fits the existing R^1.5/√n term, also with predictable history dependence because the gain law is fixed before the private choices.

## FW2333F · PROVED · Variance without a constant noise penalty
Row or column differences of Q_i are bounded by √v since a difference of vacancies requires a split. The mixed difference is at most v since it requires two splits. After division by C_i the same orders hold for H. They hold for its reciprocal as well by subtracting fractions twice, or applying the two-variable chain rule to the bilinear interpolation on the unit square, whose values are ≥g₀. Let δ=O(log n/√n) denote the weight error bound.

Set B_j=x_j0+x_j1+S_j. Then |Z_j0−Z_j1|≤min(1,B_j). Expand W around its 00 entry using the two first differences and mixed difference. The squared score is bounded up to constants by

    Y [B₁B₂ + v(B₁+B₂) + v² + δ²].

Indeed the constant matrix contributes a product of vacancy differences, the first differences multiply one such difference, and the mixed term multiplies only bounded vacancies. Take conditional mask expectations. The resulting bound is a constant times the clean product of bit sums, √v times their sum, and v+δ². Thus 2331E applies with effective p=max(√v, log² n/√n) up to constants, using the same five cutoffs. The added root floor costs at most polylog times n^−1/4 in the final risk, below the thermal scale since 2α/5<1/5. Use bounded loss on the exceptional event. This completes B. Stability of H is used essentially by this estimator. The positive-margin case for arbitrary time-varying H is open here.

## FW2333G · NUMERICAL · Checks
[Controls](checks/control.py) verify binary occupancy inequalities, exact score recovery under asymmetric rational masks and the erasing family. They do not certify the continuum theorem or the engineering cost of zero-drive settings. Full proof and priority reviews remain open.
