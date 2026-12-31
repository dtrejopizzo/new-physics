# CLOSED · Coherent encodings beyond the reduction test

## Record check

[949-1](../phase-949-separable-extension-floor/FINAL-MEMO.md) excluded reduction-positive counterexamples. [945](../phase-945-centralizer-fidelity/FINAL-MEMO.md) gives B and the slot converse. [Design](DESIGN.md), [metadata](bibliography/). The construction below is analytic. No priority claim.

## ECS1 · PROVED · Common recovery from unitalized channels

Let A and B be trusted and visible qubits. Fix orthogonal isometries W_j from a logical qubit L into B tensor E, meaning W_i* W_j=δ_ij I. For positive fixed weights w_j summing to one consider

    ρ = Σ_j w_j (I tensor W_j) ζ_j (I tensor W_j)*,

where each two-qubit ζ_j has both marginals tracial. The ζ_j can vary arbitrarily and continuously across the family. The memory marginal Σ w_j W_j W_j*/2 is fixed and faithful when the ranges span. E can have countably infinite dimension with a complete countable family. The encoding and weights are known design data, not inferred from a degenerate spectrum. Each ζ_j is a mixture of maximally entangled vectors. Indeed its Pauli expansion has no local vectors, and a signed singular value decomposition by proper rotations makes its real correlation matrix diagonal. Implement these rotations by qubit unitaries. The three matched Pauli products are jointly Bell diagonal.

Let D_j be the channel tracing out E after W_j. Define the linear spin flip Θ(H)=Y H^T Y on a qubit and

    C_j = (D_j + Θ D_j Θ)/2.

The second summand is a channel since Kraus operators K become Y conjugate(K) Y. On Bloch vectors the spin flip negates all three coordinates. Hence C_j removes the translation of D_j and preserves its linear part. In particular C_j is unital and its trace adjoint C_j* is also a channel. Write γ for the visible joint state. Then

    γ₀ = Σ w_j (id tensor C_j)(ζ_j)
       = [γ + (Θ tensor Θ)(γ)]/2.

Indeed D_j changes the visible local vector by its translation and introduces no translation term into the correlation matrix because the trusted vector in each block vanishes. The simultaneous flip preserves all correlations and removes the local vector on averaging. Thus γ and γ₀ have identical optimal signed Pauli biases for every trusted axis (the signed visible matrix is traceless and depends only on correlations).

Use the single recovery which chooses j with probability w_j, applies C_j* to B and then encodes by W_j. It needs no ζ_j or signal parameter. In fact it returns the correct memory marginal on the tracial input, though the actual B marginal need not be tracial. Its root fidelity satisfies

    f ≥ Tr γ₀^(3/2) ≥ B(t)

at balanced orthogonal bias at least t. To prove this, refine each ζ_j into maximally entangled projections P with their mixture probabilities. For one such projection the root fidelity against the decoded block is

    √Tr[P (id tensor C_j*)(γ)] = √Tr[Q γ₀] ≥ Tr[Q √γ₀],
    Q=(id tensor C_j)(P).

The replacement by γ₀ is valid because Q has both marginals tracial. The inequality is scalar Jensen in the eigenbasis of γ₀. Average over the refinement and slots. Root fidelity is concave under simultaneous mixing by outcome-wise Cauchy–Schwarz for each POVM, and isometries preserve it by compression and extension of tests. The average Q is γ₀, giving the first bound. Countable mixtures follow by the same outcome inequality. The second bound is the spectral tangent argument of SEF1. This recovery is not the independent replacement rule of 949.

## ECS2 · PROVED · Faithful countertest and sharp infimum

For every 0<t<1 the worst optimal common squared fidelity stays B(t)² even restricting this class to faithful memory, strict reduction violations for every member and no preserving expectation.

Take m permuted Bell slots from CRF3, using equatorial queries as in SEF2, with rational proportions at bias b>t approaching t. Let s=t/b, and choose two real orthonormal bases (e_0,e_1) and (g_0,g_1) of a hidden qubit with 〈e_k,g_k〉=s for k=0,1 by a planar rotation. The hidden space is this qubit times an m-dimensional register. In each slot l use two encodings k=0,1 given by

    |0〉 ↦ |0〉 |e_k〉 |l〉,      |1〉 ↦ |1〉 |g_k〉 |l〉.

They have orthogonal ranges spanning memory. Give them weights (1−ε)/m and ε/m with 0<ε<(1−s)/2, and the same assigned Bell projection within each pair. Both induced channels preserve populations and multiply coherences by s. The visible input is therefore the old slot mixture dephased by s, at exactly t. A continuous orbit of common trusted rotations around Z can be included since the original two equatorial correlation lengths coincide and their vectors are orthogonal. The finite subset suffices for the converse.

Memory is faithful with conditional hidden qubit densities in the two visible rows given by diag(1−ε,ε) in the e and g bases respectively, tensored with the uniform slot law. They differ. Preservation by a conditional expectation onto the visible factor would require product memory by bimodularity. For the reduction test the full state has eigenvalue (1−ε)/m. The hidden marginal ν has norm at most (1+s)/(2m), since in each slot it averages the two k-dependent mixtures of |e_k〉 and |g_k〉 with equal weights within each k, each such mixture having top eigenvalue (1+s)/2. Thus the displayed full eigenvalue exceeds ||I_AB tensor ν||. Every member violates reduction and is entangled across AB versus E.

For the converse simulate any proposed recovery from the original unfiltered input by dephasing it by s first. Decode the output by measuring the orthogonal encoding ranges, applying W_j* there and retaining l but forgetting k. This channel returns every ideal encoded target exactly to its original permuted Bell target. Monotonicity by pulling back POVMs implies the original game can attain at least the proposed fidelity. CRF3 bounds its worst root fidelity by B(b). Taking b down to t proves sharpness. No continuity assumption on optimal channels enters. This argument uses positive ε at each instance and gives no uniform lower bound on memory eigenvalues.

## ECS3 · PROVED · Positive lift defect in the same test

In the Hilbert–Schmidt realization with visible tracial reference, V sends a visible matrix unit |i〉〈k| to that unit tensored with √ν_k, where ν_k is the conditional hidden density of the input column. W sends it to the same unit tensored with √ν_i by adjunction twice, just as in MLA2 without requiring simultaneous diagonalization. The trusted factor passes unchanged. The distinct conditional densities and nonzero visible off-diagonal block of γ (hence of √γ) force δ>0. Thus a positive lift defect and failure of reduction together still do not force a violation of the floor.

## Limits and next dependency

The proof exploits a common orthogonal decomposition with tracial logical and trusted marginals inside each slot. General fixed-memory extensions can have coherent cross terms between slots or biased trusted blocks. Next test cross terms that vanish under trusted trace, preserving the same full memory. Keep the unrestricted frontier and all program gates open.
