# Trading pole rate for a uniform command clock
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2852](../phase-2852-balanced-ramp/LAW.md), [2853](../phase-2853-sampled-command/LAW.md). Reopen 2853-7 by changing the pulse, not by dropping alternate knots. Exploratory cyclic projection of cumulative weights onto endpoint slew slabs with target 3495, relaxation 1.65, followed by rounding and a last-weight zero-sum repair. The initial 380 proposal exceeded the coefficient screen. The 460 and 480 trials missed the preliminary budget screen. A unit-relaxation retry at 420 failed the correction hull screen. These are design notes only, no impossibility or optimality inference. The certificate starts from the frozen integers.

## UC2854A · CONDITIONAL · Contract
Use SC2853A with p=500 instead of 380, the same normalized guard, static gain and relative pole errors, translation and other allowances. Require a knot every T/640 throughout, including the precursor. Assume ideal interpolation and exact relative timing.

## UC2854B · PROVED · Zero-area replacement
Use BR2852B with x=640t+4−i, i=0,…,11. The ten weights in units of 10⁻⁷ are

    0 1001420 -6289393 7538166 2417825 -4609848 -2748002 2689831 0 1

They sum to zero. Each contributes (1/6+2/3+1/6)/640 times its value to the integral, with zero value and derivative outside its three cells. Thus the primitive still vanishes outside [−1/160,2/160]. The inverse command for delivered vector g remains g+g'/500. This is the intermediate ideal command only.

## UC2854C · NUMERICAL · Continuous stage
The [check](checks/control.py) bisects twice on each of the first two base intervals and prepends four zero base cells. It adds the inverse spline before testing the command and its derivative on Bernstein hulls. BR2852D–F apply unchanged because the support, correction magnitude below one and axis are preserved and the rate is replaced throughout the derivative and integral calculations. The correction charge is below 125.374 ppm and the pre-interpolation bound below 330.792 ppm. Earlier diagnostic lines concern the inherited base alone.

## UC2854D · PROVED · Playback
Apply SC2853B–D to all 12 corrected and 158×4 remaining cells. Each shared value rounds identically at 24 fractional bits. Cubic endpoint derivatives may jump. Degree elevation bounds the integrated difference by the sum of control residual norms divided by 17·640 over all cells. The uncertain positive filter has unit mass before gain, so add at most 1.265(1+10⁻⁶) times this sum after division.

## UC2854E · NUMERICAL · Certificate
The [last line](experiments/control.txt) gives 644 cells and integrated command error below 11.855 ppm, with post-loss response error below 345.789 ppm. Both peak 31 and slew 3515 pass on the rounded cubics. No claim about arbitrary clocks follows.

## UC2854F · CONDITIONAL · Transfer
Under [CS2848](../phase-2848-coupled-slopes/LAW.md), 345.789 < 365 retains the matched risk guarantee below .002021337 for 45000 targets, 45000 standards and 10000 monitors. The margin above 19 ppm is in response units and cannot be spent again as risk reduction.

## UC2854G · OPEN · Physical constraint
At T=2 ps the knot spacing doubles at the edge to 3.125 fs, or 320 trillion updates per second. The nominal pole increases by 25/19 to 500/(2πT), about 39.79 THz. For an available update rate R and nominal half-power frequency limit B, the schedule requires T≥max(640/R,500/(2πB)). For the mixed schedule the corresponding expression is max(1280/R,380/(2πB)) if R limits instantaneous updates. The uniform schedule strictly improves this lower limit exactly when R/B < 1280·2π/500, by comparing the two maxima. Neither limit ensures thermal viability when stretching T. Test the same dilation against the paid thermal model before assigning hardware significance.
