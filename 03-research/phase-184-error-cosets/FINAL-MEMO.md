# CLOSED · Exact minimax reduction to a classical guessing problem

## Record check

[Product model](../phase-182-relational-minimax/FINAL-MEMO.md), [correlated model](../phase-183-correlated-memory/FINAL-MEMO.md), [literature](bibliography/). Route 183-1 reopens without the large no-fault mass assumption. Priority OPEN.

## ECS1 · PROVED · Error classes and feasible laws

Keep all JMC1 joint channel promises and the RMM1 full-load convention, including private shared classical randomness, arbitrary sector encoding and decoding, no bypass, no feedback and no extra entanglement. Identify each N-dimensional sector with a label of size M=N/2 and a bit within its complementary doublet. Number labels cyclically and use rail-one occupancy for the bit. Use n slots, binary histories S invariant under addition of a subgroup K of size h, and target T pinching into label strings and K character sectors. Each target block has dimension d=2^n/h, and there are L=M^n h blocks.

An error e=(a,b,z) shifts the labels by a in the n-fold cyclic label group and acts on the bits by X_b Z_z (bit flips and signs). Write [e]=(a,b,z+K). Define

    f_i(e) = 1{a_i=0 and b_i=0} (−1)^{z_i}.

For each s in S take all probability laws p on errors with (−1)^{s_i} E_p f_i ≥ c_i at every slot. Let Q be the convex hull of their distributions on classes [e]. The use of a convex hull is for testing randomized strategies. An average across incompatible histories need not itself satisfy the original promises.

For any admissible channel, pinch labels before and after it. Average over independent uniform label translations and logical Pauli strings applied before the channel and undone afterward. These controls preserve every marginal contrast: the input matrix units in that average connect opposite bits of the same label, the translation and X only permute these ordered pairs, and the two Z signs cancel. Spectator inputs are maximally mixed and output spectators traced. Label pinching also preserves these coefficients.

For each input label tuple and output label tuple the bit map is completely positive. Expanding each Kraus operator in Pauli strings and averaging conjugations removes every cross term: two different strings have opposite commutation signs with some Pauli, which pairs the summands. What remains is a nonnegative sum of Pauli conjugations. Uniform label translation makes every weight depend on labels only through their difference a. Trace preservation gives total weight one. The result is exactly a random error after label pinching, with no input-dependent probabilities. Its marginal contrast is E f_i by evaluating the ordered pair coefficient. Conversely every such law is realized by applying these errors after label pinching. This is a reduction for the specified objective, not a classical representation of the original channel on all experiments.

## ECS2 · PROVED · Sharp law

The exact worst-case half diamond error minimized over strategies is

    1 − t,       t = min_{q in Q} max_g q(g).

Equivalently t is the smallest cap on class probabilities in a finite linear program. Use nonnegative masses w(s,e) summing to one, require Σ_e w(s,e)((−1)^{s_i} f_i(e)−c_i)≥0 for every s,i, and cap Σ_{s,e:[e]=g} w(s,e) by t for every g. Zero-mass histories impose no condition. This description follows by conditioning on history.

**Upper bound.** There is a distribution r on guesses with r·q≥t simultaneously for all q in Q. Indeed the compact convex polytope Q is disjoint from the open convex set of vectors with every coordinate strictly below t. A separating linear functional oriented to be larger on Q has nonnegative coefficients because the open set is unbounded below in each coordinate. Normalize their sum to one. Its supremum on the open set is t. Conversely no distribution beats t against a minimizing q.

Pre-apply T and perform ECS1. Draw a class using r, then invert any representative. A correct guess leaves only Z_k for k in K up to a global phase. This acts trivially on the output of T. Thus a component of at least weight t is precisely T, and the remaining channel gives error at most 1−t. These permutations and bit operations on the occupation sector need not be passive one-body gates.

**Converse.** Take minimizing masses w and realize their conditional error laws as in ECS1. For each history also average over adding a uniform k in K to z, shifting s by the same k. Each constituent is an allowed channel because the corresponding f_i and sign transform together and S+K=S. Only this adversarial mixture is used to bound performance. Its exact error probabilities are q([e])/h. For each input label tuple j a Kraus matrix before weighting is

    |j+a〉〈j| ⊗ X_b Z_z.

These matrices are mutually Hilbert–Schmidt orthogonal over j and e, with squared norm 2^n. Hence the unnormalized Choi matrix is bounded by (2^n t/h) I = d t I. By factoring the positive Choi difference, the mixture is dominated in completely positive order by the map ρ ↦ d t tr(ρ) I.

Fix any strategy seed. Trace-preserving encoding and decoding Λ (here Λ denotes just the decoder) therefore give domination by ρ ↦ d t tr(ρ) Λ(I). Test a uniformly labeled maximally entangled state within each target block against the matching projector with its label retained in a reference. Its pass probability is bounded by

    d t Σ_j tr(P_j Λ(I))/(L d²) = t

because tr Λ(I)=Ld. The ideal target passes with certainty. Averaging seeds leaves the bound unchanged, so some admissible channel incurs error at least 1−t. The converse allows coherent encoders mixing all labels. Together the bounds prove equality without an assumption that faults are sparse.

## Boundary

The law quantifies the largest class weight an adversary is forced to leave under the observed marginal constraints. It applies to the specified block load and joint channel, not to an arbitrary smaller code, measured device or unrestricted infinite algebra. JMC2 already solves the dominant no-fault case. Next evaluate the program analytically below that regime and test whether sector dimension changes the result.
