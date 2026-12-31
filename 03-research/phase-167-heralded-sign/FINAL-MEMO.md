# CLOSED · One path pair suffices for a known fluctuating rail

## Record check

[Shared pilots](../phase-158-common-phase-tags/FINAL-MEMO.md), [schedule](../phase-166-adjacent-transfer/FINAL-MEMO.md), [GS leads](bibliography/). Route 166-1 reopens with sign-specific readout. Priority OPEN.

## HSM1 · PROVED · A visible erasure

Use an ideal coherent receiver apart from an unknown sign s on rail one of the second packet after the early mixers. Allow arbitrary common phase shifts on corresponding rails and independent vacuum attenuation after the rotations. Prepare an SPT1 Slater pair with one electron per path pair per packet and known side labels. In the path pair containing rail one choose the same balanced basis in both packets. The other pair is a spectator. Perform the final exchange mixers and measure all port occupations.

Accept a sign exactly when each of the two rails in the tested path pair has total one across the copies. Then take the product of their two output differences, multiply by minus one and by the two prepared side signs for this path pair. In the accepted sector, before attenuation, the two possible strings are opposite assignments of the two particles to the two rails. Their amplitudes have ratio s times the two side signs since common phases cancel and the preparation axes agree. Product hopping exchanges those assignments with a minus sign in copy order from interchanging two particles. The spectator can be factored out by ordering the modes by path pair before forming either state or observable, with fixed particle count per pair per packet. Hence the reported sign is exact. Acceptance has probability one half before loss.

For clarity the perfect sign after attenuation assumes **equal survival amplitude products on the two exchanged assignments**. For common transmission λ on all modes, both tested particles must survive, giving success λ²/2. Loss of spectator particles is irrelevant. This uses a vacuum loss port, not thermal replacement. For unequal nonnegative amplitude products A,B on the two assignments, conditional sign error is (A−B)²/[2(A²+B²)] when the denominator is nonzero by the two swap eigenvectors. Thus this herald is not automatically reliable under the general noise of phase 159.

## HSM2 · PROVED · Optimal unambiguous comparison without loss

Permit arbitrary product probes across the two packets, local ancillas, shared classical randomization and a joint output measurement. The sign acts only on the second distinguished occupation. Require zero wrong declarations for both signs and every common phase. For an upper bound average a uniform common phase on the distinguished rail, fixing all other shifts to zero, and purify the product probes locally. Write p,q for occupation probabilities. The twirl resolves the sum of these two occupations. Sums zero and two have identical states under either sign. In the sum-one sector the two pure alternatives have orthogonal components with squared weights a=p(1−q), b=(1−p)q and differ by a relative minus sign.

Under an error-free POVM the inner product between these unnormalized states comes entirely from the inconclusive effect since each conclusive effect annihilates one state. Cauchy–Schwarz and the arithmetic mean give average inconclusive mass at least |a−b| in this sector. Thus equal-prior success is at most 2 min(a,b)≤1/2: if p≤q then a≤p(1−p), and conversely. Refinement by known shared randomness preserves the bound. HSM1 attains it uniformly and therefore also maximizes worst-case unambiguous success. Entangled input probes across packets are excluded.

## Boundary

The sign location, baseline phase, ideal readout and absence of other differential errors are additional resources. This does not upgrade the arbitrary hidden-phase experiment of ATO3 to a noiseless oracle. Next charge repeated attempts and bound reconstruction for unspaced sign changes.
