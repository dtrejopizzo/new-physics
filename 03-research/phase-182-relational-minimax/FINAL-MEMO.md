# CLOSED · The cost of unresolved sign histories

## Record check

[Sector and strategy](../phase-180-algebra-certificate/FINAL-MEMO.md), [single use](../phase-181-unsigned-memory/FINAL-MEMO.md), [literature](bibliography/). Route 181-1 reopens with parallel uses. Priority OPEN.

## RMM1 · PROVED · Exact full-load law

Take n parallel uses of the half-filled sector E of dimension N in ALC1. Input and output dimension is D=N^n. Allow arbitrary joint encoding and decoding with shared classical randomness, no bypass, feedback, postselection or pre-shared entanglement. Error is worst reference-assisted half trace distance to a prescribed pinching. Channels are products of unknown trace-preserving channels on E with real signed contrasts C_i satisfying |C_i|≥c_i≥1/2. Their negative signs form a string s in a nonempty public set S of binary n-tuples.

Within every complement doublet use the occupation of rail one as a bit. Write Z_s for the product of π phases on rail one in the indicated slots. Let K be a binary linear subgroup such that S is a union of R complete cosets of K. Set h=|K|. The target T first pinches into doublet labels per slot and then averages conjugation by Z_k over K. This is pinching into L=(N/2)^n h equal blocks of dimension d=2^n/h: two bit strings stay coherent exactly when their difference is orthogonal to K modulo two. In particular D=Ld. The minimax error is

    1 − (∏_i c_i)/R.

**Achievability.** Use independent private ALC1 wrappers and pre-apply T. For each negative contrast the averaged local channel has a completely positive component |C_i| times the locally pinched channel followed by the rail sign. Indeed conjugating its output by that sign makes the complementary coefficients positive, without changing diagonal survival, so the same subtraction proof applies. A component here means a summand with completely positive remainder. Products give the all-correct component with weight at least ∏ c_i. Guess one of the R cosets uniformly and apply its representative sign at output. A correct guess cancels the true sign on T because their difference belongs to K. The residual map after subtracting weight (∏ c_i)/R times T is completely positive and has constant trace factor, proving the bound with any reference. These controls require only passive phases, permutations and classical randomness.

**Converse.** For each s take local doublet pinching followed inside each doublet by the identity with probability c_i and the bit swap with probability 1−c_i, then apply the specified sign. These are admissible product channels of the exact signed contrasts since swaps reverse complementary units. Average uniformly over S only for the lower bound. Denote this average by B. On each string of doublet labels its Kraus list consists of the block-supported unitaries Z_s X_b weighted by square roots of probabilities

    w(s,b) = ∏_i c_i^(1−b_i) (1−c_i)^b_i / |S|.

Here X_b swaps bits in the selected slots. Distinct labels have disjoint supports. Within a label the operators are Hilbert–Schmidt orthogonal since a nontrivial bit shift has zero trace and a nonconstant sign character sums to zero. Each squared norm before weighting is 2^n. Hence the unnormalized Choi matrix of B, a sum of outer products of vectorized Kraus matrices, is bounded above by α I with α=2^n ∏ c_i / |S|. Equivalently B is dominated in completely positive order by α times the map X ↦ tr(X) I: the latter unscaled has Choi matrix I and a positive difference matrix factors into vectorized Kraus operators.

For any fixed seed and trace-preserving encoder and decoder Λ_in, Λ_out the composite is therefore dominated by X ↦ α tr(X) Λ_out(I). Choose a uniform target block j, store j in an untouched classical register and input a maximally entangled state of that block and a d-dimensional reference. The target passes the corresponding controlled entanglement projector with certainty. The composite passes with probability at most

    α Σ_j tr(P_j Λ_out(I))/(L d²) = α/d = (∏ c_i)/R,

where P_j is the block projection. One factor d comes from the reduced reference and one from the projector. This holds after averaging seeds and thus some allowed history incurs at least the claimed error. When all c_i coincide and only the two constant histories occur, each extremal channel is an identical repeated channel. The minimax value then persists even under that extra restriction.

## RMM2 · PROVED · Operational distinctions

For a stable unknown sign, S consists of the two constant strings. With K=S, each label and total bit parity supports 2^(n−1) coherent dimensions. At n=2, |01〉 and |10〉 within a fixed label encode a relational qubit unaffected by the global sign. With common floor c the full relational target has error 1−c^n. Keeping the absolute orientation instead takes K trivial and costs 1−c^n/2. Thus the phase ambiguity disappears on the relational target but coherence between the two parities is surrendered. This is not a lower bound for a single selected subcode with extra redundancy.

For at most J sign changes with either initial sign, choosing K equal to the constant strings gives R=Σ_{j=0}^{min(J,n−1)} binomial(n−1,j), by specifying change locations. Independent arbitrary signs yield R=2^(n−1). Alternatively taking K all strings in that last model removes all within-block quantum coherence. These examples falsify extension of the stable guarantee to unrestricted drift. No time correlations in the physical error channel conditional on a history are allowed here. Next remove this product assumption.
