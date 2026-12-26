# A constructive lower bound for the nine-report optimum

## Record check

13 December 2026, post-inspection extension within the [original question](README.md). See [SD1](../phase-033-single-shot/DUAL.md), [034-25](../../05-meta-and-planning/ROUTES-INDEX.md), [the search](checks/SEARCH.md), [the literature](bibliography/PRIORITY.md), [PL2–3](LOWER.md), [ACS1–3](SPECTRA.md) and [ALT2, ALT5](ASSIGNMENT.md). The same searches on reporting cost and positive inverse coordinates apply. The new premise relative to the old 033 table is optimization of the bright assignments, with private randomization allowed. The failure of the price test to exclude .08 motivates measuring the other side of the gap on the *same* message count.

## ALN1 · NUMERICAL · A stochastic encoder with eight bright messages

Use [the archived supplemental command](checks/NINE-AUDIT.md). The 8625 digits name the primary labels. On 492 of these cells the encoder also assigns a fraction to alternate labels. Each listed triple is a zero-based cell, a destination and an integer number of parts out of 65536. Allocate the remaining parts to the primary label. A private uniform 16-bit draw implements the assignment. The encoder transmits no coin outcome or side record. All missed incidents still produce the ninth label. Storage can use 25875 primary bits, plus a list with 14 bits for each cell, three for the destination and 17 for a numerator including 65536. This is a reporting comparison, with no bound on local preprocessing latency.

The rounded physical response is obtained as in ALT2, now rounding eight rows and completing the ninth. Invert in QN1 coordinates and apply the SD1 formula. The first quick test at 13.50 stopped at the guard on the quadratic matrices. The largest squared norm was between 1822 and 1823, outside the 1600 limit used by ACS3. A positive scaling leaves the sign unchanged. The retained check at 13.46 uses the matrices
$$
          .9\,[3 B_i+12.46\widehat G^{-1}]
$$
and their squared norms are below 1474. All other inputs and exact methods are in the [direction check](SPECTRA.md). The [replay summary](experiments/README.md) includes both tails, spectral and finite Fourier windows. The calibrated decoder uses the physical Gram. The printed dual arrays have squared norms below 143. The overlap change therefore costs below $10^{-6}$ by the argument of ALT3. Each inverse row has trace one as a Hermitian operator, since the sum of the measurement rows is the trace. With the true Gram and rounded response we have a normalized decoder at $t=13.47$.

## ALN2 · CONDITIONAL · Transfer to the raw calibration class

Each decoder density is at most
$$
 [12.47+3(1.005)(\sqrt{143}+3\cdot10^{-10})]/13.47<3.62.
$$
The coordinate one-norm of each inverse column is below 24. Its represented trace norm is below $\sqrt3(1.005)(\sqrt{143}+3\cdot10^{-10})<20.82$. Since stochastic encoding contracts the signed calibration discrepancy, ALT5 applies with half row norm bound
$$
   .0005(20.82)+24(1.1\cdot10^{-9}) < .0105 .
$$
The sufficient cost is at most $13.47(1+.0105(3.62)/.979)<14$. Thus one common fixed nine-report encoder guarantees at least $1/14$ on both tasks after recalibration. At nominal calibration the cost bound is below 13.471. These are constructive guarantees for this particular design. The worst case over the stated neighborhood for the best admissible nine-report design remains between $1/14$ and $.999/12.1255$. No exact answer at .08 follows from this interval.
