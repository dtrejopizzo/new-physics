# CLOSED · Coherence from blanks and an oriented receiver

## Record check

[1000](../phase-1000-coverage-recovery/FINAL-MEMO.md) route 1000-2 used endpoint pilots. Retain its exact positive band, source plane, R=6 and actuator, and the continuous θ of [999](../phase-999-aperture-phase-ceiling/FINAL-MEMO.md). [Protocol](DESIGN.md), [sources](bibliography/), [arithmetic](checks/ratio.py), [receipt](experiments/ratio.txt). The numerical tolerance and threshold were chosen after bounding the contrast ratio. The local information comparison was added after the risk proof.

## BCC1 · PROVED · Common scale elimination

Use one row per trial, with the same carrier exp(2it) and either a+ib or a−ib in CR1000B. Both meet its amplitude 22 and slew 212 caps by the same absolute bounds. The envelopes, not the carriers, are conjugated. Use 25000 blocks of four fresh trials. At each sign measure signal and injection-off blank. Conditional on the past before each block, let the four bits be independent with ideal means

    blank j    B_j
    signal j   B_j + A(1+j k θ),     j=±1.

Require valid ideal probabilities. Background offsets B_j may differ and change predictably between blocks. A is the signal excess at θ=0, including the unknown common efficiency η≥0.8. Neither A nor B_j need be known. Allow each actual probability a further predictable additive error of magnitude ≤ε=0.0003, keeping probabilities valid. This is a tolerance assumption, not a measured device specification.

Indeed put U=(J(u₀,a),J(u₀,b))/‖u₀‖ and V analogously for v₀, using CR1000B notation. With H=|U|²+|V|² the squared overlaps give

    A=ηqRH/(4πS),   k=2 det(U,V)/H,   Ak>0.064.

The determinant is taken with rows U,V. The known geometry fixes k even when efficiency drifts. The linked rational check bounds the four overlap squares above and below by Taylor intervals and obtains 0.1276<k²<0.1277. In particular 0<k<0.36. Any common real rotation of the two packet coordinates preserves both H and the determinant. More generally the same ratio holds for any common positive scaling and proper real rotation of the overlap matrix, provided the stated slope floor still holds. This does not cover arbitrary distortion of the waveforms.

## BCC2 · PROVED · Finite risk including all calibration

Write X_j for the average signal minus blank difference at each sign. Put D=(X_+−X_−)/2 and Z=(X_++X_−)/2. Return zero if kZ<τ=0.057 and otherwise clip D/(kZ) to [−1,1]. No injected pilot state or prior on θ enters this rule.

For N=100000 the noise in D−kθZ about the sum of its blockwise conditional means has variance at most (1+k²θ²)/N. Indeed the four weights before block averaging are ±(1−kθ)/2 and ±(1+kθ)/2, each bit has variance at most 1/4 and the centered blocks are martingale differences. The ideal conditional mean vanishes for each block. The absolute weights sum to two, so even adversarial predictable errors contribute at most 2ε. The conditional mean of kZ per block is at least 0.064−2kε. For kZ averaged over blocks the sum of squared bit ranges is 4k²/N. Conditional independence permits multiplying the four Hoeffding moment bounds within a block and iterating over blocks. Thus rejection probability is at most

    exp(−N(0.064−2kε−τ)²/(2k²)) < 2^(−17).

On acceptance the clipped loss is at most |D−kθZ|/τ. Rejection costs at most one. Taking unconditional expectations gives worst absolute risk at most

    (√((1+k²)/N)+2ε)/τ + 2^(−17) < 0.070.

This is a bound on mean absolute error in θ units. It does not imply a per-run confidence interval. The smaller certified bound than CR1000C does not order the true risks of the two estimators.

## BCC3 · PROVED · Efficient information at fixed regular parameters

Set ε=0, assume stationary unknown A,B_+,B_− at interior points of their allowed ranges and |θ|<1. Write p for the four cell probabilities in order signal plus, blank plus, signal minus, blank minus. This is a locally saturated four-parameter model: blank cells recover B, half the sum of excesses recovers A and their half difference divided by kA recovers θ. Thus for one block the product Bernoulli information in p coordinates is diagonal with entries 1/[p_i(1−p_i)]. The gradient of θ is

    g=(1−kθ,−(1−kθ),−(1+kθ),1+kθ)/(2kA).

Inverting the information under this coordinate change gives efficient information per block for θ after nuisance elimination equal to 1/Σ_i g_i² p_i(1−p_i). The ratio estimator has this inverse information as its asymptotic variance times block count by first-order expansion: the denominator stays above threshold and the ratio stays interior outside exponentially rare deviations for fixed interior truth, and the quadratic remainder has mean square O(block count^(−2)) by bounded independent fourth moments. This is classical information for this experiment only. With independent unrestricted offsets and just one sign, only A(1+kθ) is known even at infinite sample size. Small compensating changes of A preserve the law at interior points.

## BCC4 · NO-GO · Unlabelled handedness

If the physical sign is h j with unknown common h=±1, the signal depends only on hθ. Equal blank levels for the two settings are physically possible with vacuum background. Then (h,θ)=(1,1) and (−1,−1) have identical transcript laws under all adaptive selections of these two rows and blanks. The sum of the two endpoint losses is at least two pointwise, so minimax risk is exactly one by returning zero. More generally if an independent orientation calibration has laws P and Q at these hypotheses, the common-part lower bound is 1−TV(P,Q). A uniform risk below 0.07 requires TV>0.93 for that additional record when the main readout remains identical. This obstruction is specific to this calibration class.

## OPEN · Scope

The guarantee removes trusted coherent source pilots but assumes an oriented, phase-stable receiver and known normalized overlap ratio. Test an independently priced orientation reference and ratio uncertainty next. The advantage is over separate ideal marginals. No advantage over every signal-plane strategy, many-body witness, or hardware validation follows. Priority and independent proof review pending.
