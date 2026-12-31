# CLOSED · Simultaneous alignment and calibration

## Record check

[478-1](../phase-478-core-scan/FINAL-MEMO.md) reopens with an unknown fixed shift. [Search](bibliography/). Priority OPEN. The five covers per zero, .96 deformation floor, timing accuracy and count thresholds were chosen after design. The first combined bound .102533 used the worst edge mean sixteen times. Separating the four outermost scans suffices.

## SAL1 · PROVED · A search over all starts with simultaneous safety

Keep the CSC1 unit real g, peak A, slew 15000, θ=5 and b=.0001, but supply no location. Take 16000 direct independent coordinates of density g². Search starts x in [0,.94] such that all observations lie in the closed interval from x to x+.06 and every one of the CSC1 translated scan windows contains at least 17 observations. These are the two blocks of length .03 with centers 225+50j millionths into each block for j=0 through 591, half-width 120 millionths. Abstain if empty. Otherwise choose the smallest feasible x. Each window condition is a finite union of closed intervals in x by taking intersections for subsets of 17 observations. Thus this minimum exists and is measurable. Equivalently sweep the window endpoint events, counting entering points before removing departing points at ties. This uses no extra physical samples.

Call a start safe if its exterior mass is at most ε=.00055 and neither translated core (first through last center of each block) contains a zero of g. To control all data-dependent choices first apply the continuous distribution function to each direct draw. These transforms are independent uniforms by the quantile identity, including when the density has gaps. Every interval containing the observations covers mass at least their transformed range. For n draws the probability that this range is below 1−ε is

    (1+(n−1)ε)(1−ε)^(n−1).

Indeed integrate n times the (n−1)st power of min(1−ε,1−u) over the minimum u. This handles all translates at once.

Next consider the deterministic compact set of starts with exterior mass ≤ε. If empty the range bound suffices. Otherwise its extreme intervals overlap in mass at least 1−2ε and hence in length at least (1−2ε)/A². The start spread is below .001. For each block the cores therefore share an interval, since their length is .02955. There are at most two fixed witness zeros per block that detect any zero-bearing core. If a common-core zero exists take it alone. Otherwise take the last zero to the left and first to the right of the common intersection, when present. They exist on the corresponding closed sides by continuity, and any core reaching any zero must reach one of these witnesses. This selection depends only on the true g.

For any such witness within a selected core a scan center is within 25 millionths. Regardless of alignment this scan lies inside one of five fixed enlarged intervals of radius 125 millionths centered at offsets −20, −10, 0, 10, 20 millionths from the witness (clip at the aperture). Integrating the squared Lipschitz cone at the witness bounds each expected count by

    n·2R·15000² (R²/3 + .000020²) < 5.1,   R=.000125.

Hence the probability any eligible zero-bearing start passes is at most 20 exp(17−5.1)(5.1/17)^17 by the CSC1 binomial bound. Combining with the range bound, unsafe selection has probability below .005714. This avoids treating a selected alignment as independent validation.

## SAL2 · PROVED · Thermal estimates after selection

For any safe start repeat [CSC2](../phase-478-core-scan/FINAL-MEMO.md) on the chosen intervals with 42000 independent balanced trials per block, the two-harmonic NIC2 modes and estimates .134 and .040 for equal and unequal estimated signs. Translation preserves nominal cost by Fourier modulus. With D=.06A−(1−ε)/A, t=.000225 and r=.0003, the oriented overlap lower bound .67−11D−2A·1720t²−1/9999 still exceeds .63. Exterior omission costs at most √ε/4+ε/4 by orthogonal truncation. Thus on correct signs the error is at most

    3.5·.49(D+2Ar+8At) + √ε/4 + ε/4 + .010 < .039012.

Only subsequent independent trials enter the sign bound .085197, which holds conditionally for every safe alignment. Over the full class the probability of returning an estimate with absolute error above .04 is below .090911. This is unconditional and permits abstention.

## SAL3 · PROVED · Continuous availability and timing

For the availability guarantee assume some fixed unknown start y in [0,.94] such that g vanishes outside the corresponding .06 interval and g²≥.96 times the translated nominal trapezoid density there. This includes continuous shape variation: on the flat interiors replace A by A times one minus a small smooth nonnegative bump factor, and compensate the lost squared mass with a small smooth positive bump strictly inside a sloping ramp. Both amplitude and slope have strict upper slack on the latter compact support, and continuity of the compensating mass gives exact normalization for sufficiently small perturbations. No intensity samples beyond the stated 16000 are supplied.

At the true start there is no exterior miss. The translated scan means are bounded below by .96 times nominal. Four outermost scans use the integrated ramp bound of CSC1. Twelve further scans touching ramps use the bound at 275 millionths, and all remaining scans are flat. The lower-tail union at count 16 gives probability below .002689 that the true start fails. Existence of that feasible start suffices for a return.

Moreover, except with probability at most

    2 exp(−16000·.96 A²·.0002³/(3r²)) < .000917,

both outermost strips of width .0002 receive a direct observation by integrating the squared ramps. Any length .06 interval containing the sample then starts within .0002 of y. Consequently the probability of abstention, location error above .0002 or thermal error above .04 is below .094517 in total. At each shift the original opposite relative signs still have identical direct density and J separation above .08 by IAC2. Even unlimited direct coordinates alone incur worst combined failure at least half on that pair.

The [rational check](checks/align.py) uses the CSC bounds on exponentials. The [receipt](experiments/align.txt) lists outward millionths for deterministic cost error, unsafe selection, true-start rejection, timing miss, uniform false output and combined failure.

## OPEN

This locates a repeatable device pulse relative to a common clock, not an individual electron in a single shot. Independent shot jitter destroys the common support argument. The .96 floor is a sufficient availability condition, not a certified property of arbitrary g. Peak and slew, ideal direct draws, auxiliary coherence and readout remain assumptions. What survives time-tag uncertainty or independent jitter?
