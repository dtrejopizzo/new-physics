# CLOSED · Energy tails alone do not restore power stability

## Record check

Use [824](../phase-824-bayes-restriction/FINAL-MEMO.md) for the quadratic score identity and [829](../phase-829-arbitrary-depth/FINAL-MEMO.md) DEP2 for the finite blocks. DEP3 used an observed central label. Here neither the full algebra nor any access algebra has a nontrivial center. Orthogonal encodings are still used in the states. [Search limitations](bibliography/). Priority open.

## EFA1 · PROVED · One increasing sequence of factors

For each d≥2 fix the DEP2 spaces H_d and ancilla F_d before choosing the small parameter t_d. Take pairs of sites

    (ℂ vac ⊕ H_d), (ℂ vac ⊕ F_d)

in that order. Use the Hilbert space of square-summable amplitudes on basis strings eventually vacuum. Each finite prefix splits off as an ordinary tensor factor. Take M=B(H) on this space and N_k all matrices through the first site of pair k, tensored with suffix identity. These are increasing unital factors. Prefix matrix units between the prefixes of any two fixed strings converge strongly to the corresponding full rank-one matrix unit: on every basis string the actions eventually agree and the norms are bounded by one. Finite matrix truncations converge strongly, giving strong density.

Embed block d on the subspace with both sites of d active and every other site vacuum. Denote this subspace by V_d. Reserve all other strings for padding. Write n for the last nonvacuum pair of a string and take n=1 on the empty string. Each shell is finite. Order strings by n, starting at index one.

## EFA2 · PROVED · Fixed physical spectrum and recursive weights

Use a spin-polarized particle in a one-dimensional Dirichlet box of length l>0 and mass m>0. Identify the ordered strings with normalized sine modes sqrt(2/l) sin(jπx/l). In units E₀=ℏ²π²/(2ml²), the Hamiltonian h is diagonal with eigenvalues j² and domain sum j⁴|ψ_j|² finite. This real diagonal operator is self-adjoint since testing the adjoint against each basis vector gives the same maximal domain. Let B_d be the largest j² through shell d. The assignment of tensor sites to energy levels is an encoding choice.

Use unnormalized weights. Give the empty string weight one. Recursively choose block weights w_d>0, then t_d, then padding mass p_d>0 distributed uniformly over the remaining strings of shell d. Impose

    w_d, p_d ≤ 2^(−d) exp(−B_d²),
    w_d ≤ 2^(−d) min_{2≤i<d} l_i            (omit at d=2),
    l_d = w_d L_d,    j_d = w_d J_d,
    j_d ≥ d (2 l_d)^(1/d),    l_d < 1/4,
    p_d ≤ 2^(−d) min_{2≤i≤d} l_i.

Here L_d,J_d are the restricted DEP2 costs, and j_d is a weighted penalty, distinct from a mode index. At fixed positive w_d the choice of t_d is possible because the ratio j_d/l_d^(1/d) grows at least as a positive constant times t_d^(−2/d). Also require δ_d times each accessible trial operator norm at most one, possible by further shrinking. No subsequent choice changes an earlier block. The total weight Z lies between one and two.

On V_d use the angle states of DEP2 with weights w_d and on padding use the specified diagonal angle-independent weights. Divide by Z. The family is faithful, normal and smooth in trace norm by its bounded sine and cosine coefficients. The angle is identifiable already by compression to V₂. For every fixed β>0 the exponential energy moment is bounded uniformly over angles by

    [exp(β) + 2 sum_{d≥2} 2^(−d) exp(β B_d − B_d²)] / Z,

finite by completing the square. This uses only shell support, with no commutation of states and energy assumed. The full scores are the block scores and zero on padding by the normal equations. They commute. The first-moment excess identity extends to all bounded operators here by summing the normal equations, including off-diagonal tests whose contributions vanish.

## EFA3 · PROVED · Uniform failure for the fixed family

Let L(k),J(k) be the separate and additional shared costs at N_k. For separate trial estimates, on prefix sectors with exactly the two active sites of a single earlier pair d<k use its full scores. On the sector with only the first site of k active use its DEP2 trial estimates δ_k a,δ_k b, or instead the actual restricted scores of that block. Use the actual scores below, bounded by one by BRS1. Set both estimates to zero on all remaining prefixes. The sectors are orthogonal. These prescriptions define two self-adjoint prefix contractions, allowed as separate spectral measurements.

On earlier encoded blocks they match exactly. On V_k the weighted excess is l_k before normalization. Later encoded blocks have vacuum prefix, costing at most twice their weight. Padding through shell k−1 cannot imitate an earlier complete pair with all other sites vacuum, since that would be an encoded string. Padding from shell k onward costs at most twice its weight. Thus

    Z L(k) ≤ l_k + 2 sum_{d>k} w_d + 2 sum_{d≥k} p_d ≤ 3 l_k,

where the last estimate uses 1+6·2^(−k)≤3. In the other direction every shared prefix POVM compresses on V_k to an H_k POVM tensored with identity on F_k, even when effects mix prefix sectors. The full scores preserve V_k. Keeping only that block in the positive squared excess from BRS1 gives

    Z [L(k)+J(k)] ≥ l_k+j_k.

The same compression for separate estimates gives Z L(k)≥l_k. Consequently Z J(k)≥j_k−2l_k. Since l_k tends to zero and j_k≥k(2l_k)^(1/k), eventually J(k)≥j_k/4. For every fixed α>0,

    J(k)/L(k)^α ≥ k (2l_k)^(1/k) / [4 (3l_k)^α] → infinity.

Both costs vanish: one shared record can measure the earlier commuting full scores on their respective prefix sectors and report zero elsewhere. Only blocks from k onward and padding from shell k onward can contribute, with total excess at most twice their combined normalized weight. This also checks the qualitative stability limit independently.

## OPEN

This removes central access and even permits all fixed exponential moments of energy. It retains rare orthogonal sectors. A prefix matrix acts identically across infinitely many suffixes and may require transitions across arbitrarily high energies. State energy control alone does not price measurement bandwidth, work or locality. No transport dynamics, Fermi sea, chiral detector or general physical implementation is asserted. Test a bound on actual control transitions or on the state's distortion under a physically selected expectation.
