# CLOSED · Match the time moments of two serial taps

## Record check

[587-1](../phase-587-frequency-distortion/FINAL-MEMO.md) reopens for structured drift. [392](../phase-392-balanced-drift/FINAL-MEMO.md) balances composite exchange slots. Here the measured areas remain unknown and distinct. [Search limits](bibliography/README.md). Envelope family, gap and error allocations chosen after design. Priority open.

## ATB1 · PROVED · Optimal normalized quadratic load

In consecutive disjoint slots i=1,2 let the electron drive be X_i p_i(t) with unknown nonnegative area X_i and known normalized nonnegative shape p_i. Write μ_i, σ_i>0 for center and standard deviation (only the latter must be positive). Before both slots fix signed sensor multipliers w_i. A common time-dependent transfer g yields

    Z = 2X_2 E_2[w_2 g] − X_1 E_1[w_1 g],

where E_i integrates against p_i. The desired output for every affine g and all independently varying areas is g(t*) (2X_2−X_1). Equating coefficients for g=1,t gives necessary and sufficient conditions E_i w_i=1, E_i[t w_i]=t*. No future bit or estimate of g enters.

For fixed t* the unique minimum L²(p_i) weight up to null sets is

    w_i(t)=1+(t*−μ_i)(t−μ_i)/σ_i².

Any feasible difference is orthogonal to 1 and t, so the squared norm is at least 1+(t*−μ_i)²/σ_i² with equality exactly here. Minimize the maximum of the two normalized loads by choosing

    t*=(σ_2 μ_1+σ_1 μ_2)/(σ_1+σ_2).

Indeed |μ_2−μ_1|≤Σ_i |t*−μ_i| gives a lower bound on the maximum standardized shift of (μ_2−μ_1)/(σ_1+σ_2), attained uniquely at this point. This prices normalized squared weights, not total physical power or the variance of arbitrary colored noise. Nonnegative weights cannot work on separated slots because their normalized centroids remain in disjoint intervals.

## ATB2 · PROVED · Padded shapes within the existing schedule

In [DSR3](../phase-581-dispersion-slew/FINAL-MEMO.md) nominal units let H=5·10⁸ and L=A+H per nominal area A. For A≥H use the convolution of two centered probability boxes of widths A,H translated to the slot center. For A<H use two widths L/2,L/2. Multiplication by A gives respectively a unit-height trapezoid with slope magnitude 1/H on ramps or a triangle of peak 2A/L and slope magnitude 4A/L²≤1/H. This spreads short pulses over their padding. A common dilation in [1−10⁻⁷,1+10⁻⁷] stretches the shapes and areas as before. Unknown factors in [0,1] multiplying each drive preserve the amplitude and slew caps. Require the normalized schedule known to the tap, including relative gap timing. Common affine changes of the time coordinate preserve the weights.

For actual slot lengths L_i the variance is the sum of squared actual box widths divided by 12, hence ≥L_i²/24. Fix inter-slot gaps between 10⁶ and H−50 in actual units within existing non-delay allowances, assuming other operations fit. Since L_1+L_2≥2H(1−10⁻⁷), the center separation is at most L_1+L_2. Therefore the standardized shift is ≤√24, each squared load ≤25, |w_i|≤13, and |w_i'|≤24/L_i. A slot used in two comparisons drives separate banks. Including signed leg factors −1 and 2, peak weight is ≤26 and within-slot slew below 10⁻⁷. Between the two legs linearly interpolate the signed coefficient across the gap where the drive vanishes, with slew ≤39/10⁶. The first and last weights can be preset and left in place at zero drive. No extra electron interrogation is used. This prices the multiplier, not an unrestricted control circuit.

## ATB3 · CONDITIONAL · Curvature, errors and readout

For each pair assume a shared twice continuously differentiable gain with g(t*) in [0.99,1.01], |g|≤1.01 and |g''|≤10⁻⁴⁵ in inverse squared graph time. Taylor expansion around t* cancels the first derivative by ATB1. For a pair spanning time D the weighted remainder in each normalized leg is ≤13 D² sup|g''|/2. Allow at most 10⁻²¹ further absolute error per normalized effective gain including waveform and weight imperfections. The [check](checks/balance.py) bounds D<660·10⁹ and X_1+2X_2<868·10⁹ even at the longest pair. Consequently

    |Z−g(t*)(2X_2−X_1)| < 4·10⁻⁹.

Under [FDM2](../phase-587-frequency-distortion/FINAL-MEMO.md) frequency and independent probe assumptions this gives exactly its fine displacement contract. Use identical sampled frequency on both legs with Hamiltonian ω times the signed weighted drive times the excited-state projector, including transfer g. These operators commute in time. The [receipt](experiments/balance.txt) prices the peak coefficient before gain. Keep the coarse clock reference, yield, nondisturbance, error and readout requirements of BPM3. These imply the same decisions. The gain need only be affine for exact cancellation of its slope, but arbitrary unknown changes in the drive shape are excluded. Physical synchronization to the required tolerance remains unverified.

## ATB4 · NO-GO · Two limits of balancing

First, for independent additive gain functions bounded in modulus by ε the worst displacement for any fixed weights is exactly ε(X_1 E_1|w_1|+2X_2 E_2|w_2|), by taking signs aligned with the signed legs. This is at least ε(X_1+2X_2) for normalized weights, strictly greater when a nonzero-area leg changes sign on positive weight. Thus the worst-case innovation cannot be removed by this linear scheme.

Second, if each normalized shape may vary over all densities on its interval, exactness even for constant gain forces w_i=1 almost everywhere by testing normalized indicators. The resulting first moments cannot coincide. The same argument works locally for arbitrary small smooth zero-integral perturbations of a strictly positive interior shape: orthogonality to every such test forces a constant distribution there. This obstruction is independent of the amplitude budget whenever such perturbations are admissible. The small-error sensitivity of the monitor and its sensitivity to the signal cannot be assessed separately from waveform restrictions.

## OPEN

Can redundancy across taps identify shape and transfer mismatch without an equally precise external reference? Derive a lower bound under a specified noise covariance or construct a jointly identifiable reference channel.
