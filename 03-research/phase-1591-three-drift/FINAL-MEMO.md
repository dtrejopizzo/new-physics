# CLOSED · The price of restricting the source alphabet
## Record check
[Coverage](bibliography/). Reopen [1590 D](../phase-1590-drift-character/FINAL-MEMO.md) with a deterministic known list of source rotations, fixed across every pair and budget. Indices may be randomized privately or chosen by classical feedback. Keep its independent disk copies, exogenous mixer pairs, gain range and selectable detector, no external reference. All angles are in radians. The convex criterion and quantitative dilation are post-design. Priority OPEN.

## TD1591A · PROVED · Exact finite-alphabet criterion
Write V for real traceless symmetric six-by-six matrices. Let X(z) have columns the prepared input densities minus I/6 in V, one column per labelled control. Write R(D)T=DTDᵀ. For constant unit gain define the compact convex set

    C(z) = conv { X(z)ᵀ R(D) X(z) : D allowed by the relative angle cap }.

With common known unit gain, uniform consistency under arbitrary exogenous resets is equivalent to pairwise disjointness of these sets over distinct disk points. For necessity draw the first mixer independently Haar each pair and the relative rotation D from a mixture realizing a common matrix, possibly different under the two hypotheses. For each input choice i,j the averaged output density is I₃₆/36 plus entry ij of that matrix times K/20 by 1590 D (average the first mixer without conjugating D). Thus all labelled branch laws agree even for classical feedback and joint output measurements within a pair. Worst risk is at least one quarter the squared distance by averaging the two losses. The random paths give a lower bound for deterministic worst paths.

Conversely estimate every ordered entry by private uniform pair choices and the signed detector statistic of [1589 B](../phase-1589-drift-trine/FINAL-MEMO.md) times the inverse assignment probability. The expected matrix over a deterministic path belongs to C(z); entry variances are uniformly O(1/B) for B pairs at fixed alphabet size. Minimize distance to the sets over the disk. The graph is compact by continuity and finite convex combinations of at most one plus the matrix-space dimension (remove affine dependencies). Thus disjointness implies a positive minimum separation for each positive disk-distance tolerance, proving uniform consistency by Markov and bounded loss. For varying gains the same sufficiency proof works after including all permitted gain products inside the hull. No necessity is claimed for that enlarged hull.

## TD1591B · NO-GO · Any fixed three fail for every positive cap
On ||z||=1/2 the prepared states are I/8 plus one quarter of the projector on the real line F_i u where u=(cos(φ/2),sin(φ/2)) and z=(cos φ,sin φ)/2. If two line maps coincide identically as projectors, only two distinct preparations remain on this circle. Apply [1588 B](../phase-1588-preset-reciprocity/FINAL-MEMO.md). Otherwise there is an open arc with all three lines distinct, since coincidences are zeros of nonidentical trigonometric polynomials. Their traceless projectors are linearly independent. A relation must first have zero scalar part by testing outside the span of the three vectors. For independent lines in dimension three use dual vectors. For three distinct lines in a plane, the projectors have trace one and are three distinct points on the real rank-one projector circle, hence affinely independent. Thus X has full column rank at a point z₀ on this arc.

For any positive cap the convex hull of the allowed R(D) has interior in End(V). Otherwise an affine functional constant on a neighborhood of the identity is constant on SO(6): along every one-parameter exponential the entries are analytic and every special orthogonal six-matrix is an exponential by its rotation blocks. Haar averaging gives constant zero, and the second-moment identity of [1581 A](../phase-1581-orbital-visibility/FINAL-MEMO.md) gives mean square ||L||²/20 for the functional with coefficient matrix L, forcing L=0. Pick an interior point H. For X=X(z) near X₀=X(z₀), put J=X(XᵀX)⁻¹. Then

    H_z=H + J (X₀ᵀ H X₀−Xᵀ H X) Jᵀ

remains in the hull by continuity and XᵀH_z X=X₀ᵀ H X₀. Hence distinct nearby points collide by A. The same argument rules out any alphabet with full column rank somewhere in the disk. It is a fixed-list statement, not a uniform bound over lists redesigned as B grows.

## TD1591C · PROVED · Quantitative collision for the 1589 trine
For the prescribed trine let U_φ have the three unit line columns. Its Gram G_φ has unit diagonal and off-diagonals 1/2+n_e·(cos φ,sin φ)/4. At zero the off-diagonals are 3/4,3/8,3/8. G₀≥I/4: the difference annihilates the antisymmetric vector for the first edge and the remaining two-by-two block has positive diagonal and positive determinant.

Set β=min(α,π/2), c=cos β, δ=(1−c)/8. Compare φ=0 and δ. The maximum absolute row sum bounds ||G_δ−G₀||≤δ/2=(1−c)/16. Thus both matrices are positive definite and the same target L=(1+c)G₀/2 satisfies cG_φ≤L≤G_φ for both choices, since the slack at zero is at least (1−c)/8 on either side. On the column span with orthonormal basis U_φ G_φ^(−1/2) take the compression G_φ^(−1/2)L G_φ^(−1/2). Its eigenvalues lie in [c,1]. Rotate each eigenaxis toward its own orthogonal complement axis by the arccosine of that eigenvalue. The resulting allowed D satisfies U_φᵀ D U_φ=L. Hence each traceless pair entry is (L_ij²−1/6)/16 for both alternatives. By A the risk is at least sin²(δ/2)/4. This holds at any one common gain by applying identical loss channels to the equal averaged states.

## TD1591D · PROVED · Matching joint order
Use the self and edge probabilities of 1590 C without G, independently randomizing the order of every distinct pair. This replaces R(D) in expected entries by its symmetric part. Its distance from identity is ≤2α² since ||R(D)−I||≤2||D−I||≤2α and I−sym R=(R−I)ᵀ(R−I)/2. Each expected Gram entry therefore differs from its common-mixer counterpart by at most e=7α²/24 using ||X_i||²≤7/48. This holds conditional on each exogenous path because the order is private. The W and Q expectation errors are at most 2e and (640/3)e from 1589 A, using the mean self entry. The intended divisor is now average q₁q₂, at least .81².

Keep 1590 C's estimators and clip Q to [.81²,1]. Adding the preceding biases to the root mean square bound gives

    risk ≤ min(1, {4[2600/√B + (64+800/3)e]/.81²}²).

The zero estimator supplies the cap. Conversely the zero-drift paths of 1590 D give risk at least 1/(16B), and C gives the second lower bound. Since 1−cos β is of order β² and sin(δ/2) of order δ on the stated compact intervals (use the sine chord on [0,π/2]), trine minimax risk is Θ(min(1,B⁻¹+α⁴)). In particular consistency requires α tending to zero and the inverse-pair-count order requires α=O(B^(−1/4)). The constants do not certify a competitive 100000-shot risk.

## TD1591E · NUMERICAL · Controls
[Checks](checks/local.py) verify Gram slack constants and error coefficients, with [output](experiments/local.txt). Next determine the smallest alphabet whose relations prevent full-rank collisions under positive drift. All gates OPEN.
