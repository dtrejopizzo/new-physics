# CLOSED · Clock registration from the same shots

## Record check

[497-1](../phase-497-registration-gauge/FINAL-MEMO.md) reopens with edge information. [Search](bibliography/). Priority OPEN. Allocation, grid and relative weight estimates are post-design. Keep REG3 including full unclipped timestamps, constant translation, independent repeated preparations, the common bounded-variation phase on the physical aperture (V≤10), unknown d in [.03,.0301] and [PTB1](../phase-496-paired-time-bins/FINAL-MEMO.md) randomized settings. There is no independent phase-path lag. A tick means one millionth of the normalized time unit.

## EGR1 · PROVED · Conditional reuse

Use 50000 attempts per setting with no direct trials. Assign infinity to a missing time. In each arm discard the earliest detection and subtract its recorded time from every other timestamp. Fail on any all-missing arm. Use the PTB2 statistic on [.031,.059] with K=512, m=49999 per setting. Thus each arm has its own origin. Neither the clock translation nor the delay needs to be known.

Let U and D be the reference and delayed minima in ticks above their respective true observed starts y and y+τ. Put H=max(U,D). For 0≤x≤200,

    Pr(H>x) ≤ min(1, exp(−z)+exp(−2z)),    z=x³/10⁶.

Indeed through this edge only the short path contributes in the delayed arm. Random π flips cancel imbalance. With A²=1/.0592, g=.8(986/1014)²/1.061 and l=.96·.9999, the per-attempt density at tick u in normalized time is at least g l A² .998 (u/300)² for reference and half that for delayed, by the nominal linear rise, STW1 and (1−.00086)²>.998. Integration and 1−p≤exp(−p) give the claim including losses.

Condition on the two finite minima and their indices. Ties have probability zero. By factorizing the product law each remaining shot independently has its original marked law restricted to times above that minimum (including infinity), divided by that arm's survival probability. The two arms stay independent. For analysis multiply each remaining score by its own arm's survival probability. This unknown positive constant leaves the estimated argument and zero event unchanged. Above the minimum it restores the original first moment and only decreases the original second moment. Hence PTB2 applies conditionally without treating selected data as unconditional.

## EGR2 · PROVED · Relative perturbation

For H≤200 each physical window starts at y+.031 plus its own nonnegative edge error ≤.0002. The largest endpoint is y+.0592 and the earliest delayed input is y+.0009. Both arms sample the required plateau interiors. Their physical phase arguments differ by at most H ticks. Write P for the positive PTB2 product average with phases removed and R+iJ for the derotated conditional mean after the preceding rescaling.

The maximum product weight divided by the minimum on this rectangle is ≤1.2. Indeed the constant gain and mean efficiency of each setting cancel within its ratio. In units of the corresponding gain times A² the upper weight is ≤1.001² in each, the lower weights are l·.918 and l·.998 by PTB1 and zero-delay intensity. Thus the ratio is ≤1.001⁴/(l²·.918·.998). In particular the maximum is ≤1.2P and half the range ≤.1P. Apply REG1 with the translated weights held fixed, aligning just the phases to the reference. The variation integral costs at most 1.2P·10H/28000. Within aligned bins PTB2 antisymmetry uses half the range. Consequently for H≤x≤200, w=12x/28000,

    R/P ≥ 1−12/K−w,       |J|/P ≤ 1/K+w.

The conditional variance divided by P² is ≤2.24s+Ks² for s=68/(m·.028·110) by PTB2 before replacing P by a bound involving R, since P≥10.5² and c<2.24. The distance from the normalized mean to the complement of the .18 sector is at least

    b(x)=.179(1−12/K−w)−1/K−w > 0

by projection onto both boundary normals. Thus conditional failure is at most f(x)=(2.24s+Ks²)/b(x)².

## EGR3 · PROVED · Paid finite guarantee

Round H up to the next multiple of five ticks through 200 and assign failure bound one above 200. Since f is increasing, the expected bound is at most

    f(0) + Σ_{x=5,10,...,200} (f(x)−f(x−5)) Pr(H>x−5)
         + (1−f(200)) Pr(H>200).

The [rational check](checks/edge.py) replaces each exponential by the reciprocal of a positive Taylor partial sum for its inverse. The [receipt](experiments/edge.txt) gives failure below .079700 for circular error above .18 radians, including missing records. The same success event permits the [CPR3](../phase-492-conjugate-phase-readout/FINAL-MEMO.md) cost tolerance .04. This is a sufficient guarantee on a continuous drive phase, without a macroscopic advantage comparison or arbitrary electron tomography.

## OPEN

What timing jitter can be tolerated when each shot has its own displacement? Negative outliers can move the minimum before the physical edge. The proof uses exact time differences within each setting.
