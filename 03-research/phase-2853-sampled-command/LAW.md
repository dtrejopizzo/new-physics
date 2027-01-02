# Quantized cubic command table
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2852](../phase-2852-balanced-ramp/LAW.md), [2851](../phase-2851-filtered-drive/LAW.md). Reopen 2852-7 for sampled coefficients. Post-design change after the unrounded 656-cell test gave 364.051 ppm upper bound: round controls to 24 fractional bits and repeat both grids.

## SC2853A · CONDITIONAL · Playback
Keep BR2852A, including its precursor, relaxed filter and common timing shift. Assume ideal cubic interpolation between timed knots, with one-sided derivatives at knots. No independent jitter or additional interpolation distortion is included.

## SC2853B · PROVED · Construction
Take the forward Bernstein command polygons of BR2852B, first the 24 corrected cells at rate 1280 then the remaining 158 uncorrected cells at rate 160 in reverse storage order with vertices reversed. Bisect the latter until rate r. For local coordinate s from zero to one and segment u, store the cubic Bernstein controls

    u(0), u(0)+u'(0)/3, u(1)−u'(1)/3, u(1).

These match values and slopes before rounding by the Bernstein derivative formula. Round components to nearest multiple of 2⁻²⁴ with ties to even. Shared endpoints remain shared and exterior zeros remain zero. Slope jumps are permitted. The [script](checks/control.py) generates the controls w inside cubic from the base table and correction.

## SC2853C · PROVED · Error
For degree K=16, elevate cubic controls w_i by multiplying the Bernstein expansion by (s+(1−s))^(K−3). This gives coefficient j equal to the sum of w_i times binom(3,i) binom(K−3,j−i)/binom(K,j), with impossible indices zero. Subtract from u coefficientwise. Nonnegative basis functions each integrate to 1/(K+1), so the sum of residual Euclidean norms divided by (K+1)m bounds the time integral on a rate m cell. The replay rounds square roots upward and checks both cubic and physical derivative by subdivided convex hulls. Continuity extends the derivative cap to a global Lipschitz bound.

## SC2853D · PROVED · Transfer
For identical uncertain filter parameters the difference is convolution of the command error with a positive exponential of unit integral times the static gain. Translation leaves whole-line L¹ unchanged. Thus even including the tail its cost is at most (1+10⁻⁶) times C's sum. Apply [GD2844D](../phase-2844-guard-clock/LAW.md) with the same 1.265 conversion as FD2851, adding this once to BR2852F. No derivative estimate on rounding error is needed for this step.

## SC2853E · NUMERICAL · Resolution
[Replay](experiments/control.txt), final two lines. Both grids pass 31 and 3515. At r=320 the total upper estimate 521.189 ppm is inconclusive. At 640 the command integral is below 8.530 ppm and the combined bound below 364.064 ppm. These are sufficient tests only.

## SC2853F · CONDITIONAL · Decision
Since 364.064 < 365, [CS2848](../phase-2848-coupled-slopes/LAW.md) retains squared risk below .002021337 with 45000 targets, 45000 standards and 10000 monitors in its matched thermal comparison. The 656 cells require 10496 scalar controls without deduplication. Peak 31 also bounds the stored Hermite interior coordinates by 31+3515/(3·640)+2⁻²⁴ via the original endpoint caps, so signed 32-bit words suffice.

## SC2853G · OPEN · Bottleneck
For 2 ps, 632 ordinary cells last 3.125 fs and 24 edge cells last 1.5625 fs. A serial implementation updating every edge cell needs 640 trillion updates per second locally. This is a schedule, not a lower bound on all realizations. Half-power frequency alone does not certify it. Test a uniform slower edge grid with the same physical length and response allowance. Neither macroscopic gain nor experimental feasibility follows.
