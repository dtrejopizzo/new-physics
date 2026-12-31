# CLOSED · A one-shot statistical obstruction for the trine

## Record check

[739-1](../phase-739-trine-synthesis/FINAL-MEMO.md) leaves equivalent click laws open. [722-1](../phase-722-phase-contrast-optimum/FINAL-MEMO.md) supplies a determinant dual for a fixed envelope. Here one witness works for the whole command class and yields a realizable near-extremal phase in the stated model. [Search limits](bibliography/README.md), [check](checks/response.py), [receipt](experiments/response.txt). The witness was rounded after an exploratory floating point iteration with matrix warnings. All bounds below are independent of convergence. Priority OPEN.

## TRC1 · PROVED · An envelope comparison for a damped capture channel

Keep the [LCD1 disk](../phase-720-low-carrier-disk/FINAL-MEMO.md) and the rested [739 filter](../phase-739-trine-synthesis/FINAL-MEMO.md). Allow every absolutely continuous nonnegative command at most one, zero at both ends, slew at most four. Write c for the pole output, c* for its pointwise upper envelope from the saturated trapezoid, and w_c(t)=c(t) exp(−∫_t^1 c²/2). All smaller loads are allowed. Write v=(f,g) for the real carrier-stripped LCD1 orbitals. Set

    M = [[√.66, −.54/√.66],[0,1/√.66]],    y=Mv,    L=||y||.

For any positive continuous L define J(c)=∫w_c L. A sufficient condition for monotonicity on 0≤c≤c* is

    exp(−||c*||²₂/2) min L > ||c*||∞ ||c*||₂ max L.

Indeed differentiate along any segment with nonnegative direction h. The derivative is the integral of h(s) times

    exp(−∫_s^1 c²/2)L(s) − c(s)∫₀ˢ w_c(t)L(t) dt.

Bound the integral by Cauchy–Schwarz on the unit interval. Bounded profiles justify differentiation and interchange. Here ||c*||∞≤1−exp(−1)<.633 and ||c*||²₂<.113. The bounds .68<L<1.52 below verify the condition. This avoids assuming the attenuated envelope is pointwise monotone.

## TRC2 · PROVED · Physical imaginary contrast

For a single occupation bit, write b for the coefficient of Im z before the common affine readout. Over these commands and arbitrary phase,

    .016871 < sup |b| < .016874.

The lower bound already holds with an absolutely continuous detuning of magnitude below 5.66 and slew at most 500 in aperture units. No phase actuator transient or detuning endpoint condition is imposed.

In PCO1 notation B=∫w_c u vᵀ where u is a unit vector encoding residual phase. Then |b|=|det B|. Since det M=1, the sum of singular values of BMᵀ is bounded by J(c) by integrating the rank-one matrices. Thus |b|≤J(c*)²/4. Conversely choose c* and u=y/L. Now BMᵀ is symmetric with trace J(c*) and diagonal difference and twice off-diagonal

    X=∫w_* (y₁²−y₂²)/L,     Y=∫w_* 2y₁y₂/L.

Its determinant is (J²−X²−Y²)/4. A continuous phase lift exists since L>0. The required detuning is 5−det(v,v')/L² up to the drive sign convention. Its derivative is bounded by ||y''||/L+2||y'||²/L²<500 using the bounds below.

### Enclosure details

Take 6000 aligned midpoint cells. The [721 brackets](../phase-721-local-signal-comparison/experiments/sea.txt) enlarged by one last unit and [738 normalization](../phase-738-matched-plane-risk/FINAL-MEMO.md) give the ideal slope below. The explicit f,g use sinc(x)=sin(x)/x with its continuous extension. The degree-48 series and differentiated series on arguments at most 3 have errors below 1e−36 by the alternating tail including frequency factors up to four. The check pads decimal interval operations by 1e−35 at precision 48. Outside interval operations the series recurrence errors are below 1e−38 by summing the absolute series and its derivative (bounded by 1000 including the frequency factor), with fewer than 500 operations at relative error below 1e−46.

The two envelope Fourier supports and L¹ bounds after normalization give ||v'||<6 and ||v''||<27. The Frobenius norm of M is below 1.62, hence ||y'||<10 and ||y''||<45. The sampled bounds .69<L<1.51 extend to .68<L<1.52 by distance at most 1/12000. The detuning bound follows from the sampled maximum below 5.61 and derivative bound 500.

For any symmetric contraction D, the map y↦yᵀDy/||y|| has gradient norm at most 3 and Hessian norm at most 8/L by the product rule (the reciprocal norm has Hessian norm 2/L³). This covers all three integrands before multiplication by w. With |w|≤1, |w'|≤1.5 and piecewise |w''|≤7.25 from [736](../phase-736-fixed-detuning-band/FINAL-MEMO.md), each second derivative is bounded by 5000. Charge 5000/(24N²) for midpoint integration and 2/N² for the FDB1 midpoint weight error. The computed energy below .112 incurs at most 1/N² plus rounding. The remaining scalar accumulations are bounded by 1e−25 error allowing 1e−35 per step and factors 10⁴ each for summation and amplification. The resulting upper and constructive lower values have slack above 1e−7.

## TRC3 · NO-GO · Reproducing the ideal click laws

Use either nonreal trine direction in [MPR2](../phase-738-matched-plane-risk/FINAL-MEMO.md). Its imaginary slope magnitude is q√3 det(J₀)/4>.022607 where J₀ is the positive-diagonal triangular orbital matrix there. Thus every physical row has less than .747 of this contrast. The filled sea contributes a setting-dependent constant that cancels on the diameter. In particular this argument needs no equality of the sea terms.

Fix common calibration d,η, even disclosed to the simulator. Permit a privately randomized choice of control, followed by any classical binary channel depending on the control and its bit. A binary channel multiplies slope by a number of magnitude at most one. Averaging cannot increase the bound. For any r in (0,1] compare inputs ±ir. The two target click probabilities differ by more than 2rη·.022607 and the simulated ones by less than 2rη·.016874. By triangle inequality at least one input has total variation error above .00515r for η≥.9. This also bounds any simulation of a labelled experiment requiring these conditional rows on demand. Hence no exact simulation of the full trine is possible. The first real row alone is undecided.

This is an obstruction for a continuous family of statistical responses, not a bound on relative Fisher information or an ordering of multi-shot minimax risks. The signal-plane comparator still grants ideal complex selection. Repeated preparations, simultaneous extra counters, precharge and additional information-bearing side channels are outside the one-bit simulation theorem. Next compare calibrated estimation over the full physical control class, retaining background-dependent variance and nuisance fitting.
