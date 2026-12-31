# CLOSED · Full extension recovery and the order of optimization

## Record check

[942-2](../phase-942-two-axis-recovery-frontier/FINAL-MEMO.md) left open recovery beyond a decoded qubit. [Design](DESIGN.md) and [metadata](bibliography/). The change is the output algebra and the order of optimization. No numerical inputs.

## EXR1 · PROVED · Sharp full-state guarantee

Let A be the trusted qubit and N ⊂ M a unital inclusion of von Neumann algebras. Fix a normal state ρ on A tensor M with ρ_A=I/2. Use the delayed score t on its restriction to A tensor N, with axes, weights and polygon L_c of TQRF1. Define R as the supremum of squared fidelity to ρ after a deterministic normal channel from N to M on the restricted state, leaving A untouched. Channels are specified by normal unital completely positive Heisenberg maps in reverse. The channel may depend on ρ. Then

    R ≥ F ≥ L_c(t).

The infimum of R at each t over these instances equals L_c(t), even requiring type III factor memories and ambient factors. This is a worst-instance equality, not equality for every fixed inclusion.

Proof. Define squared fidelity by the infimum over finite POVMs of the squared classical affinity (sum of square roots of paired probabilities, then squared). Pulling tests back proves monotonicity. For a finite matrix pure target ψ the value is its overlap probability with the other state σ. Indeed each effect E contributes at least |〈ψ,E√σ v〉| for unit v by Cauchy and the trace bound. Sum and choose v parallel to √σ ψ when nonzero. Testing the target projection gives the reverse bound.

Define T(x)_ij = 2ρ(e_ij tensor x) on M. It is normal and unital by the marginal condition. For a positive matrix [x_kl] and vectors v_k in C² the quadratic form of [T(x_kl)] is twice ρ applied to the sum of |conj(v_k)〉〈conj(v_l)| tensor x_kl, positive by compression of [x_kl] with the matrix having columns conj(v_k). Thus T is completely positive. Sending half of the normalized Bell state through this preparation channel gives ρ by checking matrix units. Follow the optimal 942 decoder by T in state order. Monotonicity proves the claim. This needs neither a trace on M nor a conditional expectation onto N.

## EXR2 · PROVED · Sharpness and min-entropy interpretation

Take the finite flagged extremizer at each score in 942. To enforce the tracial marginal, average it with a flagged copy rotated by π about a direction perpendicular to both axes. The two queried signs reverse, preserving their norms in separate blocks. Bell recovery is unchanged since each trusted unitary can be cancelled on the decoded side by its complex conjugate, and a decoder restricts to channels on each flag. The only polarized vertex is the product along the longest signed sum, whose Bloch vector cancels. Use a full matrix flag register with block diagonal states.

Purify this finite accessible state into a larger memory M containing N as a tensor factor. The pure target has equal Schmidt coefficients, hence is a Bell vector encoded by a memory isometry W. A channel back to a qubit compresses by W* and sends the lost trace to I/2. It sends the target exactly to Bell. Following any recovery by this channel bounds its squared fidelity by F. Tensor both memories with the same type III factor in a common normal product state if desired. Slicing out this spectator leaves the same accessible F (any decoder can simulate the spectator), and discarding it before compression still gives the reverse inequality. This proves sharpness including t=0 and parallel axes with the last segment omitted.

For clarity define the operational conditional min-entropy in bits by H_op = −log₂(2F) for this qubit task. Thus its exact maximum is −log₂(2L_c(t)). No identification with relative entropy loss is needed or claimed.

## EXR3 · NO-GO · A single recovery across unknown extensions

Fix a Bell pair on A and N. Append one of m mutually orthogonal hidden labels in M. All restrictions coincide with t=1. Every common recovery produces the same output for all labels. Its squared fidelities are bounded by the respective output label probabilities by testing that label, so the worst is at most 1/m. Appending a uniform label attains equality by the pure-target formula. A common type III spectator preserves equality by appending and discarding. Even the relative entropy loss can be arbitrarily large at this score. Compare label one against a mixture with probability ε on one and 1−ε on two. The common Bell factor cancels on its support and the diagonal log ratio gives log(1/ε) before restriction and zero after (finite example).

The quantifiers are essential. A known-state channel may encode the entire target marginal on M in its design. It is not an experimental reconstruction procedure for an unknown packet. Next test common recovery when the memory marginal is fixed and known across the family, excluding this label obstruction.
