# CLOSED · Lossless rigidity from one-, two- and three-mode tests
## Record check
[Coverage](bibliography/). Reopen [1727 D](../phase-1727-vacancy-gap/FINAL-MEMO.md). The extension from bounded connectivity to a participation condition via compactness was developed after design. Priority OPEN.

## LR1728A · PROVED · Local rigidity
Use [1726 A](../phase-1726-exposed-charge/FINAL-MEMO.md) with n inputs and n slots, no loss. For one slot let V_i be its four-by-two restriction of the two columns of signal i. Let A be the compressed covariance from occupied Slater spectators. For arbitrary pure input spinors u_i the slot covariance is
    K=A+Σ V_i u_i u_i* V_i*.
The probability that a specified subset is occupied is the corresponding principal minor of K: expanding the squared wedge contractions gives the Gram determinant. The following algebraic lemma holds even for countably many maps with A≥0 and A+Σ V_i V_i*≤I. The sum converges uniformly by summability of squared Frobenius norms.

Put P={0,3}, Q={1,2}. Test total number, the two within-pair number differences, all n_r n_s for r in P and s in Q, n_0(1−n_3), and n_0 n_3 n_1. All are charge functions since the only ambiguous words are 03 and 12. If their expectations are invariant under simultaneous spin rotations for every product input, all V_i vanish.

First, fixing a site i, its traceless coefficient for each linear test must vanish (average the other spinors uniformly). Thus V_i* V_i is scalar, and the two row projectors within each pair have scalar difference. A difference of rank-at-most-one positive matrices in dimension two cannot be a nonzero scalar, so paired projectors coincide. For a nonzero V_i this gives equal-length rows, parallel within pairs and orthogonal across pairs, since the two representative projectors sum to a positive scalar identity.

Next choose r,s across pairs and let R_i be the corresponding two rows of V_i, a nonzero multiple of a unitary for each contributing input. The term involving two distinct inputs i,j in the coincidence determinant is
    |det(R_i u_i,R_j u_j)|².
Its dependence on their Bloch vectors is a positive multiple of 1−b_iᵀ O b_j with O a proper rotation induced by the relative unitary (use the two-vector Gram determinant). No other term contains both. Common rotation invariance therefore forces O to commute with every rotation, hence O=I (commuting with all axial rotations preserves each axis and det O=1). Thus R_i,R_j are proportional. Overlapping choices of the cross pair give the same proportionality since their shared row is nonzero. All nonzero V_i are proportional.

Rephase rows and rotate the input basis. On equal input spinors (α,β) the covariance now reads A+λ vv*, where λ>0, v=α e+β f, e=(|0⟩+|3⟩)/√2 and f=(|1⟩+|2⟩)/√2. In each cross coincidence the coefficient of α conjugate(β) forces the corresponding cross entry of A to vanish. Comparing pure e and pure f in those same determinants forces all four diagonals of A equal to a. Put z=A_03. The increment in the 03 determinant from adding λ ee* is λ(a−Re z). The exclusive test n_0(1−n_3) therefore requires a−Re z=1/2. But the triple coincidence 031 at e minus its value at f is now
    λ[a/2−(a²−|z|²)/2]=λ[1/8+(Im z)²/2]>0.
This contradiction proves the lemma. It uses neither a genericity assumption nor cancellation of spectator correlations.

## LR1728B · PROVED · Uniform local witness for a visible input
Fix η>0. If max_i ‖V_i‖²_F≥η, some test F above, axis h=x or y and nonidentity Pauli string B on at most three input sites obey
    |2^(−n) Tr(i[S_h,E_F] B)| ≥ c(η)>0,
where E_F is the compression of F to the input code and S_h the input Pauli sum. Moreover each site in B has squared slot weight at least a(η)>0. Constants are existential.

To prove this, suppose the assertion fails with both thresholds 1/j along a sequence j→∞. Sort sites by decreasing weight and pad with zeros. Extract a diagonal subsequence with all individual maps convergent, also the spectator matrix and the total Σ V_i V_i* convergent to A and H respectively (A denotes the spectator limit). Then H≥Σ V_i V_i* for the limiting maps. Replace A by A'=A+(H−Σ V_i V_i*)/2, still admissible.

Here is why this replacement preserves each finite Bloch coefficient. Under independent uniform pure spinors, the centered covariance sum beyond index L has expected squared Frobenius norm bounded by Σ_{i>L} ‖V_i‖⁴_F≤16/(L+1), uniformly, since the total weight is ≤4. Its mean is handled by the total matrix limit. Thus on the common product probability space K converges in mean square to the covariance with A'. Principal minors are Lipschitz on this compact set. Their expectations against each fixed product of Bloch coordinates therefore converge. The test functions have multilinear Bloch expansions of degree at most three: a rank-one update enters each determinant at most once, and each spinor projector is affine in its Bloch vector. The coefficients are exactly Pauli expansion coefficients, obtained by integration against the corresponding coordinate product times three per site. Commutation with the collective spin sum mixes only coefficients of the same support, by the single-site Pauli commutators.

Every finite support on nonzero limiting maps eventually clears the site threshold. Thus both infinitesimal rotation derivatives vanish coefficientwise in the limit. Supports involving a zero map are absent. Each fixed support transforms in a finite-dimensional rotation representation generated by the x and y axes, so all coefficients are invariant under common rotations. This implies equality in product L² by density of finite-coordinate functions (the expansions lie in the closed multilinear span). Uniform convergence of the limiting covariance makes the functions continuous on the product of spheres, with full support measure, hence invariant everywhere. The leading site still has weight ≥η, contradicting A.

## LR1728C · PROVED · Extensive loss with no fan-out restriction
Suppose at least βn slots satisfy B with the same visibility threshold η. Take their witnesses with signs chosen for positive pairing, retaining at least βn/2 for one axis. Each input has total squared weight two across all slots. Thus greedy selection gives at least βna(η)/12 slots with disjoint Pauli supports: selecting one removes at most 3·2/a(η) choices including itself. Write m for the selected count.

Use the purification and commutant test of 1727 A at t=1 with W=Σ F_s⊗B_sᵀ. Realize each Pauli factor by the corresponding number-conserving bilinear on its two reference modes. On the one-particle code it acts exactly as required. The numerator before squaring is ≥mc(η) since the central state is tracial on the code and S preserves it. The variance is ≤C₀ m with
    C₀=256·(32·25^8)².
Indeed each F_s has at most four occupation monomials of length ≤6 and each B_s at most eight bilinear products of length ≤6 in elementary fields. Fix a term and factor index, ordering physical occupations by slot row and reference factors by selected input. Across selected slots the physical rows are orthonormal and the reference sites disjoint. Thus every factor family is Bessel with bound one, even though unselected weak couplings overlap globally. The iterated derivative estimate of 1727 C applies verbatim with 32 terms, length 12 and m summands, giving 32·24^r √m at derivative order r. The same local eight-Majorana projection estimate gives the displayed C₀.

Consequently the sum of directional energies satisfies
    F_total ≤ 2n − n β a(η)c(η)²/(48 C₀).
For at most d contributing signal inputs per slot, at least n/3 slots have total signal weight ≥1 by the total 2n and cap four. Take β=1/3 and η=1/d. No bounded component size or independence of slots is needed. The conclusion also holds in dense networks retaining such a visible fraction.

## LR1728D · NO-GO · What this cannot decide
A sequence approaching normalized energy two must have vanishing mean maximum slot weight, equivalently n⁻¹ Σ_{s,i} ‖V_{si}‖⁴_F→0. Indeed C forces the fraction above every positive threshold to vanish, and slot weights are bounded. Conversely the squared maximum is bounded by the sum of squares, which is at most four times the maximum. This is not sufficient for saturation: the full Fourier family with opposite columns in [1715 C](../phase-1715-charge-deficit/FINAL-MEMO.md) has weights 2/n and kills the entire y tangent by a rail phase character, still present with total phases. OPEN — decide the fully dispersed case and quantify the rigidity constants.

## LR1728E · NUMERICAL · Checks
[Replay](experiments/local.txt) checks the charge table, triple identity on a rational grid and example rotations. No finite check certifies compactness or priority. All pillars remain open.
