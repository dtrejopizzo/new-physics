# CLOSED · Learn the angles, then calibrate the residual gain

## Record check

[Mask experiment](../phase-162-phase-demodulation/FINAL-MEMO.md), [bypass](../phase-159-bypass-calibration/FINAL-MEMO.md), [classical floor](../phase-138-finite-memory-gap/FINAL-MEMO.md), [sources](bibliography/), [exact bounds](checks/). Route 162-2 reopens by adapting the measurement stage to an independent pilot stage. Priority OPEN.

## AMK1 · CONDITIONAL · Operating model

Use PDMX1 with independent identically distributed trials, G_B≥0.98 and unknown u_l=E[g C χ_l] for l=0,1,2. Source routing does not change this law. Assume the arithmetic mean of the three moduli is at least 0.96. Each r_l=|u_l| is then at least 0.88. This amplitude condition is stronger than the RMS floor in PDMX2. It includes the ideal DCH3 cancellation example, despite zero unmasked response. Keep all source and measurement choices private and the same trusted operations as in PDMX2.

Use 4000 pairs exclusively for training, 6500 independent pairs for calibration and 39500 pairs for data. On training trials pick the six PDMX1 masks uniformly and form the three sample means of

    8 i^b ω^(−jl) Z

using signed pilot exchange. Their expectations are u_l. Each complex observation has second moment at most 64·0.29=18.56 by PDMX2. Every real unit projection has second moment at most 9.28 since the squared sign is insensitive to the final mask and the two quadratures are uniform. The centered projection has absolute value at most nine.

## AMK2 · PROVED · Alignment error in this model

Let p_l be the unit phase of each estimate, using one at zero. Apply the inverse phases by the right inverse in PDMX1. The compensated complex gain is the mean of conj(p_l) u_l. Write a for its real part and L_l=r_l−Re(conj(p_l)u_l). If e_l is the complex estimation error then r_l times the chord error is at most 2|e_l| by the nearest radial projection inequality. Thus

    E L_l ≤ 2 E|e_l|²/r_l ≤ 2·18.56/(4000·0.88).

For x=0.03 or 0.09 the event L_l≥x requires the estimated vector to lie outside the open wedge centered on u_l with half angle arccos(1−x/r_l). This wedge is the intersection of two open half-planes. Each boundary lies at distance √(2r_l x−x²) from u_l. Thus one of two centered projections must exceed or equal t=√(2·0.88 x−x²). The BPC3 exponential inequality bounds this probability by

    2 exp(−4000 t²/[2(9.28+3t)]).

The two bounds are below 10^(−4) and 10^(−11) respectively by rational lower sums for the exponential. As a≥0.96−mean L_l, convexity of the positive-part square gives

    E[(0.93−a)₊²] ≤ mean E[(L_l−0.03)₊²] ≤ 0.06²·10^(−4)+4·10^(−11).

No independence across fitted phases is used.

## AMK3 · CONDITIONAL · All-run comparison

On calibration pairs use the compensating mask and BPC1 signed deficit H. Conditional on training its mean is 1−a by the signed exchange identity. BPC2 still gives second moment ≤12(1−a) since the diagonal probabilities are unchanged and the instantaneous real compensated gain cannot exceed |g C|. Clip one minus the average deficit to [0.93,1] giving A. Even if a<0.93 the squared clipping error is at most the original squared error plus (0.93−a)₊² by separating estimates below and above the floor.

On data reverse the two unknown sources with private fair probability, conjugating the measured complex coordinate back (negate the imaginary score on reversal). This averages the residual complex gain with its conjugate. Equivalently, without switching the sources, apply the same uniformly drawn [RPL1 permutation](../phase-161-phase-spread-law/FINAL-MEMO.md) to both packets before differential noise and undo it after the compensated segment. Each label is then mapped equally to itself and its complement; apply the correction in **physical** coordinates inside the wrapper. This averages each compensated character with its conjugate. It requires access around the differential segment and an ordering in which the correction is made before undoing the routing. No arbitrary single transposition rule is needed.

Measure the two destructive exchange quadratures equally often. The vector V of six-scaled means has conditional mean a h and total variance at most 24/39500 by BPC2. Given training its centered error is orthogonal in expectation to the independent calibration error. Project V/A onto the unit disk. Combining the preceding bounds, the worst mean squared loss is at most

    [24/39500 + 12(0.04+2·18.56/(4000·0.88))/6500
     + 0.06²·10^(−4)+4·10^(−11)] / 0.93² < 0.00082.

This counts all 100000 preparations and 400000 final occupation measurements. The FMG1 lower bound exceeds 0.00087 on the ideal submodel, which belongs to this class. Reversal only reflects one parameter coordinate and preserves the trace bound. Joint label permutations are local operations within each packet. Known pilot pairs provide no target score. The comparator excludes single-sided substitution of a known standard and quantum communication between inputs.

## Boundary

Training pilots cannot predict arbitrary changes in the later law. Physical phase stability, source switching or access around the phase segment and quantitative control errors remain open. The next question is how quickly the phase law can move while retaining the gap.
