# CLOSED · An occupied lead as a clock standard

## Record check

[716-1](../phase-716-clock-menu-cost/FINAL-MEMO.md) uses known timing. [498](../phase-498-edge-registration/FINAL-MEMO.md) uses arrival edges. Here only a final bit is read. [Search limits](bibliography/README.md). The fixed-pole obstruction and amplitude gauge were selected during analysis. No priority claim.

## BCC1 · PROVED · Calibration with tracked poles

Use [716](../phase-716-clock-menu-cost/FINAL-MEMO.md) with the same positive-energy disk, known carrier L, fixed templates, and predictable slopes and intercepts of [714](../phase-714-filtered-dot-risk/FINAL-MEMO.md). Fix an unknown constant α in [a,1] with 0<a<1 sufficiently near one. A nominal waveform u becomes u(t/α) and physical pole times are ατ_i. This assumption models an exactly known ratio of filter times to the controller time unit. The command amplitude and its conversion to coupling in physical units are known. The source and aperture do not dilate. The actual coupling is c(t/α) by substitution. Leave command slew slack by using nominal bound aS. Every exact reset is preserved and the remaining aperture is idle.

Every source-off probability before readout is (1−exp(−αE))/2 where E=∫c² in nominal time. This follows from the real-kernel half-line identity in [713](../phase-713-slew-noise-transition/FINAL-MEMO.md). Select three blank commands with energies 0,E,2E by scaling a fixed reset pulse, choosing E>0 small enough for all caps. Draw labels privately and uniformly after the current nuisance is fixed. In n shots estimate each loaded-minus-empty difference by averaging three times the click times the corresponding signed indicator. Let H be the realized average slope. As in FDR1 the two estimates have mean squared deviations ≤9/n from the random targets H(1−exp(−αE))/2 and H(1−exp(−2αE))/2 by conditional centering.

The first target exceeds or equals b=η₋(1−exp(−aE))/2>0. Floor its estimate at b and divide the second estimate by the floored first. The exact ratio is 1+exp(−αE). The absolute ratio error is bounded by the sum of the second error and twice the first absolute error, divided by b, by subtraction and contraction of flooring. Clip to the possible ratio interval and invert. The inverse derivative is bounded by exp(E)/E. Thus

    sup E[(α_hat−α)²] ≤ 90 exp(2E)/(n b² E²).

Conversely fix zero intercept and constant allowed slope. For any admissible blank, 0≤E≤TA². The click probability has derivative at most E/2, is ≥η₋ a exp(−TA²) E/2 and has complement ≥1/2. Zero-energy trials are identical. The Bernoulli divergence bound from SNT2 therefore gives conditional KL ≤C|α−α'|² uniformly. With n adaptive blanks take interior parameters separated by c/√n with c sufficiently small to fit the interval and keep total variation ≤1/2 by Pinsker. Nearest testing yields squared error at least c²/(16n). Hence estimating the clock itself to RMS tolerance ε/L costs order L²/ε² from blanks alone. This does not lower-bound the number of dedicated blanks in joint estimation.

## BCC2 · PROVED · End-to-end phase rate

With the dyadic spacings of MTC2, n calibration shots and M additional shots, the complex squared risk is at most

    min(4,C [ L²/n + L^(4p)/M ]),    p=m+2.

In particular the same minimax order min(1,L^(4p)/N) holds with N total shots, for example by equal splitting when N≥2. For N=1 use zero. The lower bound follows by fixing α=1 and using MTC1 with H(L)≤2. This includes calibration choices since blanks carry zero phase divergence.

To prove the upper bound, apply the dyadic rule to α_hat L. Increase the fixed lower band edge by 1/a if necessary. Select the grid using the estimate only. The leading determinant for the first and third pulses is continuous jointly in nominal spacing, scale and the independent angle, since the physical knots, pole times and integrated attenuations vary smoothly. At the original spacing and unit scale it is a nonzero constant times the sine, as in CLK2. Shrink the spacing neighborhood and scale interval once so that the scaled rows evaluated at the estimate have a uniformly bounded inverse whenever the estimated sine magnitude is ≥1/4. The dyadic selection gives ≥√2/4. The expansion remainder remains uniform by compactness and explicit finite pulses.

For clarity the exact scaled response is Lipschitz in α with constant O(L), including its diagonal. In nominal coordinates the overlap with j=f,g is

    α ∫ c(s) exp(−α∫_s^T c²/2) j(αs) exp(iLαs) ds.

The amplitudes and their α derivatives are piecewise smooth with matching derivatives through order m and uniformly bounded cell derivatives through order p. Integration by parts p times as in CLK1 bounds each overlap by O(L^(−p)). Differentiation also gives an amplitude multiplied by iLs, retaining the same matching after removing L. Hence the derivative is O(L^(1−p)). Products scaled by L^(2p) have the asserted derivative. The known blank loading function is uniformly Lipschitz as well.

Use two on/off pairs and a loaded and empty reference blank as in FDR1, six private arms. Choose the reference at fixed nominal energy E. The two signed mean scores deviate in mean square by O(1/M) from H' times the true excesses, where H' is this block's realized mean slope. Dividing the reference signed mean by (1−exp(−α_hat E))/2 and clipping gives slope error of mean square O(1/M+1/n) by BCC1 and the positive denominator. These bounds hold by conditional martingale differences even when drift responds to the first block. True excesses are O(L^(−2p)). Divide by clipped slope, multiply by L^(2p), subtract the estimated diagonal and invert the estimated rows. The scaled score error contributes O(L^(4p)/M+1/n) to mean square. Replacing true responses by estimated ones contributes O(L²/n) by the derivative bound on the selected grid, uniformly over all grid choices. Project onto the disk. This proof needs no event on which the actual clock avoids every lock.

## BCC3 · NO-GO · Two independent failure mechanisms

**Unknown absolute coupling gain.** If actual c is also multiplied by unknown g>0, every real source-off experiment depends on α and g only through αg². Two distinct nearby scales and compensating gains in the permitted interior have identical adaptive blank laws by induction. The occupied lead supplies a time standard only relative to a calibrated coupling. This says nothing about using source-on information to break the ambiguity.

**A fixed physical pole.** Keep instead the first positive pole at known physical time τ while stretching the input u(t/α). Require exact reset of that stage by T for all allowed α with no feedback inside a shot. Its terminal value is

    α exp(−T/τ)/τ ∫₀ᵀ exp(αs/τ) u(s) ds.

If zero throughout an interval, the integral is an entire function vanishing identically. Derivatives at zero annihilate every polynomial moment, forcing continuous u=0 by polynomial density. Thus no nonzero first command is robustly admissible. With only binary feedback the same holds inductively because zero commands reveal no scale. Even almost-sure guarantees for randomized policies imply the obstruction by intersecting the full-measure constraints for a countable dense scale set at fixed nuisance and using continuity. This obstruction depends on exact per-stage reset and an open continuum of scales.

## Next dependency

Allow residual loading or a measured reset operation for fixed physical poles. Quantify how much inter-shot memory and independent gain calibration can be tolerated before claiming a finite shot advantage.
