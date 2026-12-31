# CLOSED · Channel-independent heralding by a flat reference

## Record check

[Complement quotient](../phase-178-complement-noise/FINAL-MEMO.md), [exchange](../phase-133-paired-rail-invariants/FINAL-MEMO.md), [ratio](../phase-177-joint-parity/FINAL-MEMO.md), [thermal comparison](../phase-173-touching-windows/FINAL-MEMO.md), [sources](bibliography/). Route 178-1 reopens for population transfer. Priority OPEN.

## FSL1 · PROVED · A passive reference and a necessity test

Use the common uniform rail twirl before storage, independent of the fresh memory, in both data and pilot trials. It can be enforced by the same independent uniform fourth roots on corresponding rails since combined occupations range from zero to two. The second packet bypasses storage. Allow an arbitrary fixed quantum channel Φ on the first two-electron sector with a charge-preserving implementation on all sectors. In vacuum, total charge four selects no loss with probability q as in JPR1. Work conditional on this event.

Prepare the same two occupied orbitals on each pilot packet. Their four by two coefficient matrix has rows

    (1,0)/√2,
    (1/√3, √(2/3) ω^j)/√2,   j=0,1,2,    ω=exp(2πi/3).

The columns are orthonormal by summing cube roots, so unitary completion implements the preparation on two occupied inputs by passive mixing. Every two-row minor has squared modulus 1/6, directly for the first row and otherwise by |1−ω|²=3. Thus the six occupation amplitudes a_x have equal modulus. This uses a general four-port mixer in place of two independent balanced splitters.

Accept a pilot exactly when all four rail totals are one. The common twirl makes the joint input diagonal weights a product, and its blocks diagonal in the second string are also diagonal in the first (equality of the second strings forces equality of the first). Hence the acceptance probability is

    Σ_y (1/6) ⟨y'|Φ(I/6)|y'⟩ = 1/6.

This uses trace preservation alone, even for a pure replacement channel. Conversely if this acceptance probability must be constant for every channel on the first sector, replacing its state by each fixed occupation string reads out the complementary diagonal probability of packet two. Its weights must therefore be uniform. This necessity concerns this flag, not arbitrary instruments. For example one fixed balanced partition has four weights 1/4 and two zeros, so the flag can vanish under replacement.

## FSL2 · PROVED · Matching the complex gain

For the three labels containing rail one set

    m_x = ⟨x'| Φ(|x'⟩⟨x|) |x⟩.

Each modulus is at most one by Cauchy–Schwarz on the two diagonal Kraus amplitude lists and trace preservation. The exchange product Z vanishes outside all singles. Inside, it swaps complementary strings with positive sign. To contribute, the second string must therefore change from x to x' in a matrix element. Since it bypasses storage, the twirl forces the first input matrix unit to be |x'⟩⟨x|. This excludes all other population and coherence pathways regardless of Φ. The joint input coefficient is |a_x a_{x'}|²=1/36 on pilots and h/36 on ordered signal packets by DCH1. The second-packet mask and drifting sign multiply both by the same s exp(iβ_x).

Consequently the accepted pilot sign has mean s C with C=Re mean_x exp(iβ_x)m_x. The signal uses every no-loss pair, including zero exchanges. Its fair order and quadrature vector has mean s C h as in CNO3 and second moment 144/6=24 by the same diagonal argument. The input order must leave the channel unchanged. No channel tomography is assumed. A replacement channel has C=0 and erases the twirled target, so a uniform flag alone cannot imply recovery. Nontrivial population transfer is allowed: mixing identity with replacement of weight ε gives C=1−ε at zero mask.

## FSL3 · CONDITIONAL · Finite comparison

Use the JPR2 ratio with b=20, k=1783, 50000 pairs, q=(199/200)^8 and p=q/6. Fresh trials, private matchings of the two identical preparations, trusted four-port gates, common phase randomization and a prescribed lower bound d on |C| are required. No random choice of partition is needed. The [check](checks/flatcost.py) bounds the JPR3 timeout at z=101/100 by rounding each group generating factor divided by z^28 upward before exponentiation. It remains below one millionth. The TWC2 transfer and FMG1 classical simulation are unchanged since the new memory acts locally and both pilot inputs are known. [Exact ceilings](experiments/flatcost.txt) include both allowances.

| J | d | Upper risk in millionths | Below 869 |
|---|---:|---:|---|
|0|0.990|808|yes|
|5|0.995|798|yes|
|10|0.995|873|no|
|15|0.999|841|yes|

Design constants were selected by exploratory estimates before certification. Failure in the third row is inconclusive for actual performance. This is a sufficient comparison for arbitrary stationary charge-preserving storage meeting a contrast condition, not a proof that realistic memories meet it. Next determine how much of the memory channel a large masked contrast actually certifies.
