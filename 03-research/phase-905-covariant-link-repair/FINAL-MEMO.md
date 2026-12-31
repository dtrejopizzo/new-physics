# CLOSED · Local repair and charge leakage

## Record check

[904](../phase-904-retimed-clock-path/FINAL-MEMO.md) RCPA3 prices whole-batch transport failure. [903](../phase-903-swept-clock-interface/FINAL-MEMO.md) SWCI1 specifies the payload. The symmetry obstruction and erasure-coding methods have prior literature. [Search](bibliography/), [check](checks/repair.py), [receipt](experiments/repair.txt). Arithmetic margins chosen after design.

## CLRE1 · PROVED · Finite charge cost of an erased share

Use quarter-step charge units. The nineteen orthogonal labels j include the blank and have integer charges k_j from 0 through 12 (not every value is required). Consider an isometric encoder into finite shares preserving additive charge up to a fixed supply offset. No information stays at the sender. Let R_i denote the spectral range of each share. Comparing input eigenvectors of charges 0 and 12, the local mean differences sum to 12. A zero-range share has zero difference. Some single erased share therefore has trace distance D between its two reduced states at least 12/sum R_i, by centering its charge at midrange.

Even arbitrary recovery on the survivors has entanglement infidelity at least D²/4 on the equal superposition of those labels tagged by orthogonal reference states. Indeed purify the recovery as an isometry. The two diagonal contributions to the target overlap probability sum to at most 1/2. The off-diagonal contribution is at most half the classical affinity of any measurement on the lost share: insert the resolution of identity there and use Cauchy–Schwarz on each pair of vectors after projecting the recovered output onto the corresponding target label. Choose the positive and negative spectral test of the reduced-state difference, giving total variation D. Square-root factorization and Cauchy–Schwarz bound affinity by √(1−D²). Thus the fidelity is at most (1+√(1−D²))/2. Exact arbitrary single erasure correction is impossible in this class. This test does not force the same loss for the learned-clock score.

## CLRE2 · PROVED · An invariant repair channel

Each of three shares has a neutral 19-dimensional register. Encode j=0,...,18 there as the uniform coherent sum over t modulo 19 of triples (t,t+j,t+2j). Any two coordinates recover both t and j by subtraction since 2 is invertible. A permutation on the surviving pair thus outputs j and the missing coordinate. The latter is uniformly entangled with the erased coordinate independently of j. All operations on this neutral code commute with charge.

In addition send charge registers on shares one and two. Conditional on j their joint state is

    sum_{r=1}^M u_r |r〉 |M+k_j−r〉,
    u_r=√(2/(M+1)) sin(πr/(M+1)).

Supply M in a charge eigenstate. Every term has exactly the prescribed total. Normalization follows by summing the double-angle cosine via roots of unity. This is a charge-preserving isometry even on blank superpositions. In the absence of loss invert it. If the neutral-only share is erased, decode j coherently and unprepare both charge registers controlled by j, returning an output of charge k_j and a fixed M. If the first share is lost, map the second register s to an output of charge k_j and garbage s−k_j=M−r with the label supplied by the neutral decoder. This is a sector isometry and leaves the environment independent of j. If the second share is lost, map r to an output of charge k_j and garbage r−k_j, adding a fixed 12 from a stationary supply to make the garbage nonnegative. The erased register then contains M−(r−k_j). The two garbage labels therefore give the dephasing multiplier

    c_(k_j−k_l)=sum_r u_r u_(r+k_j−k_l)

on every label coherence, extending u by zero. All maps are defined on occupied subspaces and can be completed with flagged orthogonal outputs in each sector. No measurement of j or of whether the payload is blank is needed.

This multiplier is a mixture of diagonal rotations by α in [−π,π] with symmetric density |sum u_r exp(irα)|² relative to normalized Haar. The first cosine is cos(π/(M+1)) by the sine recurrence with zero endpoints. Since 1−cos α≥2α²/π² by concavity of sine on the half interval, Eα²≤π⁴/[4(M+1)²]. Center the payload charge at six. The trace norm of its double commutator on any joint density with spectators is at most 144 by the triangle inequality. Taylor expansion with zero first moment therefore bounds the trace norm error by

    e_M = 18π⁴/(M+1)².

Together with CLRE1 this matches the inverse-square order for worst single erasure at fixed three-share geometry: the charge spans are M−1, M+11 and zero on the stated alphabets. It does not optimize constants.

## CLRE3 · CONDITIONAL · Entire path

Replace each of H=2608000000 padded hops by three simultaneous independently erased transmissions with state-independent flag probability p per share. Repair locally before the next controlled exchange. Compare channels on arbitrary entangled inputs. Only second-share loss alone costs e_M, and probability of at least two losses is ≤3p². Assign any fixed failure completion there. By telescoping, the score cost is ≤H(p e_M+6p²). This accounts for every blank hop. A hop now uses three lanes with unequal dimensions 19M, 19(M+12), 19. This differs materially from one bare transmission. Common-mode link loss would invalidate the quadratic probability estimate.

For an explicit timing convention, allocate three subslots of 2T per old tick for encoding, simultaneous transport and flagged recovery. Assume arbitrary local sector isometries as in [897](../phase-897-slew-limited-clock-gates/FINAL-MEMO.md) SLCG1 with fresh flags, local heralds ready before recovery, stationary supplies and independent actuator caps. Pad the remaining gates. This preserves wire order at triple makespan. The coding depth is an ideal local control assumption, not a gate synthesis at fixed two-body strength. For position pinching of rate γ as in RCPA3 subtract another 2γ·3·16052076 T.

At M=32768, p=1/2000000 and γT≤10^−10 the [rational check](checks/repair.py) gives mean cosine above 0.48 over 100000 attempts. This is a sufficient conditional guarantee with an enlarged reference-free transport alphabet, not a matched hardware gain. It neither repairs charge-gradient diffusion nor proves the same advantage when erasure probability grows with alphabet size.

## OPEN

Reduce charge span and local coding depth, and test correlated losses and spectral dispersion. Positive-band preparation, synchronized packets, local control and priority remain unaudited. All gates OPEN.
