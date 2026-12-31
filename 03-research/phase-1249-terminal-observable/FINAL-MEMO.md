# CLOSED · What must survive the last storage interval?

## Record check

[Design](DESIGN.md), [screen](bibliography/), [fixed capacities](../phase-1248-charge-capped-recovery/FINAL-MEMO.md), [spin readout](../phase-1244-recycled-stream/FINAL-MEMO.md). Stop after the last signal update, before any number of further diagonal phase kicks. Keep total weight q, spin history and erasure flags as in the original decoder. Work within one q sector. Its ordered logical basis has d elements. Choose ordering so the relative first moment lowers the index. For a report angle φ, the required moment is the operator T giving E exp(iφ)=Tr ρT. This preserves expected squared chord loss for every input and true angle, without necessarily preserving higher harmonics or the outcome law. Total-weight pinching is harmless because T is block diagonal. The storage channel includes arbitrary mixtures of diagonal rotations, in particular complete pinching in second-bank weight. No protected record of the input outside the stated registers is allowed.

## TO1249A · PROVED · Rigidity at fixed readout

Suppose the decoded output must again be a d-dimensional quantum system with fixed moment S=Σ_{j=1}^{d−1}|j−1⟩⟨j|. Even preserving just the uniform mean cosine on one orbit ψθ=Σ_j a_j exp(ijθ)|j⟩, with all a_j strictly positive and normalized, forces the intervening channel to be the identity. Indeed let V be its isometry including all discarded systems and put v_j=V|j⟩. Integration leaves the sum of a_{j−1}a_j times Re⟨v_{j−1},(S⊗I)v_j⟩. Each real factor is at most one and the identity channel attains all ones. Equality therefore requires v_{j−1}=(S⊗I)v_j. Iterating to the bottom without norm loss forces v_{d−1}=|d−1⟩⊗e for a single unit environment vector e. Every other column has the same environment. Conversely identity suffices.

This also applies if S is fixed as an operator by the dual channel. It concerns the unweighted chain, realized on full symmetric spin branches. With complete pinching of a nondegenerate sector and only classical side records, the intervening channel factors through a classical register. Such a channel cannot be identity for d≥2: applying it to half of a maximally entangled pair produces a separable state, whose overlap with that pair is at most 1/d by Cauchy-Schwarz on product vectors. Missing orbit coefficients or a different decoder invalidate the rigidity argument.

## TO1249B · PROVED · One shared classical bit suffices for the actual weighted shift

Allow a different terminal decoder. In RC1244 the spin lowering coefficient divided by its maximal-spin value is in [0,1]. The reference shift contributes unit weights. Thus at fixed q the moment is a weighted chain T with entries T_{j−1,j}=t_j, |t_j|≤1, all other entries zero. Pad missing positions by zeros. For d≥2 form two cyclic unitaries U₊ and U₋ with the same edge positions carrying phases

    exp(i arg t_j ± i arccos |t_j|),

using zero argument for zero weights. Complete each cycle by the wrap entry at (d−1,0) equal to +1 or −1 respectively. Each matrix is a permutation with unit complex factors, and their average is T. The scalar case needs only a randomized report of the specified mean.

Draw a fresh fair classical bit independent of the input. Within each sector rotate the chosen unitary's eigenbasis into distinct physical occupation pairs of that same weight. Store the bit. Any subsequent diagonal kicks leave the populations unchanged. Count the pair and report the argument of its assigned eigenvalue using the bit and sector. Spectral resolution gives U₊ or U₋ as conditional moment and exactly T after averaging. This uses invariant basis changes, no persistent neutral quantum memory, and one extra classical bit shared across the delay. A fixed measurement seed available at both ends would itself be side information. The conditional moment need not equal T for either bit separately.

For the 1248 window physical pair indices range from max(0,q−2400) to min(q,1390), logical indices from max(0,q−2330) to min(q−70,1390). The latter fit for every sector. The [check](checks/terminal.py) and [receipt](experiments/terminal.txt) verify the counts. This replaces protection only for the terminal delay. Pulse errors, amplitude loss and additional incoming probes are excluded.

## TO1249C · PROVED · Sharp classical alphabet for an unweighted chain

If complete pinching is possible and only m distinct classical records survive, arbitrary preprocessing and postprocessing give S=Σ z_l E_l with a POVM E and |z_l|≤1. For d≥2 exactly d+1 records are necessary and sufficient for this operator identity.

To prove necessity stack the square roots of E_l in an isometry V and put Z=diag(z_l I). For v_j=V|j⟩ the unit shift entries force Zv_j=v_{j−1} for j≥1. Thus v_{d−1} is supported only on unit-modulus blocks and the same holds for all columns. On this support Z is unitary. The vector Zv_0 is orthogonal to every column because S|0⟩=0. Hence v_{d−1} and its first d powers under Z form d+1 orthonormal vectors. Their span has dimension at most the number of distinct occupied scalar blocks, proving the bound.

For sufficiency use the d+1 roots exp(iφ_l) and effects |u_l⟩⟨u_l|/(d+1) with entries (u_l)_j=exp(ijφ_l). Root summation gives identity at harmonic zero and S at harmonic one. A single grid of only d roots would retain a wrap term. Thus in a full d-pair sector with no record other than occupations, arbitrary preprocessing cannot realize S. One additional binary register is minimal in whole bits for uniform protection over sectors containing such a chain. For example q=1896 with an even, sufficiently large survivor count and maximal spin admits all 1391 logical positions. The lower bound allows random postprocessing but excludes a shared setting or earlier outcome retained elsewhere. It is a worst-case dephasing result, not a lower bound for one known weak kick or for weighted chains in general.

## OPEN

After the final probe, changing the decoder removes a full-state requirement. Earlier in a stream, subsequent rotations can mix the stored populations. Determine which operator system is generated by all remaining signal updates and whether classicalization remains exact even one step earlier. No claim of a reduction in the 199-level running code during acquisition or of experimental viability. Priority open.
