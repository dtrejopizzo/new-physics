# One prior across separated bands with unrestricted pulse feedback

## Record check

[737-30](STREAMS.md) used capped potential streams. Here we replace both the prior and the comparison. Combine [pairing](CHAIN.md), [affinity](FOUR.md) and a continuous score on the leftover segments. See [search limits](bibliography/README.md), [check](checks/cross.py) and [receipt](experiments/cross.txt). All design constants and interval endpoints were selected after exploratory floating point searches. The initial projection calculation discarded unmatched mass and fell short near 4.2. A .005 score floor also failed certification on the remaining negative gap. Priority OPEN.

## FBR43 · PROVED · Common distribution and uncapped controls

Use the [strip coordinates](STRIP.md) C+sV+tU with independent fair sign and uniform t on [−1,1], now with

    C=(.0005,.9495,.7185,−.04694)
    V=(.00000714,.0495,−.10398,.03514)
    U=(.0000351,0,.0261,.33706).

The four checked endpoints imply feasibility by convexity. For 100000 trials every initial private lottery supported on

    [−10,−2.48] ∪ [−.80,10]

followed by arbitrary feedback among all four pulses at its selected frequency has integrated squared disk risk above .01713. Thus its worst risk exceeds the FBR4 upper .017022. The distribution is fixed before the lottery. The result even allows feedback in detuning within one preselected certified cell of width .01. It does not cover arbitrary switching between cells.

### Score component

Condition on the initial cell and reveal s. Write g=C₁, h=V₁ (zero-based), and use subscript * for the last two entries. For an interval of t with center c and half-width d, let t=c+dx with x uniform on [−1,1]. Let I bound the full Fisher information in t by 100000 times the greatest single-trial squared slope divided by Bernoulli variance. This follows by summing orthogonal conditional mean-zero likelihood scores, including the independent seed. With any scalar target projection along unit f and absolutely continuous weight w vanishing at both endpoints, integrated projected risk is at least

    (d f·U* E[w]/(g+sh))² / (E[(w')²]+d² I E[w²]).

Indeed multiply the estimation error by w times the x likelihood score plus w', integrate by parts in each finite history, and apply Cauchy–Schwarz. The cross term in the denominator vanishes by conditional centering. Disk projection bounds estimates. The weight 1−x² has moments E[w], E[w²], E[(w')²] equal to 2/3, 8/15, 4/3. The plateau of height one tapering linearly to zero over .3 at either end gives .85, .8, 10/3.

Use the parabola with d=1 along U* on the plain cells. On all other cells use the plateau with d=1 perpendicular to e defined below.

### Paired component and unmatched tails

Choose b from the code by linear interpolation at the cell midpoint between quarter-grid anchors in thousandths. Write a=1−|b|, W=V+bU. Pair the two inputs C+tU±W for t in [−a,a]. This translates the two sign strips without changing density. Reveal pair membership and t but hide the sign within a pair. Its projected target half difference along e is

    m − t h e·U*/(g²−h²),   where m e=(gW*−hC*)/(g²−h²), ||e||=1.

Apply the FBR5 squared-affinity lower bound to this component in each of 16 equal bins. Use the minimum positive projected difference in the bin and the largest standardized shift q over rows, bin and cell. The contribution is a/16 times the squared difference times (1−.502q)^200000 per bin. The unmatched part for each sign is one interval of half-width |b|, mass |b|/2. Reveal its sign and apply the parabolic score there along e. Add these losses and the perpendicular score, since the two projections decompose the loss even when the oracles differ. This accounts for every prior mass once per projection.

### Enclosures

Use the FBR7 row allowance 4·10⁻⁷ plus squared cell width divided by 32 for linear interpolation. Subtract three allowances from center probabilities after minimizing over t in the relevant interval. Add the allowance times the last-three-entry one-norm to absolute slopes or shifts. Endpoint maxima suffice by convexity of squared numerator over positive concave Bernoulli variance below half load, as in FBR5. The check tests the small-shift condition. Decimal precision and row generation follow FBR7. For subsequent operations probabilities exceed .0001, m exceeds .1 from its first coordinate, gain exceeds .89, and all score denominators exceed one. Even 10⁻³⁰ absolute arithmetic error per elementary expression amplified by 10⁸ for reciprocal sensitivity, 200000 for powers and 10⁵ for summation costs under 10⁻¹¹. The smallest covered receipt exceeds .0171348. The gap has only a .0043 plain floor here.

Consequently a lottery assigning at most .008 probability to the open gap still loses, since .992·.01713+.008·.0043>.017022. Length coverage alone does not bound this probability. Next test whether nonlinear sign discrimination defeats this very law in the gap before attempting a different common prior.
