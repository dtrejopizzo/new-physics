# CLOSED · Reuse of the signal copies for localization

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use the stationary unknown null family, fixed signal generators X,Y and local directions of [PO1373](../phase-1373-paid-orbit-learning/FINAL-MEMO.md). All copies now have the signal on. Allow retention of quantum groups during classical feedback within a batch, charging the entire batch against the coherent cap L. Across batches only classical information survives. The result is about local efficient Fisher information with finite-dimensional nuisance, not a global estimator.

## RC1374A · PROVED · Conditions and statement

Write ω for the null, varying in the uniformly dominated affine model of [BO1372](../phase-1372-bending-orbits/FINAL-MEMO.md). Assume the following on the admissible affine span, using identifiable coordinates only.

1. ω(X) and ω(Y) are constant. Subtract them once.
2. A fixed finite list of bounded self-adjoint probes P_j separates the null coordinates by expectations (full column rank). For each T=X,Y and every j, ω([P_j,T])=0.

Then for any N≥L the optimal larger fractional loss after nuisance projection is Θ(F(L,r,a)) with the same law as for known settings. Here r is the maximal unit-plane orbit derivative norm and a=|iω([X,Y])|. Equivalently with h=L^(−1/2), the order is (h+a)²/(h+a+r²). The constants depend on the fixed model and probes. In particular one batch with N=L suffices in order, replacing the sufficient N≥L² allocation of PO1373. This does not imply a quadratic lower bound on other pilot methods.

A known involutive parity fixing the null family and reversing both generators implies these conditions. Average separating probes with their parity conjugates to retain expectations and cancel commutator means. More generally any known symmetry fixing the states and sending T to −T by conjugation works by the same two-term average. The pilot-only drift obstruction of PO1373D violates the first condition.

## RC1374B · PROVED · Localization and back action on the same copies

Take p probes (at least one, allowing a dummy probe). Split a batch into two pools each of p groups of b=4n copies. In each pool read only one sum per group, the sum of P_j in group j, by a Gaussian instrument of variance b. Retain the readings and the copies. Estimate the null separately in each pool by inverting the b-normalized readings as in PO1373A. Clip to a bounded coordinate box containing the feasible set, round on a grid of mesh b^(−1/2), then project onto the convex feasible set. This provides finitely many settings. The pre-rounding records remain available. Every fixed moment of order k of the state error is O(b^(−k/2)) by the bounded independent spectral samples, Gaussian moments and finite-dimensional inversion. For a closed subfamily one may project to its nearest point after rounding, at most doubling the error bound.

Use the opposite pool's fitted PO1373 settings on each retained group. Keep the outputs in the original score coordinates by undoing any real rotation of the reports. To evaluate the squared residual against the total score, split it into the sum of group residual vectors in the full stacked measurement space. The squared norm is bounded by 2p times the sum of their squared norms. Each individual square uses only its own report, its group's input score and their cross term. Thus only the marginal effects for that report matter. There is no assertion of independent final reports.

For this marginal the opposite settings are independent of the target group at the product null, since the target score acts exclusively there. The target's own initial reading is unused for its setting. Forgetting it in the marginal applies a common rotation U=exp(−iψP_j) to the group with ψ normal of variance 1/(4b). This follows by integrating the Gaussian Kraus product on each pair of spectral values. In particular the second-stage input in this marginal is a mixture of product states ω_ψ(A)=ω(U*AU), with angle independent of the opposite fit. One must not condition the target on its own reading and then use a product model.

Transport the target score to the rotated input. For each T the cost of replacing the transported sum by the uncentered original sum in that input is the product second moment of the sum of Q=U*TU−T. Since ‖Q‖≤C|ψ| and |ω(Q)|≤Cψ² by condition 2 and Taylor's formula, the averaged cost is

E[b ω(Q²)+b(b−1)ω(Q)²]=O(1).

By the squared triangle inequality this bounded cost can be added with a factor two to the next-stage residual. The common kick would in general cost order b if the linear mean term survived.

## RC1374C · PROVED · Robust second stage

The rotated state need not belong to the calibration family. Its distance from the fitted null in functional norm is at most e+C|ψ| where e is the opposite pool's fit error. Thus in PO1373B replace Q there by the scalar W=1+C√n(e+|ψ|), with bounded moments of every fixed order. The receiver still uses only fitted settings. For clarity the relevant extension of that proof is as follows.

Put h=n^(−1/2), u=h+a, U₀=h+â and R=estimated r. The rotated state's two response sizes differ from the fitted ones by at most Wh after increasing C. For the uncorrected branch R²≤U₀ use the fitted pointer variance bU₀. As in PO1373B the fractional residual is O(W²U₀). For R²>U₀ the compact signed pointer and the two internal half meters have angle error moments O((Wh/R)^j) for j=2,4. The gradient and Hessian bounds are properties of the fitted chart. The change in meter commutator means is bounded by the functional distance times a uniform norm, with the gradient change at most C(e+|ψ|)/R. Consequently the grid commutator on the rotated product vector costs O(√n W/R) in norm. The pure angle, mixed and kick terms of PO1373B give O(W⁶ U₀²/R²) fractional residual. These estimates use product structure and bounded generators only. The rotated state need not admit a commutant density in the original finite-dimensional family.

In these bounds the report is the raw first pointer and the corrected second sum (or the uncorrected second sum in the weak branch). For each fixed ψ one can subtract the same scalar bω_ψ(T) from both input score and report in the residual identity. This leaves the difference unchanged and requires no access to ψ. Thus these are bounds on actual report residuals, not just on the Fisher information of a hypothetical angle-labelled experiment. Finally U₀²/(U₀+R²)≤3W⁴u²/(u+r²) by PO1373A. Averaging, combining all groups and absorbing O(1/b) proves the ordinary signal block bound.

For arbitrary N≥L use k=ceil(N/L) independent batches with b=4 floor(N/(8pk)). When L≥16p this gives b comparable to L up to fixed p and wastes fewer than 8p launches per batch. Charge discarded copies as full losses, O(1/L) fraction. For smaller L use a trivial upper bound with enlarged constants. A first arithmetic check starting at L=8p missed the rounding loss when N=L+1, hence the stated threshold.

## RC1374D · PROVED · Efficient information without an exact reversal

Keep all initial pointer labels. In any nuisance direction v their joint Fisher information is at least c b ‖v‖² per batch. Indeed each normalized label has variance at most C/b and mean derivative equal to the corresponding coordinate response. Cauchy–Schwarz between its centered value and the classical nuisance score gives the bound by full column rank and independence across groups. Discarding later labels can only decrease this information.

In the null representation with ξ=Bξ₀ as in BO1372, write K_v for the derivative of the commutant density I+K. A one-site nuisance derivative is represented on effects E by Re ⟨Eξ,D_v ξ⟩ with D_v=B^(−1)K_v B^(−1) in the commutant. It is centered with norm O(‖v‖). Its sum on m sites has vector norm O(√m ‖v‖). The real overlap with the signal sum vector is zero by condition 1, since it differentiates a constant expectation.

For a finite record stack the square roots of its effects into an isometry. The real orthogonal projection of either derivative vector onto the span of the stacked outcome components of the null gives its classical score vector, of squared norm equal to classical Fisher information. This is the residual identity of CD1368A applied also to the commutant derivative. Since the unprojected vectors have zero real overlap, the measured cross term is minus the overlap of the two residuals. Its magnitude is at most C m √F ‖v‖ by part C and the nuisance norm bound. Common finite score partitions give the same inequality for continuous records. Summing independent batches gives O(N√F ‖v‖) while nuisance information is Ω(N‖v‖²). Projection off the nuisance scores therefore removes only O(NF) information from each signal. This proves the efficient upper loss order. The known-point converse BO1372B gives the lower bound since projection cannot increase information.

## RC1374E · PROVED · A case outside reversal symmetry

Take three levels with unknown diagonal probabilities uniformly above zero. Use diagonal rank-one probes on the first two levels. Let X be the real symmetric triangle with all off-diagonal entries one and zero diagonal, and Y the real unit edge 01. The probes separate probabilities, both signals have zero mean and every probe commutator has zero diagonal. Yet tr X³=6, so no unitary conjugates X to −X. At a faithful null the symmetric logarithmic derivative is unique by the positive sum of every two eigenvalues, so a unitary fixing the null cannot reverse its X tangent either. The [check](checks/local.py) verifies these identities and [finite budget rounding](experiments/local.txt). This example is illustrative. The general theorem does not require a finite accessible algebra.

## OPEN

Characterize whether separating probes with zero mean commutators are necessary for efficient self-calibration, and what happens if their conditioning degenerates. Price storage, weak readout and routing. No finite device advantage, global risk or novelty claim follows.
