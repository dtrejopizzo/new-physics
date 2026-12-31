# CLOSED · All finite spin lists with a visible qubit

## Record check

[962](../phase-962-centered-cone-recovery/FINAL-MEMO.md) left the upper branch open without opposite partners. Here a state-dependent comparison of scores is legitimate because the [953 channel](../phase-953-general-modular-recovery/FINAL-MEMO.md) is independent of the questions. [Design](DESIGN.md), [sources](bibliography/). The general-memory question is separate. Priority unresolved.

## VSS1 · PROVED · Exact spectrum program at every bias

Use the fixed faithful memory and tracial trusted spin game of 956. For this section restrict the accessible memory to a qubit. The full memory remains arbitrary. Take any finite unit directions n_j with positive weights w_j summing to one. Use the four sign triples e_i in {±1}³ with coordinate product −1, one for each joint eigenvector of the three matched Pauli products. For a probability vector p write l=Σ_i p_i e_i. Define

    T(p,O)=Σ_j w_j ||diag(l) O n_j||₂,   O in SO(3),
    b(p)=Σ_i p_i^(3/2).

The worst best common root fidelity at threshold t equals the minimum of b(p) over T(p,O)≥t. The feasible set is compact and contains a Bell vertex at every threshold in [0,1].

Proof. For each state write L for the real correlation matrix, L_ik=〈σ_i tensor σ_k〉. Traciality on the trusted side makes its signed memory matrix for n equal to (Lᵀ n)·σ/2. Its trace norm is ||Lᵀ n||, regardless of memory polarization. Reduce L to signed diagonal form by proper rotations on the two qubits. The Bell measurement in these coordinates has probabilities p_i=(1+e_i· l)/4, where l is the signed diagonal, so l=Σ p_i e_i. The reference probabilities are all 1/4 because the trusted reference is tracial and the Bell vectors have tracial marginals. Applying the measured bound of 953 to this partition gives root fidelity at least b(p). The score is T(p,O) for the trusted rotation O. This is a mathematical test on the joint state, not a physical Bell measurement required of the recovery.

Conversely use the Bell mixture in the chosen coordinates with hidden uniform permuted labels as in [945](../phase-945-centralizer-fidelity/FINAL-MEMO.md). Its optimal bias is exactly T and its worst common root is bounded above by b(p). Rational proportions suffice even at a boundary. Fix the optimal guesses for the target mixture. Their score is a linear functional of the proportions with value T at p. If a vertex scores higher, mix an arbitrarily small amount toward it before rational approximation. Otherwise every vertex in the support scores T and any rational approximation on that face suffices. The memory marginal is constant and faithful across each permutation family.

## VSS2 · PROVED · Visible flags and sufficient reductions

Allow a direct sum of visible qubits with a tracial trusted marginal conditional on each flag. The exact program replaces the set of points (T,b) by its convex hull before taking the lowest ordinate at abscissa at least t. For the lower bound use the flag and then each branch's rotated Bell basis. Signal and reference flag probabilities coincide. The bound in 953 therefore averages the branch costs with precisely the score weights. For the upper bound use the independent visible rotations and hidden permutations of [WRF3](../phase-954-weighted-recovery-frontier/FINAL-MEMO.md). The transfer argument uses only maximally entangled tests and the tracial visible input in each branch. The visible rotations preserve every optimized branch norm. Remove zero-weight branches, retain at most two points by planar convexity, and use the preceding rational approximation per branch. Thus even channels moving probability across flags are covered.

More generally the same lower bound holds for any accessible algebra if each member separately admits a finite flagged qubit readout on memory with tracial conditional trusted marginals and retained bias at least t. Indeed pull back the joint flag-Bell tests by this readout. The measured inequality extends to POVMs by the same normal measurement data processing in GMR2. The common recovery still uses the original reference and inclusion. The readout may be state-dependent as a witness, not as an implemented recovery. With at most ε loss the lower bound instead uses max(0,t−ε).

## VSS3 · PROVED · Unpaired cone, both branches

Suppose the axes are c e+s v_j as in 962 with zero transverse mean and 0<s²≤1/3. No opposite partners are required. For a visible qubit or the flagged class of VSS2 the entire formula of [961](../phase-961-paired-cone-frontier/FINAL-MEMO.md) holds from zero to perfect prediction. In fact its lower bound only needs the largest eigenvalue of the weighted spin frame M to be at most c².

To see this let α≥β≥γ be singular values of L. By scalar Cauchy–Schwarz,

    T² ≤ Tr(M L Lᵀ) ≤ c² α² + s² β².

For the second inequality separate a top left singular direction, use its frame weight at most c² and bound both other squared singular values by β². For centered cones M=c² eeᵀ+s² Σ w_j v_j v_jᵀ has the required norm. The synthetic pair c u₁±s u₂ formed from the top two left singular directions attains exactly the square root of this upper bound on both questions. Apply PCF2–3 to the Bell mixture of the same diagonal in these coordinates. Its Bell cost b(p) bounds that pair's worst guarantee from above by VSS1. Hence b(p) is at least the paired curve at T by monotonicity. The curve is convex by its branch derivatives and upward slope jump in PCF4. Thus flags do not improve this adverse value. Conversely the two Bell mixtures of PCF4 work at every azimuth with the same bias and cost. This proves equality. For the larger class of VSS2 readouts the same conclusion holds when the class contains these adverse examples.

Explicitly the squared value above c is

    [(1−q)^(3/2)+q^(3/2)]²,   q=(1−√((t²−c²)/s²))/2.

For example three unpaired tilted directions at azimuths 0,120,240 degrees with c=12/13, s=5/13 now have this exact flagged law above success 25/26. This statement does not extend the memory restriction away.

## Limits and next dependency

A strict violation below this curve by a general-memory family requires a member whose signal cannot be compressed to flagged qubits as in VSS2 while retaining the threshold, even in the limit by continuity. The argument does not assert such a compression exists. Conditional traciality is substantive: a classical label revealing a trusted Z eigenstate violates it despite a tracial average. Next test whether biased conditional branches can evade the bound. No conclusions about experimental implementation or priority follow.
