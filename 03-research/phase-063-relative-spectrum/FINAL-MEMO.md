# CLOSED · Information invisible to a scalar relative spectrum

## Record check

[Design](DESIGN.md), [sources](bibliography/), [PAC4](../phase-062-parity-access/FINAL-MEMO.md). Reopen 062-2 with noncommuting pairs. The counter budget and reconstruction from changing priors are post-design results. All domains are finite-dimensional. The spectral measure below is scalar, not the full relative operator with its left algebra.

## RSP1 — PROVED · The scalar datum

Work on the single-electron sector of 2r orthogonal modes. Let P,Q have rank r and set
$$
 \rho=bI+(a-b)P,\qquad \sigma=bI+(a-b)Q,
 \quad a>b>0,\quad r(a+b)=1.
$$
Take x_i in [0,1] to be the eigenvalues of P(I−Q)P on ran P. There is a basis of two-dimensional blocks with P selecting the first axis and Q selecting the unit vector with coordinates (√(1−x_i),√x_i). Indeed diagonalize the overlap of orthonormal frames by singular value decomposition. Subtract the projection of each Q vector onto P and normalize the nonzero residuals, which are orthogonal by the diagonal overlap. Complete the complementary basis arbitrarily for zero residuals.

On Hilbert–Schmidt matrices the positive relative operator acts by left multiplication by ρ and right multiplication by σ inverse. Its eigenvectors are outer products of the respective eigenbases with eigenvalues the ratios. The squared overlaps with the reference vector √σ are the denominator eigenvalues times squared frame overlaps. Writing S=Σ x_i, the scalar masses at a/b, b/a and 1 are therefore bS, aS and (a+b)(r−S). Multiplicities are r², r² and 2r². Thus for fixed levels only S is retained. In particular every scalar expectation of a function of this operator in that vector agrees at fixed S, including the divergences discussed in the [source comparison](bibliography/). No conclusion about the operator together with its physical representation follows.

## RSP2 — PROVED · Sharp envelope and counter budget

The difference has eigenvalues ±(a−b)√x_i by the block determinants and zero block traces. For equal priors and k compatible orthogonal mode counters with identical transmission η in (0,1], the optimal TV is
$$
 V_k=\eta(a-b)\sum_{i=1}^{\min(k,r)}\sqrt{x_i^{\downarrow}}.
$$
Each click contrast is η times its diagonal entry and the no-click contrast is minus their sum. TV is therefore the larger of the summed positive and absolute negative click contrasts. Each sum is bounded by the corresponding leading eigenvalue sum, since a projection of rank at most k has diagonal weights in [0,1] summing to at most k in the eigenbasis. Equality is achieved by the leading positive directions, adding unused directions when necessary. More generally equality requires that one sign group attain that spectral sum, allowing degeneracies and zero entries. With r counters the full uniformly attenuated score is attained since erasure into the vacuum is common. Success is (1+V_k)/2. These are mutually exclusive single-particle clicks. No Fermi reservoir or infinite bandwidth is required by this abstract mode model.

Put m=floor(S). At fixed scalar spectrum the sharp full-score bounds are
$$
 m+\sqrt{S-m}\le V_r/[\eta(a-b)]\le\sqrt{rS}.
$$
The upper bound is Cauchy–Schwarz with equality exactly for equal x_i. The lower bound follows by shifting mass between two interior entries to a boundary, strictly decreasing their square-root sum by strict concavity in the improving direction. Equality requires at most one interior entry. The block construction realizes both endpoints.

Take r=2, a=2/5, b=1/10, η=4/5. Compare X=(1/4,3/4) and Y=(1/2,1/2). Both are noncommuting and S=1. X wins with one counter since √3/2 exceeds 1/√2. Y wins with two since √2 exceeds (1+√3)/2. The exact success predictions follow by multiplying these factors by 3/25 and adding 1/2. This ranking reversal at a common scalar spectrum is falsifiable under independently verified preparations, optimal mode rotations and equal transmission. It provides no performance claim for a specific capture device.

## RSP3 — PROVED · Recovering the missing angles

The ordered eigenvalue list of the compressed operator in RSP1 determines the pair up to common unitary transport, hence every optimized score above. Conversely the full ideal testing curve determines that list when a,b,r are known. Use all modes, no loss, and vary prior λ from 1/2 to 1. Put t=2λ−1. Optimal success is half of one plus the trace norm of λρ−(1−λ)σ by the positive-part decision. Each block has trace t(a+b) and eigenvalue separation (a−b)√(t²+(1−t²)x_i) by direct diagonalization. Its trace norm is the larger of these two quantities. Each positive x_i produces a unique derivative jump at
$$
 t_i=\sqrt{\frac{(a-b)^2x_i}{4ab+(a-b)^2x_i}} .
$$
Indeed the square of the trace minus the squared separation crosses zero with strictly positive derivative there. Thus the jump in the norm is positive and computable from the known levels and t_i. Coincident jumps add with no cancellation. Inverting the displayed function and dividing the jump size by the single-block jump recovers each positive value and multiplicity. Remaining entries are zero, contributing only the linear trace. This is an exact identifiability statement, without a finite-noise resolution guarantee or a common optimal measurement for all priors.

## Decision

063-1 and 063-2 exclude scalar spectral sufficiency and recover the missing geometry in a controlled noncommuting family. The abstract one-electron algebra here is a full matrix algebra. Next distinguish spectral data with accessible effects marked from scalar modular data on general local algebras.
