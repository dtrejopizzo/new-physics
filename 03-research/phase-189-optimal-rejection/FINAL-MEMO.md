# CLOSED · Sharp accepted-error overhead at perfect completeness

## Record check

[Accepted maps](../phase-188-correlated-certification/FINAL-MEMO.md), [parity code](../phase-187-redundant-storage/FINAL-MEMO.md), [endpoint](../phase-180-algebra-certificate/FINAL-MEMO.md), [literature](bibliography/). Route 188-2 reopens with a matched converse. Priority OPEN.

## ORJ1 · PROVED · Minimax value

Use n≥2 half-filled slots with the JMC1 definition of marginal contrast. One arbitrary joint trace-preserving memory acts within their product space. Transmit k logical qubits, 1≤k≤n−1. Allow private shared randomness, general trace-preserving encoding and decoding with an orthogonal erasure output, no bypass, prior entanglement or feedback. Require perfect delivery (no erasure and identity including a reference) for every joint memory whose marginal contrasts are all +1 or all −1. For every other channel measure the half diamond distance of the decoded map to its closest ideal erasure channel, i.e. identity with a constant probability p and otherwise erasure, minimizing over p separately per channel. All maps average over the classical seed.

Put d=2^k and q=2^(n−1). The minimum worst distance is

    β = q(d²−1)/(d(q²−1)).

**Upper bound.** Use RSTG2 with r=n−1−k, accepting only zero syndrome. Its private bit reduction preserves the marginal contrasts as real Pauli coefficients. At the two ideal endpoints the resulting Pauli pattern is respectively all identity or global parity with probability one, by saturation of each marginal. Both pass perfectly. For arbitrary noise any Pauli anticommuting with parity is rejected, and parity itself or identity acts trivially. For any other commuting Pauli its quotient vector is nonzero in the binary space of size q². The error passes but acts nontrivially only if it belongs to the orthogonal complement of the random r-dimensional isotropic space and is outside that space. By the transitivity proof in RSTG2 this event has probability

    (2^(2(n−1)−r)−2^r)/(q²−1) = β.

Indeed stabilizer elements act by a scalar, and a commuting element outside the stabilizer has zero trace on the code by the projector expansion. Averaging over errors gives an accepted branch of weight at most β beyond perfect transmission. The pass probability is state independent, so matching that probability in the ideal erasure channel proves the upper bound.

**Converse.** Pinch all doublet labels, then pinch total rail-one parity. Call this map P. It is the half mixture of two allowed perfect channels, namely product label pinching with or without the global rail sign. Thus any admissible protocol passes P perfectly. Its blocks have dimension q. This statement is about the actual protocol, even if its encoder mixes the labels coherently.

For a fixed seed write E_j for encoding followed by compression to block j and D_j for the accepted decoder on that block. Almost every seed passes P perfectly: the averaged output on a normalized logical Bell input is the pure Bell state, forcing equality for almost every seed and hence equality as channels by the Choi representation. Now Σ_j D_j E_j is the identity, so each positive Choi summand has the same one-dimensional support or vanishes. Consequently D_j E_j=p_j id with Σ_j p_j=1. Since encoding preserves trace and decoding cannot increase it, tr E_j(ρ)=p_j for all logical states (each excess is nonnegative and the sum is zero).

For p_j>0, E_j/p_j has a trace-preserving inverse on its range given by the accepted decoder. More explicitly the d logical basis states have normalized outputs recovered perfectly by D_j. Their supports are orthogonal: pulling back each basis measurement effect gives expectation one on the corresponding output and zero on the others, putting the supports in its one and zero eigenspaces. The acceptance effect D_j*(I) equals one on each such support, so tr D_j(I_q)≥d.

Let B pinch the blocks and completely mix within each. On the normalized logical Bell input the accepted output for B is

    Σ_j p_j D_j(I_q/q) ⊗ I_d/d.

Its trace is at least d/q. The test accepting only delivered states orthogonal to the Bell vector therefore clicks with probability at least (d/q)(1−1/d²), as the Bell fraction of each such product is 1/d². This holds also after averaging seeds.

Inside each block the uniform conjugation by q² qubit Paulis is complete mixing, by cancellation of every nonidentity Pauli coefficient. Hence B=P/q²+(1−1/q²)F where F pinches and then draws uniformly among nonidentity Paulis in each block. This F is a valid joint channel independent of the seed. The test never clicks for P, so it clicks for F with probability at least β. Every ideal erasure channel assigns probability zero to this event for every p. This proves the matching lower bound with no assumption of state-independent acceptance on other protocols.

## ORJ2 · PROVED · Cost and scope

For r=n−1−k the exact value is 2^(−r)(1−4^(−k))/(1−4^(−(n−1))). Thus it lies between (3/4)2^(−r) and 2^(−r). Twenty syndrome bits suffice for a uniform distance at most 2^(−20), and nineteen or fewer cannot achieve it for any positive k. The first parity constraint costs one additional bit. The guarantee permits frequent rejection. It does not bound the error conditional on a rare acceptance or show that these collective controls are available in a chiral detector. Next test the cost of requiring nonzero acceptance under imperfect channels.
