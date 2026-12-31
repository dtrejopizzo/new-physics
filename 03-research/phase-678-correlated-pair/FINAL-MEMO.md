# CLOSED · A correlation-blind first moment and a swap-sensitive risk

## Record check

[677-1](../phase-677-unknown-flags/FINAL-MEMO.md) used iid inputs. Reuse the [676](../phase-676-finite-ball/FINAL-MEMO.md) random rotations and [673](../phase-673-compressed-pair/FINAL-MEMO.md) 92 effects. [Search limits](bibliography/README.md). The weights, correlation budget, memory packing and shrinkage were selected during analysis. [Constants](checks/swap.py), [receipt](experiments/swap.txt). The previous twelvefold output grid could overflow a signed 19-bit word; sixfold scaling suffices here.

## CSP1 · PROVED · Operator identity on every two-register input

Keep the report S_i=Tr(P_i R) from FBR2 for each of 63 traceless Pauli strings. Independently randomize the Clifford frame of each group and undo the coordinate permutation and signs. Report Y=5S on a symmetric result and Y=9S on an alternating result. On a singleton report Y=9S. For any joint two-register density, including one entangled with other registers, the averaged pair first-moment operator is exactly

    M_i=P_i⊗I+I⊗P_i.

Indeed on identical products the linear coefficient from the two sectors in FBR2 is (5·9·28+9·7·12)/(16·63)=2, and the quadratic term is zero because 5·3·9·28=9·5·7·12. The constant vanishes by sign averaging. Each effect commutes with swap, as does M_i. Equality on identical products implies equality of these operators: the difference defines a symmetric real bilinear form on Hermitian matrices, zero on the diagonal of the positive cone by homogeneity. This cone has interior so the quadratic polynomial vanishes everywhere. Polarization and spanning by tensor products finish the proof. The two weights are unique among constant sector weights with this identity by the two independent coefficient equations (the traceless square is nonzero for a sum of two independent commuting Paulis). The singleton mean operator is P_i by FBR2.

The squared norm of Y is 700 on symmetric outcomes, 972 on alternating outcomes and 567 for singletons. Consequently the pair second moment operator is 836I−136F for swap F. For any two disjoint groups of the same label, the expectation of their report dot product equals the sum over cross-site pairs of 8⟨F_jk⟩−1 by the Pauli expansion of swap. This uses independent randomized POVMs and commuting group operations on disjoint registers, not independence of the input state. The different labels occupy different coordinate blocks. Thus even the quadratic risk needs only one- and two-register marginals of the source.

## CSP2 · PROVED · A finite correlated class

Keep UFL1's loss, radius r=.15 and iid classical labels of any unknown probability p. Given the entire label string allow arbitrary joint internal states with each site's marginal equal to its label density ρ_i. No assumption of factorization within or between groups is imposed. Schedule solely by flags using UFL2's one-register greedy rule with frame flushes. For same-label sites let

    c_jk=8⟨F_jk⟩−1−‖x_i‖².

This equals the sum of connected equal-Pauli correlations. Write P for matched site pairs and X for unordered same-label site pairs in different groups. Impose the following upper budget conditional on the flags, on the N live sites:

    2 Σ_X c_jk −136 Σ_P (⟨F_jk⟩−1/8) ≤ κ N.

This is a signed second-moment restriction, not a generic consequence of decay. For example matched swaps ≥1/8 and a sum of positive cross correlations ≤κN/2 suffice. All conditional products belong for κ≥0. By CSP1 the conditional variance trace of the sum of all reports embedded in the two coordinate blocks is at most

    409.5 N + 157.5 (number of singleton sites) + κ N.

Indeed subtracting squared group means can only lower the within-group terms; the remaining cross covariances give exactly twice the sum over X. The pair value at swap 1/8 is 819. This bound requires ideal rotations and readout. No simultaneous noisy guarantee from 677 is imported.

Use frames of B=2496 slots, 39 data frames and one drain frame, N=97344 and total 99840. The report grid is integral after multiplication by six: a symmetric ray gives twice a Pauli mean with denominator twelve, and coordinate wedges and singletons have integer reports before weighting. Magnitudes per arrival after scaling are at most 54 (a pair contributes at most 108). Thus 126 signed 19-bit words and one 12-bit count fit each outgoing frame. Use two buffers and one three-qubit waiting register. The public rotation tape and timing assumptions of 677 remain in force.

Estimate masses by empirical frequencies, and unnormalized internal coordinates by t/N times the report sums for t=.817, then project as in UFL1. Conditional means are exactly t f_i x_i with empirical frequencies f_i. For u=p(1−p), flag loss contributes 4u/N. Vector mean error contributes at most 2r²(1−t)²(1−2u)+4r²t²u/N. Using the singleton bound of UFL2 gives the uniform upper envelope

    (1+r²)/N + 2r²(1−t)²(1−2u)
      + 2t²[409.5+157.5(3u/(2+u)+1/B)+κ]/N.

For the separate lower bound use the fair independent product subfamily with all 99840 preparations in FBR1, giving L=1/(1/r²+99840·7(1+r²/.6)/(2·62²)). This compares minimax risks over the same class. It asserts no pointwise superiority on a particular entangled input. Bounding the concave singleton fraction by its tangent at 1/12 and testing both endpoints gives ratios below .9914 at κ=0 and .9971 at κ=3 by rational arithmetic. The margin is small.

## CSP3 · PROVED · Continuum examples and failure without a restriction

In the positive-band model choose eight orthonormal smooth spectral functions compactly supported strictly above the sea, one can use disjoint subbands. Use independent chiral input rails indexed by slot with one excess electron per rail. Ordered creation embeds the tensor product isometrically by CAR orthogonality, and local even bilinears act as matrix units. A separate orthogonal flag rail choice realizes each label. All packets have finite energy and temporal second moment by compactness and smoothness. This is an input embedding with ideal mode access, not exact finite-time sorting or interacting propagation on a single wire.

Take p=1 and prepare each consecutive pair in the normalized sum of |jj⟩ over the eight coordinates, with independent pairs. It has maximally mixed site marginals and swap +1. It belongs even at κ=0. An example with entanglement across measured groups takes four consecutive sites with independent maximally entangled symmetric links (1,3) and (2,4), repeated over four-site blocks. Choose a coherent superposition of the symmetric maximally entangled vector and an orthogonal alternating maximally entangled vector obtained by a real antisymmetric orthogonal matrix J made of two-dimensional quarter turns. The coefficient matrix (cos θ I + sin θ J)/√8 is proportional to an orthogonal matrix, so both marginals are uniform and swap is cos(2θ). Setting it to 3/8 gives c=2 on the links and zero otherwise. The measured pairs have swap 1/8. The cross budget is exactly 2N, covered at κ=2.

Without any budget even classical source memory defeats a universal rate. Set p=1 and choose a single latent sign with mean ±r under two rival sources. Given the sign, emit the same density (I+sign·P₁)/8 independently in every slot. Marginals have vectors ±r e₁. The complete experiment is a channel from one classical sign. With equal priors even observing that sign leaves expected posterior squared coordinate error r²(1−r²), hence at least 2r²(1−r²) in UFL1 loss regardless of copy count. Its positive cross sum grows quadratically. A correlation assumption is essential to the uniform conclusion.

## OPEN

Determine which dynamical electron sources satisfy the signed budget without conditioning on a receiver-specific pairing. Price a noncircular test of the budget, and include waiting decoherence before rotation. No laboratory or priority verdict follows.
