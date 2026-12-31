# CLOSED · A single coherent qubit doubles central Fisher information

## Record check

[Paired twirl](../phase-133-paired-rail-invariants/FINAL-MEMO.md), [relative disk](../phase-134-relative-disk/FINAL-MEMO.md), [reset obstruction](../phase-136-block-phase-rate/FINAL-MEMO.md), [GS comparison](bibliography/). Route 136-2 reopens by changing physical access before differential phase erasure. Priority OPEN.

## SQM1 · PROVED · Direct sum reduction

Two successive TCF1 captures at a shared port have the same rail phases within each pair, independently uniformly randomized across pairs. Use independent incoming lines or fresh independent pulse instances as in UFD2. The first captured register is available before the second arrives. Assume stable local controls within a pair. There is no exposure to an extra independent port offset. Input choices are one t and one u, h=conj(z(t))z(u) identified with a real two-vector. Fix the channel with D=λ²>0, w=p₂ and k=D²/w².

On each copy partition the six weight-two strings into three complementary pairs. Order each pair by occupancy of rail one so its off-diagonal is the same complex coordinate up to known signs and a common choice of conjugation, by CD1. Local sector flags do not disturb the twirled state by PRI1. Only equal weight-two pair labels carry information. Their total probability is p=w²/3 since each label has mass w/3. Conditional on a match the two logical qubits have state

    [I₄ + k(h |01〉〈10| + conj(h) |10〉〈01|)]/4

after choosing the orientation. Indeed each diagonal before conditioning is w²/36 and each displayed coherence has modulus D²|h|/36. Other sectors are constant. Local flags are accessible even to a receiver retaining just classical data between inputs.

## SQM2 · PROVED · Sharp information regions

For real two-vector h in the open disk write C(a)=I₂−a²hhᵀ. At fixed h the exact one-pair Fisher regions consist of positive semidefinite F satisfying respectively

    joint:       tr(C(k) F)   ≤ p k²/2,
    separable:   tr(C(k/2) F) ≤ p k²/4.

For joint detection the odd logical subspace is a flagged CD1 qubit of radius k|h| with conditional weight 1/2. Apply [CD1](../phase-083-correlation-disk/FINAL-MEMO.md) with the derivative scale k. Every boundary direction comes from a logical equatorial axis after flagging. Keeping the first label and its unresolved two-dimensional state suffices. Unmatched labels can be discarded after the second arrives.

For a separable measurement, refine by local labels and then product effects. Normalize the two positive factors to unit trace. Each off-diagonal has modulus ≤1/2 by positivity, so the probability divided by its central value is 1+(k/2)n·h with ||n||≤1. Central weights sum to one and their weighted n sum is zero. Those probabilities are exactly a qubit POVM on the disk scaled by k/2. CD1 gives the bound, which persists after forgetting outcomes by conditional score averaging. Conversely measuring each local logical qubit in an equatorial basis gives a product of signs with mean (k/2)n·h for every unit n by varying the relative axis. Randomize axes with recorded choices and optionally discard to fill the entire region by the CD1 decomposition. Thus even one-way classical feedforward attains the separable bound. All local operations here act inside fixed charge and allow general logical rotations.

At h=0 the trace limits are p k²/2 and p k²/4. A classical apparatus without preshared entanglement induces separable effects by conditioning on its first record. Therefore a two-dimensional coherent memory plus classical labels is necessary and sufficient to reach the joint limit. This dimension counts the intervening state, not detector hardware or a clock.

## SQM3 · CONDITIONAL · Lifetime target

If the stored logical qubit undergoes only known real dephasing with coherence multiplier g in [0,1], the direct flagged protocol replaces k by gk. At the center it beats every classical-record receiver exactly for g>1/√2. Under exponential coherence g=exp(−Δ/T₂) this requires T₂>2Δ/ln 2 for delay Δ. This is a threshold for this encoding. Other error-correcting encodings and physical flag synthesis remain open.

## Boundary

A stable common port already removes BPR3 for the classical strategy. The quantum advantage here is a precision factor. Neither strategy can undo phase erasure that occurred before access. Next compare finite worst-case risks with unknown transmission while counting all calibration trials.
