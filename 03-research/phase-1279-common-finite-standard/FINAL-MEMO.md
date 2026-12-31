# CLOSED · A sharp common source span for matched, performance-separated references

## Record check

[Design](DESIGN.md), [screen](bibliography/), [MS1277](../phase-1277-matched-reference-separation/FINAL-MEMO.md), [LP1278](../phase-1278-local-reference-preparation/FINAL-MEMO.md), [finite acquisition](../phase-1272-stopped-phase-cost/FINAL-MEMO.md). Charge is integer relative rail occupation. Use one source state before the choice of target. Permit either deterministic preparation by charge-conserving unitaries with sharp ancillary charges, neutral controls and disposal. All other asymmetric inputs are excluded. The chosen pure target alone enters sensing. No postselection, residual memory or source return is assumed. Price the occupied charge span of the source, not the energy of creating that source. Sharp offsets and multiplicities are separate.

## CF1279A · PROVED · Exact common conversion

For a distribution p on consecutive charges 0,...,W including positive endpoints write P(z)=Σ p_j z^j. A finite source with charge polynomial S after subtracting its minimum can yield a pure target of law p only if S=P R for another probability polynomial R. Indeed purify the source with a neutral spectator, include all discarded systems and dilate the preparation to a charge-conserving isometry. Purity of the target forces a product with the rest. The probability distribution of the conserved total is therefore the convolution of the target and residual laws, and subtracting minima removes all offsets. Invariant mixed ancillas can equally be purified with compensating charges at a fixed total. For pure sources the criterion is sufficient: the normalized input vector in each occupied sector maps isometrically to the corresponding normalized component of the desired product. Enlarge with sharp ancillary space if necessary. This is an existence argument without a locality bound.

For two target laws p,r of width W take the single nondegenerate source

    |s⟩=Σ_{t=0}^{2W} √((p*r)_t) |t⟩.

It has span 2W and permits both choices. If P and R are coprime over the complex numbers, any common source polynomial is divisible by their product and therefore has span at least 2W. At equality its normalized law is uniquely the convolution. The source variance is the sum of the two variances. This does not prove minimality for every original MS1277 pair without checking its roots.

## CF1279B · PROVED · Removing common roots without losing the comparison

Take A,B from MS1277 for each sufficiently large n. The ladder length W+1 is odd. Leave A unchanged. There are arbitrarily small symmetric changes in B's probabilities preserving positivity, normalization, variance and adjacent amplitude affinity exactly, such that the modified polynomial has no common root with A.

Work on the symmetric real vector space about index W/2. The three constraint gradients there are the constant vector, squared centered index, and

    g_j=(√B_{j−1}+√B_{j+1})/(2√B_j)

with zero exterior values. The mean is forced by symmetry. On a long run outside all non-background packets, g is constant by the sine recurrence of the background. It cannot be constant everywhere: the recurrence would then propagate the background amplitudes from two consecutive exterior sites throughout the ladder, contradicting the added packets. Thus the gradients are independent (a quadratic constant on the run is constant throughout). The implicit function theorem gives a local smooth level manifold with tangent the common kernel.

For a root z of A, z≠0,1 by positivity of endpoints and normalization. The evaluation functional restricted to symmetric changes has coefficients proportional to z^j+z^(W−j). These are not in the complex span of the three gradients. Otherwise on the long run the sequence would be quadratic. Its third forward differences for z≠−1 are a sum of two distinct exponentials with nonzero coefficients, which cannot vanish at two consecutive indices by a two-by-two Vandermonde determinant. At z=−1 the sequence is twice the alternating sign since W is even. The run contains at least five consecutive sites for large n. Thus the real tangent has a direction changing this complex evaluation. A finite union of proper real linear subspaces cannot cover the tangent (take the product of nonzero real linear forms vanishing on the respective subspaces). Choose one direction for all common roots and follow a smooth curve with that tangent. At sufficiently small nonzero parameter all common evaluations become nonzero and all previously nonzero ones stay nonzero. If no common root existed, no change is needed.

Choose the relative probability change uniformly below n^−2 at every site, possible separately for each finite positive vector. The central sine component dominance used in MS1277B is then at least (1−n^−2)(1−η)(1−t_n)>0.747 eventually. The comparison uses only this entrywise dominance in the nonnegative phase functional and the calibration cost. A is unaltered. Hence the modified pair still has the certified greater-than-elevenfold asymptotic mean squared error separation at α=1/2 and scaled excess 1/4, with identical finite baseline, support, mean and variance. This family proves sharpness of the common span 2W. It is existential and does not assert numerical root certification for the original profiles. Exact source cost need not be stable under approximation.

## CF1279C · PROVED · Matched invariant controls with explicit addressability

Write p for the chosen target, r for the other. Start the target ladder at zero and the source at |s⟩. In sector t the desired output amplitudes on |j,t−j⟩ are

    d_{tj}=√(p_j r_{t−j}/(p*r)_t),   0≤j≤min(t,W),

with invalid indices giving zero. The product output has the chosen target and the unused other profile on the residual ladder. Both are in product before disposal. No second target was available at input.

At step j=1,...,W activate for each t≥j through 2W the two-state transition |j−1,t−j+1⟩ to |j,t−j⟩ with its Hermitian conjugate. Distinct t blocks are orthogonal. Two pulses per step use the envelope g of LP1278A and independent transition phases for each t. For that sector put b_i²=Σ_{k≥i} d_{tk}² and choose sin δ_j=d_{t,j−1}/b_{j−1}. Residual norms before these steps are positive because the last allowed entry is positive. The two pulse phases are μ_j±δ_j in that order. On the entering component the lower and upper factors are −i exp(iδ_j) sin δ_j and −i exp(iμ_j) cos δ_j. Set the entering phase γ_{j−1}=π/2−δ_j and μ_j=γ_j−γ_{j−1}+π/2, with γ_min(t,W)=0. For t=0 take γ_0=0.

The initial γ_0 depends on t, so it cannot be dropped as a global phase. Prepend two equal-duration diagonal source pulses exp(iπ/2) and exp(−i(π/2−γ_0(t))) per sector, implemented simultaneously by diagonal Hamiltonians. To match *absolute* control envelopes exactly instead, use a neutral two-state flag initially zero and two successive full transfers of area π/2 on the flag conditional on t. For a flip axis of phase φ the first transfer gives −i exp(iφ), the return with phase ψ gives −i exp(−iψ). Set φ−ψ=γ_0(t)−π. Use this latter implementation for the matched schedule. The flag returns to zero. No gate couples distinct total charges. Relative coupling phases are invariant control parameters.

Induction now gives all specified positive amplitudes, including at t<W where no later step touches the finished sector. With the LP1278D envelope of area a and duration τ_a the common time is 2τ_{π/2}+2Wτ_{π/4} under parallel sector control. The active transition count including flag transfers is

    2(2W+1)+2 Σ_{j=1}^W (2W−j+1).

The absolute envelope, amplitude, slew and RMS frequency specifications are identical for corresponding transitions. Operator norm is the maximum block amplitude. Under a single-address serial schedule one may instead pulse each disjoint sector separately with the same areas, at quadratic total duration. This construction assumes independently addressable sector exchange and a neutral flag. The nearest-neighbor compilation of LP1278D alone does not establish these controls on the finite source. The coherent source is consumed, and keeping its residual would change the sensing comparison.

## OPEN

Determine the source cost under approximation and restrictions on addressing. The zero-polynomial argument does not apply directly after small infidelity. The [exact checks](checks/source.py) cover sector normalization, matching under exchange and the finite difference obstruction in selected examples. No laboratory or priority claim follows.
