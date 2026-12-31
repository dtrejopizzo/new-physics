# CLOSED · Price of the selected coherence under matched collection

## Record check

[1106 DCC1](../phase-1106-direct-capture-cost/FINAL-MEMO.md) uses an absolute reference. [1104 OAB1](../phase-1104-occupied-aperture-bound/FINAL-MEMO.md) prices only the register. Here hold the embedding fixed between arms. [Search](bibliography/) incomplete. [Checks](checks/) verify scalar budgets.

## MAC1 · PROVED · Comparison and scope

Keep DCC1 notation, one positive band, one time interval, S=TW/(2πℏ), M=ceil(nδ²)→∞, D=ceil(√M). Compare the optimal summed explained payoff with its optimum after an independent fair head sign flip before collection (unrevealed). This removes just the head-tail blocks of the [1084 FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) experiment because rail scores commute with the flip. Both arms have the same aperture, background, prior and ideal local even POVM class. This is a source coherence contrast, not a separation from every competing detector on the unchanged source.

A positive difference of order δ requires S=Ω(M) for every independent background empty on the banks. Some encodings achieve it with S=O(M) in vacuum. With a filled negative-energy sea the same order suffices if log(1/δ)=O(M). More generally S=O(M+log(1/δ)) suffices there. No matching necessity for the extra logarithm is asserted.

## MAC2 · PROVED · Tail dimension converse

By the Jordan expansion in OAB1 it suffices to bound, for one selected rail, a local even contraction E between a unit head-plus-register input and

    Ψ_b = Σ_j a*(U_j b) a*(z_j) Ω / √M,

averaged over the D register basis inputs b. Here z_j are the M tail modes of that rail, Ω is the background vector, and the head bra uses the same b. The overall payoff scale is O(t), t=δ/128. The difference of suprema is bounded by the supremum of absolute differences.

Center energy and time coordinates, dropping separable phases. On the rectangle the Fourier exponential has argument of magnitude at most πS/2. Truncate before power k, giving rank ≤k and operator error at most √S (eπS/(2k))^k by the real Taylor integral remainder, the Hilbert–Schmidt bound and k!≥(k/e)^k. Choose k=ceil(16S+8 log(M+1)). The error ε is at most √S 2^(−k). Only S≤M needs discussion.

Rotate the tail basis so all except at most k vectors lie in the kernel of this approximation. On the retained span the average squared norm of the corresponding part of Ψ_b is at most k/M: the averaged reduced tail matrix is I/M by Weyl orthogonality. Its contribution is at most √(k/M). On the remaining span write the expansion as a sum with register vectors w_j(b) absorbing the normalization. Their squared norms sum to at most one for each b. Anticommute the tail creator to the left of the register creator, then commute it across E at cost at most 2ε per unit register norm by locality. The resulting term vanishes since the head bra has no selected tail electron. The total error is at most 2√M ε. Thus S=o(M) forces o(δ) contrast, including along subsequences. This argument allows arbitrarily entangled readout inside the interval.

## MAC3 · PROVED · Vacuum construction with no rate restriction

For K=M+3+D active modes (head, selected first rails and register), the construction in DCC4 gives a K-dimensional band subspace with time concentration above 1/2 for S=O(M). The positive compact band compression of the time projection thus has at least K eigenvalues above 1/2 by the variational principle. Pair each such eigenvector with a different unused eigenvector below 1/2 and choose a normalized combination with concentration exactly p=1/2 by linear interpolation of squared amplitudes. Choose all other A modes among unused eigenvectors with eigenvalues at most δ², possible by compactness on the infinite band space. All chosen modes are mutually orthogonal both inside and outside the aperture. Hence in vacuum collection is exactly an independent port split on each mode, with common probability p on active modes. This follows by expanding the two creations into orthogonal collected and missed components and tracing missed modes.

Write P=4c²/3, c=1/8, a=3/4. In the dephased arm the head yields at most apP. When A is missed on the head sector the rail trace kills every score, while on capture the normalized experiment has the original tracial rail mean. The unselected sectors similarly give at most δ²P since their transfer is diagonal in rail and sector and the missed trace has zero score (the scores are off diagonal). On capture each may have unequal rail transmissions, so to justify this last bound factor the filter as uniform δ² capture followed by a contraction. A failure in the second filter can be given zero reports in a simulation of the capture payoff. The full tracial sector optimum then bounds the subnormalized capture payoff. Selected diagonal mass is O(δ²). Thus the local optimum is at most apP+O(δ²).

Use [1105 AEI2](../phase-1105-adaptive-exchange-instrument/FINAL-MEMO.md) on the captured active modes with a local occupied auxiliary. Ignore the other ports. Account for the total Alice count including the auxiliary at the end, setting reports to zero if A was absent. On Bob absence send a fixed bit. The head still earns apP because the fourth-level phase never affects the head readout. The event both are captured preserves the head-to-selected-first coherence with factor p². Missing A kills it by orthogonality. When only B is lost the register trace keeps at most the identity Weyl, giving error O(t/√M) by OAB1. Selected diagonal costs O(δ²). The resulting excess is at least

    p² (1/π) 8c²t/9 − O(δ² + t/√M).

This pays for every trial. The optimized embedding can place unselected modes almost wholly outside the interval. For this reason the conclusion cannot be read as retaining the absolute baseline of DCC1.

## MAC4 · PROVED · Filled sea, controlled concentration

Take K as above, k=ceil(20(K+log(1/δ))), m=ceil((K+k)/2) and S=4m. DCC4 gives uniform missed amplitude ≤2^(−k) on the active subspace. Choose all other A modes orthogonal to it in the band and with time norm at most δ² on their span, by intersecting a low spectral subspace with its orthogonal complement to the active space. In the dephased arm arbitrary local measurements earn at most aP on the head. Unselected scores contribute O(δ²): for each sector the off-diagonal rail moments are O(δ²) by the creator commutation argument of DCC3, and the squared report penalty is nonpositive. Selected diagonal remains O(δ²). This upper bound does not assume vacuum erasures.

On ideal active modes alone AEI2 with zero reports for absent active A earns aP plus its linear term up to O(δ²). Unselected inputs have no active A, and the unused selected rails can be ignored exactly as zero-report exits since tracing them kills all cross terms involving them. Rotate the active measurement into the interval by DCC4. This changes the entire payoff by O(K 2^(−k))=o(δ), uniformly even on the unselected inputs and sea. This proves the stated sufficiency.

## Next decision · OPEN

Can the filled sea force a logarithmic overhead when M grows slowly, or can equalized background noise cancel in the matched contrast? Separately, test unchanged-source detector comparisons before interpreting source coherence as an architectural advantage. Priority remains open.
