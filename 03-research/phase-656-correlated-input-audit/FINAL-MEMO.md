# CLOSED · Incident entanglement and independent substitutions

## Record check

[655-1](../phase-655-persistent-bath-record/FINAL-MEMO.md) reopens by removing incident-code independence. [Search limits](bibliography/README.md). The matched obstruction, Z-only gain estimate and subset extension were added after design. [Exact checks](checks/input.py), [receipt](experiments/input.txt). Priority open.

## CIA1 · NO-GO · The shared label can erase an entire sign

Use PBR1's exact two-port response with capture η=.95, perfect subsequent electronics and zero frame offsets. Let the two possible code states be diagonal in the logical Z basis, with fair signs i,j and correlation z=±.04. The ordinary XY and mixed-axis input records do not see this sign. Permit a different joint extension for each public axis setting, always with the same code marginal and fixed before private labels. Outside ZZ take a fair independent bath. In ZZ take first bath sign independent fair and second bath sign t with joint law

    Pr(i,j,t)=(1+zij−η z i t/(1−η))/8.

These entries are positive, the bath marginal is still product fair, and the first reported sign has zero mean product with the second because η²z+η(1−η)E[it]=0. Both report means vanish. Such a diagonal bath law is realized on the two normalized auxiliary rows by mixing occupation words. All common replacements erase both code inputs and retain precisely the same bath marginal. Consequently the whole two-bit law conditional on every standard word is independent of z, as is the live law. Choose the same independent extensions for the reference blocks and repeat independently. Neither infinite data nor postprocessing of this schedule identifies the sign. The attack assumes the public setting is known when the extension is chosen. A separable correlation already suffices.

## CIA2 · PROVED · Independent substitution identity

Keep the two-block code of [650](../phase-650-complete-compatible-record/FINAL-MEMO.md) and PBR1's balanced local settings. At each history and public axis pair, allow an arbitrary joint extension of the fixed unknown rotated code density and the auxiliary input, including entanglement with memory. Preserve one electron per logical block. Modes outside the active blocks on the incident line retain their independent sea preparation, as in the code definition. In particular the orthogonal companion residuals are independent fair modes. There is no assumption that the joint extension is the same across settings or times. The fixed conditional code marginal is essential.

After fixing the joint state and linear apparatus, independently at each block draw a fair label L_i. On +1 retain that block. On −1 trace it out and insert a fresh fair random Z eigenstate with recorded sign S_i. This is a trusted local replacement on the two-orbital code at preparation, not a measurement of the unknown state. It can be defined by swapping with a fresh block of the same fixed charge and isolating the discarded register. The other block and auxiliary marginal are preserved. No label, standard sign or discarded system reaches the apparatus except via the specified incident field. Each copy costs one trial even if both blocks are replaced.

For either label, selected incident modes are diagonal in number **even jointly with the auxiliary system**. Independent phase rotations of the two total active blocks act as scalars on their support, and their independent fair residuals are phase invariant. Tracing out unselected modes therefore kills every incident off-diagonal block, including bath-valued ones. PBR1's local occupation conservation then reduces auxiliary outputs to their conditional sign words. In a nominal trial, write A_i for the incident signs and B_i for the affine bath terms of PBR1. Products of reported signs Y_i have conditional expectation given the words equal to products of q_i A_i+B_i. Here q_i=.95(e_i−f_i)≥.897; the A and B words need not be independent.

For a subset J of ports form the score Π_{i in J}(2L_i Y_i). In the expansion of its mean any term missing an A_i factor for i in J vanishes: after tracing that block the term is independent of L_i by the replacement rule. For the full product the replaced signs have zero average, so only all retained on J contribute. Thus the conditional mean equals

    (Π_{i in J} q_i r_i) θ_J,

where r_Z=1, r_X=r_Y=2α²/(1+α²)>.59 and θ_J is the corresponding rotated Pauli moment. This identity holds for any number of blocks satisfying the same local channel and independent residual hypotheses. It does not require factorization of any auxiliary cumulants. The second moment of the score is 4^|J|, so this is not a dimension-free sampling result.

In a Z setting, 2 times the replacement indicator times S_i Y_i has mean q_i since the fresh sign is independent of the remaining state. Thus no gain oracle is needed. In the CIA1 attack the mixed substitution records expose the nuisance correlation which the shared label could not remove.

## CIA3 · PROVED · Charged reconstruction with perturbations

Use PBR3's public schedule: 9000 slots per unknown axis pair and 9500 each for the XX and YY references. These 100000 slots all use the independent labels. The references start as the known logical plus-X product in the shared static frame, also subject to replacement. The Z standards are unchanged by rotation about Z. Assume the physical profile of [654](../phase-654-matrix-loss-tomography/FINAL-MEMO.md) and PBR2's perturbation budget τ=.002. The latter proof keeps the actual bath directions and bounds operators before taking expectations. It is valid on the joint state here, even for entangled code and bath. The profile must be fixed before the private choices. The ideal comparison rows are used only at the actual history of each trial.

Pool gain scores from the 27000 unknown slots with the corresponding Z axis, clipping estimates to [.897,1]. Pool each single score over 27000 slots and each product over 9000. By subtracting conditional means, the innovations are orthogonal across trials. The respective RMS errors for gains, attenuated singles and attenuated products obey

    g=√(2/27000)+2τ,   m=√(4/27000)+4τ,   d=√(16/9000)+16τ.

Indeed single and product report errors per fixed branch are ≤2τ and ≤4τ respectively, and scores include inverse label probabilities. The gain indicator has probability one half. With q=.897 the corrected single and product RMS bounds are (m+g)/(q r_i) and (d+2g r_i r_j)/(q² r_i r_j), by telescoping the denominator errors against bounded true moments. No independence of the estimated gains is needed. Pauli inversion followed by density projection gives rotated mean squared Hilbert–Schmidt risk below .131188.

Each port reference vector uses two single scores with population length ≥q·.59. As in PBR3 its direction estimates the offset; a zero vector uses any direction. The additional squared displacement is bounded in expectation by 16(√(4/9500)+4τ)²/(q·.59)². Combining RMS costs yields worst squared risk **below .334**. The smaller-plane minimax lower bound .5 still holds for protocols accessing only one incident mode per copy in the independent subexperiment of CRR2. Local replacements allowed here also preserve that example's blindness: tracing either block kills the distinguishing all-h versus all-p coherence. This comparison does not cover arbitrary coherent preprocessing before restriction.

## OPEN

The intervention requires private independent source-side swaps on energy-projected orbitals. A finite causal implementation and imperfect substitutes are unpriced. Conditional code stability is stronger than a fixed unconditional one-copy marginal. Separate access to the source blocks, reference preparation and the independent exterior modes remain physical assumptions. Nothing in the count cancellation certifies that the environment was entangled.
