# CLOSED · Finite memory and four threshold bits on a filled line

## Record check

[700-1](../phase-700-filled-rail-score/FINAL-MEMO.md) admits finite-time filtering and saturation. [Search](bibliography/README.md). The first estimate using only one derivative gave a sea bound .025 and a sufficient three-count overflow design. The second derivative and binary design below supersede that exploratory calculation. Filter widths and energy floors chosen during analysis. [Checker](checks/filter.py) adapts the phase 700 polynomial integrals with [receipt](experiments/filter.txt).

## FSF1 · PROVED · A delayed contraction

Use time units L and frequency units 1/L. Require the two incoming components of each stream including shifts to lie in [56,U], U finite and known. This stronger band condition replaces the floor 25. The source class with both bin probabilities ≥.30 is nonempty for sufficiently large U by the truncation and translation argument of FCL2. Let ρ be the probability density proportional to sinc(x/2)^8, sinc z=sin(z)/z. Define the frequency transmission amplitude

    F = 1_[16,U+40] * ρ.

It lies in [0,1]. Since sinc(x/2) is the characteristic function of the uniform distribution on [−1/2,1/2], the inverse transform of ρ is supported in [−4,4] by eight convolutions. The impulse response of F has that same support bound by the convolution theorem. Delay by four and shift the output clock accordingly. The resulting signal kernel uses only the preceding eight time units. Both time bins together need input only on [−5,5] in the original clock, with last output at 5. This is a causal signal response with finite observation duration.

For a precise quantum model, buffer that input interval and compress the convolution to the two output bins, obtaining a contraction T. A vacuum ancillary port gives the output row [T, sqrt(I−TT*)], a coisometry preserving the CAR. The complementary row can be obtained by the block unitary dilation of RPA1 with domain and range spaces interchanged as needed. This realizes a block measurement after the buffer fills. It assumes arbitrary passive mode processing, an empty port and no processing-time bound. No continuous real-time vacuum completion or finite circuit synthesis is claimed.

The normalizer of sinc(z)^8 in the variable z=x/2 exceeds 1/2 by integration over |z|≤3/4 using sinc z≥1−z²/6. Hence the two-sided tail at x≥8 is bounded by δ(8/x)^7 with δ=4/(7×4^7), integrating |z|^(−8). Thus 1−F≤δ on [24,U+32], F≤δ below 8, and F(−x)≤(δ/128)(16/(16+x))^7 for x≥0. Perfect negative-frequency rejection is impossible for a nonzero compact-duration integrable convolution kernel since its transform is entire.

## FSF2 · PROVED · Occupied leakage on the finite observed region

Write χ for the two time bins of combined length one, and F also for its full-line Fourier multiplier before delay. Use [700](../phase-700-filled-rail-score/FINAL-MEMO.md) with vacuum ports as above. On the retained space the background is block diagonal with factors χFQ and χFMQ times their adjoints. Here Q fills negative frequencies and M is the actual phase multiplier of [698](../phase-698-causal-phase-line/FINAL-MEMO.md). The squared Hilbert–Schmidt norm of χFQ is the integral of F² over negative frequency divided by 2π by the time-frequency kernel. The tail gives at most (δ/128)² 16/(13×2π)<10^−12. Without time restriction a global trace bound of this kind would be invalid.

Split χFMQ at frequencies zero and 8 immediately after M. The negative part has Hilbert–Schmidt norm below 10^−6 by the preceding estimate and contraction. The middle part has norm ≤δ sqrt(.14)≤δ by FRSQ3. For the high part, dropping χ and F, its squared norm is

    (1/(2π)) ∫_{ν>8} (ν−8)|hat H(ν)|² dν ≤ 27 ||H″||₂²/(256×8³×2π),

where H is the scalar multiplier M−1. This follows from the kernel of MSP3 with shifted output threshold and maximization of (ν−8)/ν⁴ at 32/3. By the pulse convolutions of CPL1 and the exact squared derivative integrals of the ten commands, ||φ′||₂²<1.16 and ||φ″||₂²<1.06. The exponential derivative gives ||H″||₂²≤1.06+.801²×1.16<1.81. The high part therefore has norm below .0079. By the triangle inequality the total background trace is below

    τ=64×10^−6,

including both rails. This is an expected particle count on the observed cells, not a probability conditional on a click.

## FSF3 · CONDITIONAL · Thresholded score and finite risk

Use two analyzer ports times two bins. Retain one bit per cell indicating any arrival. Score all four bits with the signed vectors of phase 700 and perform no selection. Before thresholding the covariance is background plus one rank-one packet term with norm at most one. The exact law follows from FRSQ1 with the new compressed covariance. The unthresholded balanced mean still has zero background contribution since the background is rail diagonal. Its second moment formula need not be that of the single populated background rail.

In the eigenmode representation the total arrival count N is a sum of independent Bernoulli variables. The largest eigenvalue is at least the trace of the rank-one term by testing its direction, so all other eigenvalues sum to at most τ. Thus N≤1+Z in this coupling with E Z≤τ and E Z²≤τ+τ². Replacing individual cell counts by bits removes at most (N−1)_+≤Z counts. It costs at most (5/4)τ in mean vector norm before weighting. The thresholded second moment is at most (25/16) E N²≤(25/16)(1+3τ+τ²). This includes simultaneous arrivals in opposite ports and saturation within a cell.

On the reference rail the filtered vector differs by at most δ from the unfiltered input. On the driven rail within the pass region the same error bound applies. Outside it, each of the lower and upper spectral tails is at most C/32³ by the threefold Sylvester estimate of MSP1, with C=.801×15/(4×.19996)+3×.801²+.801³. For the upper tail reverse the generator sign, placing input below U and output above U+32. No input derivative is required. Expanding the cross term as in MSP2 and using contraction on the unchanged factor bounds the normalized total error by

    ε=.000048+2δ+2C/32³+τ < .001248.

With FRSQ4's μ=.187 and weight cap 40/31, use FRS2 with bias (5/4)(3/32768+(40/31)ε) and variance proxy (25/16)(40/31)²(1+3τ+τ²). The checker bounds normalized joint mean square error by .009337. Thus the energy-shift RMS is below .10 ℏ/L using 50000 fresh signal and 50000 fresh reference shots with stable common drift, the same lock box, ten settings and high pre-gate capture. The bound counts injections only. Four threshold bits require separate cells or reliable reset between bins. No temperature, dark counts or shared memory across shots are included.

## OPEN

Price finite mode rank, physical processing time and availability of the empty port. The continuum buffer is an ideal instrument. A finite impulse response does not imply a finite number of modes.
