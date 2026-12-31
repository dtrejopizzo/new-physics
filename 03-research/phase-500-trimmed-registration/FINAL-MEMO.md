# CLOSED · Registration under gross timing errors

## Record check

[499-2](../phase-499-port-timing/FINAL-MEMO.md) reopens with trimmed registration. [Search](bibliography/). Priority OPEN. Ranks, grid, contamination level and bounds selected after design.

## TRM1 · PROVED · Interior contamination

Keep PTR1 including independent attempts, port-specific stationary translation laws independent of physical time and commands, full timestamps and the [EGR](../phase-498-edge-registration/FINAL-MEMO.md) pulse model. Each port law now has a clean component in ±j ticks (j=6) and an arbitrary translation component of mass at most p=1/250000. The latter can be asymmetric, atomic and unbounded. Use the kth earliest detection in each setting as origin, discard through that rank and fail if unavailable. Take k=3, with 4–6 also evaluated. Use the same 512 bins and 50000 attempts per setting.

Condition on the finite selected times and identities of the discarded indices, including which was kth. The joint product law factors into a lower group, selected density and independent remaining observations restricted above the selected time. The survival rescaling of EGR1 therefore works with 50000−k remaining attempts. Conditional on these origins the remaining law still includes possible contaminants above the threshold.

Replace the bad component at each port by a point mass at zero for comparison of the rescaled means only, keeping the actual origins. PTR1 gives a common convolution for signed and unsigned densities in each setting. At all times the unblurred complex density has modulus ≤17 by the interference product bound (arithmetic mean of path intensities), conjugate averaging and the global STW1 envelope cap. Indeed B≥.998 by integrating |f|² on [0,1], and 1.001²/(.998·.9999·.0592)<17. The unsigned density has the same ceiling. Thus actual complex densities differ from comparison densities by ≤34p each. The normalized bin product mean changes by ≤2·17·34p, below P/20000 for comparison P≥110. The conditional variance proof still applies with the comparison positive weights enlarged by 34p, or directly as follows. Each actual bin mean has modulus ≤ its clean positive integral plus 34ph. Hence the EGR2 linear variance factor c increases by at most (1+34p/10.5)², still below 2.24 since c=34/21+21/34. The quadratic variance uses only the unsigned ceiling.

## TRM2 · PROVED · Two independent rank envelopes

Let Z be the reported rank in ticks relative to the true observed start including clock shift, infinity if absent. Write a=1 for delayed, 2 for reference, n=50000. For x from 0 to 260 set t=a x³/10⁶. Then

    Pr(Z>x+j) ≤ H(x) = min(1, exp(−.9998t) Σ_{i<k} t^i/i!)
    Pr(Z≤x−j) ≤ L(x) = min(1, (.2+2t)^k/k!).

For the first event clean detections through latent x have expected count ≥t by EGR1 with factor 1−p. Dominate from below by Bin(n,t/n), then bound each lower tail term using n−i≥49990. For the second event count all contaminated attempts and clean times through x. The envelope starts at zero with slew ≤15000, so the emitted density at physical normalized offset u is ≤1.01(15000u)², halved for the delayed setting since only one path contributes. Integration through x ticks gives expected clean count ≤2t. The contamination contributes ≤np=.2. Apply the kth factorial moment bound for independent attempts. These inequalities require neither an estimate of the nuisance waveform nor a classification of individual outliers.

## TRM3 · PROVED · Integrated risk

On both ranks in (−j,260+j], the plateau arguments stay valid (offsets between −12 and 272 ticks). For ordered settings A,B define X=max(0,Z_A−j), Y=max(0,Z_B+j). Then Z_A−Z_B≤X−Y+2j. Include the two clean convolution errors as in PTR2. Write f(x) for EGR3 conditional risk with m replaced by 49990 and w replaced by

    12(x+4j)/28000 + 1/20000.

Use the latter perturbation for both mean components by TRM1. The risk is increasing through 260. A bound is f(0) plus the two ordered excesses f(max(0,X−Y))−f(0), because one ordering covers the absolute difference. Charge failure one separately for either rank outside the interval.

For each ordering round X up and Y down on a five-tick grid. Dominate X from above with masses H(x−5)−H(x) at x=5,...,260 and H(260) at infinity. Dominate Y from below by assigning L(y+5)−L(y) at y=0,...,255 and L(0) to a separate lower sentinel. Here H(0)=L(260)=1. The sentinel accounts for Z_B≤−j. Independent quantile coupling is valid because the two settings are independent. Charge one for either sentinel in the ordering, using a union bound. For finite grid pairs multiply the two masses by the ordered excess. This dominates the desired expectation even when an actual good pair couples to a sentinel, as that charge already covers the entire failure. The [check](checks/rank.py) rounds both envelopes upward at scale 10¹⁰, uses the reciprocal Taylor bound for exponentials and rounds risk values upward before taking differences (the rounded function remains increasing).

The [receipt](experiments/rank.txt) lists rank and failure upper millionths. Rank three gives failure below .092310 at .18 radians with 100000 attempts. This covers PTR3 including its exact advance law. Ranks five and six are inconclusive. No optimality of rank three is inferred.

## OPEN

The guarantee is for a repeatable drive with independent timing errors. What operational separation survives against a matched marginal receiver for a genuinely unknown electron family, with this same timing resource?
