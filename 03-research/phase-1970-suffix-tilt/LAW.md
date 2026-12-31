# An exact coding exponent for overlapping energy filters
## Record check
[Design](DESIGN.md), [1966 A](../phase-1966-shannon-price/LAW.md), [1968 A–D](../phase-1968-cutoff-converse/LAW.md), [1969](../phase-1969-orbit-converse/LAW.md), [sources](bibliography/). Replace the full change of measure of 1968D by a path charging only its remaining suffix. The price of a soft label is derived below without assuming missing matrix entries.

## ST1970A · PROVED · Model and rate
Keep p,λ,R and the inversion regime of 1968 fixed. Use any finite energy prefix of length m, discarding the rest. Before disclosure save a standard Borel label and d levels, with arbitrary subsequent decoding. Require that the input POVM of the label be diagonal in the prefix energy basis and its density have rank at most d almost everywhere relative to its normalized trace law. Equivalently, writing μ_x for the conditional label law at string x, almost every label is supported by at most d possible strings (positive densities). There can be arbitrarily many overlapping supports. This includes every encoder with a revealed single Kraus operator per label having orthogonal nonzero columns, and the cell strategies of 1968D, including subsequent processing by keeping the original cell label. A cutoff can refine the erased part to singleton labels at no coherent cost. No restriction on decoding within a cell is used.

Let Δ_diag(d) be the infimal average sign Shannon deficit under these rules. In bits for source exponents let h be binary entropy and K(q) the Bernoulli relative entropy of q to p. Set q₀=1/2 if K(1/2)≤2, otherwise take the unique q₀ in (p,1/2) with K(q₀)=2. Then

    lim −log₂ Δ_diag(d)/log₂ d = 2/h(q₀).

Achievability follows from 1968C by inclusion. The same power holds for deterministic partitions by nesting. We prove the other direction in B–D. The case K(1/2)≤2 is exactly p(1−p)≥1/64. This is a statement about powers and permits subpower changes.

## ST1970B · PROVED · How much can a label change along one edge?
Write g for mean regret and take question X, of regret at most 2g. For the storage adjoint use its normal Stinespring representation W, suppressing the output representation. Take the stored posterior report first moment B and the optimal input T. For some sign and z in [32,33], let R_J=(zI±J)⁻¹ and D=R_B W−W R_T. Then

    s(D*D) ≤ (5/2)g.

Indeed 1966A integrates D* (zI±B) D, by the resolvent identity. Restrict to this interval of length one, use zI±B≥I, both sign states bounded below by (4/5)s and average. This choice is common to all edges.

For a measurable label event with stored central projection F, put L=W*FW. Commutation with R_B gives

    [L,R_T] = D* F W − W* F D.

For each prefix string x let e_x² be the conditional baseline expectation of D*D at x with the product thermal tail. Thus the p-product mean of e_x² is at most (5/2)g. Slice the commutator onto the prefix with that same tail. Its y,x entry has modulus at most e_x+e_y by Cauchy–Schwarz on W and D applied to the prefix basis vectors with common tail purification. Equivalently one may take the Stinespring representation on this product representation of the input. Because L is diagonal with entries μ_x(event), the sliced left entry is the event probability difference times the sliced flip entry of R_T. Take the supremum over events. By 1968A, for y obtained by flipping bit j,

    TV(μ_x,μ_y) ≤ (10·33²/λ) 2^j (e_x+e_y).

Here TV is the supremum convention. Writing a_j for this variation as a function of bits other than j gives

    E_p a_j² ≤ C 4^j g,     C=5(10·33²/λ)²/p.

Indeed the p-weighted average over bit j bounds p times the sum of the two squared errors. There is no factor equal to the number of labels. The inequalities also apply on a longer prefix N>m by refining the stored label with the energy word on the extra sites. Measuring those sites and ignoring that refinement in decoding leaves the original readout law unchanged. The refined supports still have size at most d.

## ST1970C · PROVED · Suffix replacement
Fix p<q≤1/2 with K(q)≤2. Suppose along increasing N that g≤2^(−(2+δ)N) for some δ>0. Use B on length max(m,N), extending the label if needed. Draw a common suffix beyond N from the original product law. Independently draw U of length N with bias q and V with bias p. Replace U by V in increasing site order. At step j the label TV change is at most a_j evaluated on V before j, U after j through N, and the common suffix. This is the reason only N−j tilted bits matter.

The likelihood ratio on those bits exceeds 2^((N−j)K(q)+δN/2) with probability O(1/N), uniformly in j, by Chebyshev under the tilted law (bounded single-bit variance). To sum over all steps without a constant error, use the simultaneous good event instead: the centered reverse partial sums have maximum absolute value above δN/2 with probability at most 4 Var_q(log₂(dq/dp))/(δ² N) by the independent-sum maximal inequality. Here dq/dp means the likelihood ratio for one Bernoulli observation. For completeness, stop the centered sum at first crossing. On each first-crossing event the remaining sum is independent and mean zero, so the final second moment dominates the squared threshold times the total crossing probability.

On the good event the expected contribution of step j, including its indicator, is bounded by

    √(C 4^j g · 2^((N−j)K(q)+δN/2)) ≤ √C 2^(−δN/4).

For this estimate enlarge the good event to the single suffix constraint before changing measure in the second moment of a_j. This avoids charging the likelihood of earlier U bits. Sum the bounds and charge the entire bad event only once using TV≤1 for the endpoints. Thus the expected TV between the label laws at U and V with the same suffix tends to zero.

## ST1970D · PROVED · Size obstruction
For each fixed common suffix and V, draw a label from the law at V. The probability that its support contains the independent U is at most the maximum q-product mass of any d strings of length N. Under the law at U the support contains U almost surely. These probabilities must differ by o(1) after averaging by C. For a finite number of strings choose the densities simultaneously and intersect supports with the fixed suffix. This also handles continuous labels.

If log₂ d≤N(h(q)−ε) for fixed ε>0, every such mass tends to zero. Outside a set of vanishing q-probability, each word has mass at most 2^(−N(h(q)−ε/2)) by the law of large numbers. This contradicts C. In particular take N=ceil(log₂ d/(h(q)−ε)) for 0<ε<h(q). Along any subsequence with loss exponent strictly larger than 2/(h(q)−ε), near-infima within factor two satisfy C for a fixed δ>0, impossible. The infima are positive by 1966. Send ε to zero and use q=q₀. This proves A, including the endpoint K(q₀)=2.

## ST1970E · NO-GO · Rank alone does not supply this proof
A full measurement in the product X basis with one-dimensional residual memory has rank-one label effects. Yet every energy word has the identical uniform label law, so every label supports all 2^m words and all edge variations vanish. Hence a support conclusion from rank alone is false. This is not a channel beating the power. It identifies the missing step for general coherent encoders. The bound of 1969 remains separate.

## ST1970F · NUMERICAL · Controls
[Output](experiments/control.txt) checks the path estimate on overlapping rational filters and the rank-only counterexample on finite words. These controls do not prove the asymptotic claim.
