# CLOSED · Local orbit coordinates complete the bounded two-score depth classification

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use [CD1368A](../phase-1368-centralizer-depth/FINAL-MEMO.md) with known faithful normal null ω on an arbitrary accessible von Neumann algebra, bounded centered self-adjoint symmetric logarithmic derivatives X,Y normalized to unit second moments, independent copies and ideal adaptive classical links between coherent batches. Allow all POVMs inside the batch. Depth counts copies, not gate cost. The loss is the larger of the two fractional deficits against the individual local Fisher optima. All constants may depend on the fixed experiment.

## OM1369A · PROVED · Two projections suffice for a local coordinate

Suppose [X,Y]≠0, ω([X,Y])=0 and no nonzero real linear combination belongs to the state centralizer. Put U_φ=exp(−iφX). For projections P₁,P₂ consider the two means

r_j(φ,t)=ω(exp(itY) U_φ* P_j U_φ exp(−itY)).

Their derivative rows at zero are (iω([X,P_j]),iω([Y,P_j])). Some pair has invertible Jacobian. Otherwise a fixed nonzero real combination annihilates every projection and hence every element by norm approximation of self-adjoints by spectral step functions. This contradicts the centralizer assumption.

Bounded generators give smooth means. By local inversion choose a smooth real function f of two variables with f(r(φ,t))=φ on a neighborhood of zero. Multiply the first inverse coordinate by a smooth cutoff equal to one on a smaller compact image and supported inside the chart, extending by zero. Fix d>0 so the identity holds for |φ|≤d and all sufficiently small t. Write μ=r(φ,0), Q_j=U_φ*P_j U_φ. In particular

Σ_j f_j(μ) ω([Q_j,Y])=0,

where f_j is the partial derivative. This cancellation persists over the full pointer support.

## OM1369B · PROVED · The nonlinear meter has controlled disturbance

On a half of 2n copies place P₁ on the first n sites and P₂ on the next n. Use the sum-scale meter n f of the two empirical projection averages. In the input frame rotated back by U_φ this is F=n f(A₁,A₂) where A_j averages Q_j on its subgroup. These averages commute by construction. The physical apparatus uses P_j and f, independent of φ. Use one Gaussian pointer of variance n on this function. Measuring both averages sharply and then computing f would not give the channel used below.

Let Ω be the product null vector, H the sum of Y over the half. Uniformly in φ,

‖[F,H]Ω‖=O(√n),    ‖[F,[F,H]]‖=O(n).

To prove the first bound insert the joint binary projection decomposition of all sites on both sides of a one-site Y_i. Only the bit at i can change. Its two off-diagonal pieces multiply by n times the difference of f on adjacent grid points. Taylor expansion from the input grid point gives

[F,Y_i]=[Q_{j,i},Y_i] f_j(A₁,A₂)+E_i,    ‖E_i‖≤‖Y‖ sup|f_{jj}|/n.

Indeed for each fixed configuration of the other bits each off-diagonal error is bounded by half the displayed value and the configuration blocks are orthogonal. A second commutator multiplies the same pieces by the squared grid difference including the n² factor, hence is bounded by 2‖Y‖ sup|f_j|² per site. Summation proves the second bound.

For the first, replace the rightmost f_j(A) on Ω by f_j(μ) at vector cost O(n^(−1/2)) per site by Lipschitz continuity and binomial variances. The remaining sum has zero mean by OM1369A. Subtract each term's own mean, whose sum is zero. Centered terms on distinct sites are orthogonal on Ω. This proves the vector estimate without assuming a trace. The same grid argument gives ‖[F,Σ_i B_i]‖=O(n‖B‖) for any common bounded local B.

The noisy meter reading divided by n estimates φ. Its error δ has second and fourth moments O(1/n) and O(1/n²). Indeed f(μ)=φ and the joint law before adding Gaussian noise is a function of independent binomial frequencies. Each frequency's fourth centered moment is ≤4/n² by the single-index and paired-index expansion. Apply the bounded gradient and add the independent Gaussian of variance 1/n.

## OM1369C · PROVED · Bounded absolute loss for both directions

Use the [compact pointer](../phase-1365-pointer-feedback/FINAL-MEMO.md) with support radius d on the sum of X over 4n copies. The X report costs at most π²/(4d²) in absolute information. For the Y marginal, forgetting that label gives a common hidden rotation U_φ. On each half read the OM1369B meter and correct the other half by the inverse rotation at the estimated angle. Measure the Y sum on each corrected half and add.

As in [RP1366B](../phase-1366-reversed-pointer/FINAL-MEMO.md), bound the full squared residual by twice the sum of the two marginal squared residuals. Each half residual expands into the second report moment, the input score second moment and their real cross term, all determined by the half report effects. Conditional on φ the opposite meter supplies an independent error δ for this calculation because the input is a product and the target score acts only on this half. The local meter report can be forgotten in this marginal. Gaussian dephasing then supplies an independent kick ψ of variance 1/(4n). Only this marginal representation is used.

Writing G for the half sum of X, the effective unitary is W=exp(iδG) exp(−iψF). The residual is the angle average of ‖(W*HW−H)Ω‖². Expand the G conjugation first and then the F conjugation. The result is

W*HW−H = −iδ[G,H] + iψ[F,H] + E,

‖E‖ ≤ C n (δ²+ψ²+|δψ|).

Indeed [G,[G,H]] is an additive bounded-site sum, OM1369B controls the second F commutator, and the mixed term uses its last grid bound with B=[X,Y]. The integral Taylor bounds use unitary conjugations and hold for all real angles. Because ω([X,Y])=0, ‖[G,H]Ω‖=O(√n) by product centering. OM1369B gives the same order for the other linear term. The second and fourth angle moments now bound the expected squared residual by O(1). Thus both fractional losses are O(1/n), without needing the hidden angle as an observed variable.

## OM1369D · PROVED · Classification and failure of a universal exponent

For the stated experiment the optimal maximum relative loss at depth cap L satisfies the following alternatives as L increases.

| Score conditions | Loss order |
|---|---|
| [X,Y]=0 | zero already at one copy |
| ω([X,Y])≠0 | Θ(1) |
| Noncommuting, both in the centralizer | Θ(L^(−1/2)) |
| Noncommuting, zero mean commutator, at least one outside the centralizer | Θ(L^(−1)) |

The first row follows from the joint spectral measure. For the second, the stacked-vector proof in CD1368A with commutant witness identity gives b|ω([X,Y])|≤2√b(√l_X+√l_Y) in a batch of b copies. The maximum overall fractional loss is at least |ω([X,Y])|²/16 by conditional additivity and at most one. CD1368B proves the third row. For the last row, the CD1368A centered commutant witness requires only zero mean and a nonzero commutator. It gives the matching lower order. CD1368C handles a one-dimensional centralizer intersection, and OM1369A–C cover the remaining case using the largest multiple of four within the cap. These arguments apply to the accessible restricted state even for type III. No density matrix for that state is required.

For a concrete test take diagonal weights (3,2,1)/6 and raw scores i(E₀₁−E₁₀), i(E₁₂−E₂₁), dividing each by its positive root second moment for the theorem. Their commutator is nonzero and off diagonal. Projection onto each corresponding equal positive superposition gives the raw orbit Jacobian −I/6. The [exact check](checks/local.py) verifies this and a finite set of binomial identities [here](experiments/local.txt). The general result follows from the proof, not the finite test.

## OPEN

This is a pointwise classification for two bounded local scores. Constants can diverge when orbit rank changes. It does not establish the rate for unbounded scores, unknown state families with paid localization, more directions, hybrid retained memory, physical control costs or global estimation. Test the transition as the state approaches a tracial one and identify which rates survive under a fixed resource budget.
