# CLOSED · Location of the mixing layer changes identifiability

## Record check

[Unequal capture](../phase-155-unequal-capture/FINAL-MEMO.md), [tags](../phase-153-source-tags/FINAL-MEMO.md), [literature](bibliography/). Route 155-1 reopens with hidden, independently redrawn transmission. Priority OPEN.

## EMX1 · NO-GO · Late mixing loses information in the full record

Keep one physical first-packet rail subject to vacuum attenuation λ and all others perfect. Set memory to identity. Let 0<x<1. Compare constant λ=x with independent draws at x² and 1, the latter with probability x/(1+x). Both means are x, while the square-root means are √x and 2x/(1+x). The channels on all diagonal inputs therefore agree after averaging since only one Bernoulli survival varies. This includes every occupation-tagged pilot before late mixing, conditional on every known setting. On paired data after the common rail twirl the diagonal part is independent of h and the only varying terms are opposite complements, each odd on the fluctuating rail. These acquire the square-root mean.

Take h=2√x/(1+x) for the constant channel and h=1 for the fluctuating channel, realizable by one unit source and the corresponding second radius. The entire averaged captured density matrices coincide even conditional on routing permutations. This simulation requires the inaccessible lost port, no monitor of λ and no bypass of the specified twirl. Fresh draws imply equality of all transcript laws under adaptive downstream measurements by induction, even with collective final detection. Squared minimax risk is at least (1−2√x/(1+x))²/4 for any sample size by the midpoint identity.

This ratio is extremal for a single hidden rail with support [x²,1]. At mean m the concavity and endpoint chord of the square root give (m+x)/(1+x)≤E√λ≤√m. The ratio of lower to upper is minimized at m=x by arithmetic-geometric mean. The ambiguity persists arbitrarily close to perfect capture, though its magnitude vanishes there.

## EMX2 · PROVED · Two early rotations

Keep the two random occupation strings of STG1. On both pilots apply the two balanced path rotations **after the uncontrolled input phases but before capture**. Invert them at readout, with the first packet also passing through the privately permuted storage channel. On the second pilot use matched axes at preparation and measurement. Each signed input operator is now P/4 as in CWT2. Its four nonzero matrix elements connect opposite weight-two strings, since the two hopping factors vanish outside single occupancy of each pair. Therefore every element acquires G, even with unequal thermal admixtures. This follows directly by tracing the independent even noise channels on four odd matrix units. The first score has mean G_A C after the private axes and permutation averages. The second has mean G_B since tr(P²)=4. Their product has conditional mean G_A G_B C, precisely the data gain. The private permutation of the storage channel still symmetrizes orientation.

The unsigned input for each partition is the identity on its four-dimensional eligible subspace divided by four. The early rotations preserve this density, and averaging partitions gives the same uniform weight-two input as data. Thus local concealment holds even before undoing the capture permutations. The protocol uses passive mixing of known Slater inputs rather than an entangled probe. It requires trusted control of relative phases across the mixing and capture stages.

## EMX3 · PROVED · Continuum realization and failure boundary

In the UFD2 continuum example use identical temporal collection shape g on the four rails with unequal capture efficiencies due to independent terminal losses. A constant path unitary on the time support of g mixes the four collected modes by exactly that unitary, since integration against g commutes with the matrix. It can be connected to the identity outside the support by a smooth path with finite guard intervals (diagonalize the unitary and ramp its eigenphases). This implements early mixing on the captured algebra despite the positive-band input tails. The independent losses act afterward. A common basis of noise with scalar occupation is invariant under the rotation. This example does not implement arbitrary frequency-dependent transfer matrices.

If instead independent uniform rail phases occur between early mixing and capture on a pilot, averaging kills all four signed complement terms. Even with perfect transmission and identity storage the pilot mean then vanishes. A common rail phase across the two simultaneous data copies can still cancel on opposite flips. Thus the temporal placement of the uncontrolled phase is an explicit physical dependency. Next test finite risk under unequal capture and quantify downstream phase tolerances.
