# CLOSED · A finite relational readout of the carried spin

## Record check

[852](../phase-852-spin-sum-audit/FINAL-MEMO.md) SSA4 distinguishes physical reversal from relabelling. [083](../phase-083-correlation-disk/FINAL-MEMO.md) motivates testing an unobserved frame. Use [851](../phase-851-delayed-signal-audit/FINAL-MEMO.md) with the [850](../phase-850-audited-collective-gap/FINAL-MEMO.md) axis allocation. Angular momentum algebra is background. [Priority limits](bibliography/), [checks](checks/reference.py), [receipt](experiments/reference.txt).

## RST1 · PROVED · A rotationally invariant unbiased interface

Let S denote the spin-j carry after eight interactions, 0≤j≤8. In the trusted source frame prepare an independent spin J=64 in its maximal weight state along the intended secondary axis, denoted z locally. Call its generators R. Allow any common spin rotation on carry and reference after preparation. Measure the joint Casimir (S+R)², keeping the pointer K and sector label j. Report

    D = [l(l+1)−j(j+1)−J(J+1)]/(2J)

for measured spin l. This is exactly the observable S·R/J, invariant under all common rotations. The pre-rotation state can be entangled with K on the carry side. A common rotation cannot change the joint probabilities even conditional on a classical choice of rotation applied after the state is formed.

Sandwiching D and D² between maximal weight reference vectors gives respectively

    S_z,      S_z² + S_− S_+/(2J).

Indeed on that input D has a component S_z at reference weight J and a component S_+/sqrt(2J) at weight J−1, by the ladder coefficients. Thus the added variance at fixed input is exactly the mean of (S²−S_z²−S_z)/(2J). Here S² denotes the Casimir. These are operator identities on every carried sector and remain valid against any pointer effect.

## RST2 · PROVED · Minimal noise in a specified reference class

Fix j,J with J≥j, the maximal weight reference, no other direction resource, and require a rotation-invariant POVM on this pair with mean S_z for all carry states. Joint total spin l=J−j through J+j occurs once each: subtract successive weight counts in the two strings as in SSA1. Commutation with the joint generators forces every effect to be scalar in each sector by the Casimir and the ladder argument. Hence the readout is a randomization of l.

For input weight m and reference J the support is l≥J+m. The diagonal probability at l=J+m is nonzero. Indeed in the weight J+m space take the highest weight vector for that sector, expanding it on |m+k,J−k> for k=0 through j−m. The raising equation relates coefficients k and k+1 by nonzero factors sqrt((j−m−k)(j+m+k+1)) and sqrt((k+1)(2J−k)) for k<j−m. Its first coefficient cannot vanish. Thus the transition matrix is triangular with nonzero diagonal. Unbiasedness fixes all conditional means uniquely to the values in RST1. Randomization can only add conditional variance. This does not optimize over reference states, biased estimators or other frame resources.

## RST3 · PROVED · Charging the finite reference

At the audit cut use a controlled inverse shift by the total primary component in the trusted interaction frame before terminal transport. This acts on the compressed carry and K. Its statistics after tracing the carry agree with DSA1 by spectral decomposition and SSA1. An extra shift logarithm gate with peak π/2, slew π²/8 and duration four in the abstract units of 848 suffices. The sampled phase path must end before this gate and the gate itself is trusted. No oriented terminal label is needed in audit batches.

For data use D in place of the secondary sum, normalized as before by sqrt(2)/(ncL). In the initial disk, single-site spin expectation has length r/sqrt(2) where r is disk radius. The collective Casimir commutes with each **common** spin rotation, but the phase path generally rotates sites differently. Conditional on the pointer Fourier angle and kicks, tracing K gives independent locally rotated spins as in PPN1. Each mean still has length r/sqrt(2), so the unconditional expected Casimir is at most 2n+n(n−1)r²/2 by pairwise Cauchy–Schwarz. This statement uses no conditioning on final K. The secondary second moment is nonnegative and the absolute secondary mean at most nr/sqrt(2). Therefore the extra contribution to N times risk before disk projection is bounded by

    f [16 + 28r² + 6r]/(8 J c² L²),

where n=8, f=100000/92320, c=10/11 and L is the exact DSA3 midpoint. Independence of the references and batches is assumed. The estimator bias does not change. The DSA3 preprojection constant is below 3.86 and its radius coefficient below −0.47. The multiplier above is below 0.00259. Since 6r≤3+3r² the revised constant is below 3.91 and the radius coefficient remains negative. This holds on the certified phase class.

The number of l labels at each known j is at most 17, so the same five-bit budget and the SSA3 paired readout assumptions suffice. Clamp invalid labels to legal outputs. Coupling to the ideal record as in SSA3 adds less than 0.004 to N times projected risk and retains the same audit tails. Thus the conditional worst risk on the certified class is below 3.914/N versus the individual adaptive lower bound above 3.94/N. No advantage is claimed outside the noise test's operating assumptions.

## RST4 · Resource boundary and counterexample

CONDITIONAL · The resource is 11540 fresh polarized 129-level references, one per data batch, in addition to the 27-level pointer and spin carry. A spin-64 reference can be realized algebraically in the symmetric sector of 128 spin halves. That realization uses 1477120 constituent spin preparations if each reference is rebuilt. These are not counted as unknown signal electrons. The comparison is matched only in the 100000 incoming disk slots. A joint sector measurement on up to 17 times 129 dimensions is required. In the abstract gate model five neutral label bits suffice by the invariant unitary summing sector projectors tensored with bitwise additions of their labels. It admits a bounded invariant logarithm by finite spectral calculus. Preparing the aligned reference, constructing that interaction and protecting the internal sector record remain unpriced hardware assumptions.

NO-GO · If only the carried spin rotates by π about a transverse axis, the conditional mean becomes −S_z. With no phase kicks the two equal orders then have combined mean (1−1/L)(x,y)/2 before projection. The absolute D output is at most j(1+1/J) by its endpoint eigenvalues, so raw batch length stays below four. The projection argument in DSA4 again gives risk above 0.92 at unit radius with perfect ideal audit acceptance. The protocol removes common frame ambiguity, not arbitrary relative misalignment.

## OPEN

Can the reference be reused without accumulating directional bias, or replaced by a cheaper verified relative standard? No independent validation of hardware, thermal preparation or priority is asserted.
