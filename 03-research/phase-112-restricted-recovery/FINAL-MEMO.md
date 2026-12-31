# CLOSED · What the bath can restore

## Record check

[Design](DESIGN.md), [search](bibliography/), [BCD1–3](../phase-109-branch-channel-disk/FINAL-MEMO.md), [WGC3](../phase-111-weak-gain-calibration/FINAL-MEMO.md). This is a single logical qubit with a controlled interaction. The CD1 multiplicity state can be discarded or restored unchanged. No assumption about a trace, modular gap or dimension of the bath is needed.

## RAR1 · NO-GO · The intact benchmark

For a fixed independent apparatus and parameter-independent normal channel Λ from input states to accessible states, any output POVM pulls back by the positive unital normal adjoint to an input POVM with identical law. This holds for joint measurements on multiple copies by pulling back the whole protocol, including independent calibration resources. For separate adaptive trials pull back each conditional POVM at its history. The same simulation works pointwise in the unknown signal for a fixed known apparatus. Unknown nuisance dependence cannot silently be used by a simulator without the same calibration resource.

Thus unrestricted input decisions dominate downstream ones for every loss. In CPS1 even the restricted direct X,Y receiver on the intact disk can generate the corrected sign law exactly by measuring the requested axis. The A bath sign has input-independent probabilities and can be sampled separately for that law when known. Neither the CPS3 comparison nor violation of BCD1 is evidence for excess information above the intact state. This does not simulate a trusted instrument before a later free choice with one classical record.

## RAR2 · PROVED · Exact value of coherent recovery

Represent the initial bath state by a vector ξ including any purification and let η=Uξ be its other branch. Use a concrete normal representation of the accessible von Neumann algebra N on this space. With inner product linear in the second entry put

    d(K)=<ξ,Kη>,    C=||d|| on N.

The accessible state for input |i><j| acts on a signal-bath observable O by <ξ_j,O_ji ξ_i>, with ξ_0=ξ, ξ_1=η. For any reference dimension take the worst trace distance (half trace norm) between the input and the decoded state including the untouched reference. The minimum over all normal decoders is exactly

    (1−C)/2.

For the lower bound the orthogonal ±X inputs have accessible difference on a Hermitian contraction O equal to 2 Re d(O_01). This has supremum 2C since any contraction K is an off-diagonal block of the Hermitian contraction with zero diagonal and blocks K,K*. The accessible trace distance in predual convention is C. No decoder increases it, so the triangle inequality forces worst error at least (1−C)/2. On the disk of radius R alone without reference the same argument with antipodes gives R(1−C)/2.

For attainment choose a contraction K with d(K)=C by ultraweak compactness and normality, rotating its phase. Map a decoded observable [x_ij] to the block matrix with diagonal x_ii I and off-diagonals x_01 K and x_10 K*. This is normal unital completely positive. Indeed compress the amplified scalar matrix using the two isometries h↦(h,0) and h↦(Kh,sqrt(I−K*K)h) controlled by the signal label. The resulting entries belong to N. The recovered channel multiplies coherences by C and preserves populations. It mixes identity with conjugation by Z of probability (1−C)/2. The same mixture acts on an arbitrary reference extension, giving the matching upper bound. The disk error is exactly R(1−C)/2. By BCD2, finite bath measurements and phase feedback approach this coherent optimum, even on type III algebras.

## RAR3 · PROVED · The inaccessible record

Perfect recovery holds if and only if the two vector states agree on the commutant N′ in this representation, including inaccessible purification degrees. If C=1, equality in Cauchy–Schwarz gives Kη=ξ and K*Kη=η. For every T in N′, <ξ,Tξ>=<η,Tη> by commutation. Conversely equality on N′ makes Tη↦Tξ an isometry on the cyclic spans by evaluating T*T. Extend to their closures and by zero on the orthogonal complement. The initial subspace reduces N′, and this partial isometry intertwines every member of N′, hence belongs to N by the bicommutant identity. Its pairing equals one.

More generally let L be the trace distance of these commutant restrictions. Then C²+L²≤1. Dilate the maximizing K to the two-by-two unitary of BCD2. Compare (ξ,0) and the unitary applied to (η,0). Their overlap is C and their restrictions to the diagonal copy of N′ are unchanged. Their full vector-state distance is sqrt(1−C²) by the two-dimensional eigenvalue calculation of WGC1. Restriction cannot increase it. Any C in [0,1] saturates with N scalar and unit vectors of that overlap. This is a different record from the accessible branch test D of BCD2. A full-access swap may have C=D=1 while L=0.

## Checks and boundary

When U belongs to N, K=U* works for every mixed bath initialization. This assumes control of its relative phase operation or access to its spectral measurement, and does not guarantee success for a fixed alternate readout. For scalar access the unavoidable deficit is (1−|ω(U)|)/2. The perfect independent branch flag on an inaccessible orthogonal register forces C=0. The proof does not cover a parameter already encoded in the environment, uncontrolled nuisance knowledge or a non-controlled interaction. Next bound the number of classical messages needed to approach the coherent value.
