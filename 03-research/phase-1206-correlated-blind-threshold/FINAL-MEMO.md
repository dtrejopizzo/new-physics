# CLOSED · A sharp threshold for background-assisted blind tomography

## Record check

[Design](DESIGN.md), [screen](bibliography/), [previous obstruction and continuum lifting](../phase-1205-blind-triple-tomography/FINAL-MEMO.md). Priority unresolved. Here the extra resource is a stationary prepared background independent of the signal, potentially mixed across Slater determinants, with additional occupied positive band modes. Its cost is explicit below. No assertion of spontaneous production by a repulsive Hamiltonian.

## CB1206A · PROVED · Necessary counts

Inject exactly one particle in a d-dimensional signal subspace with arbitrary mixed input ρ, independently of a gauge-invariant state on the orthogonal modes, d≥2. Use a single fixed basis of k orthogonal occupation counters. Require every single mean to ignore all off-diagonals for every input. Minimize over engineered positive-band packets and independent backgrounds above the sea. Then the minimum k for full mixed-state identification is

    d+1 for 2≤d≤4, and d for d≥5.

Pairs alone still require 2d−1. For triples the same minima as full records apply.

Indeed decompose each counter annihilator into its signal and orthogonal terms. In a normally ordered product for an all-click moment only equal numbers of signal creators and annihilators survive and at most one of each survives. Thus input dependence is affine through entries of LρL* on the measured subset, L the overlap matrix. Singles force one nonzero entry at most per row, and every label must appear, exactly as in BT1205A. The pair lower bound there is unchanged. At k=d the off-diagonal real dimension d(d−1) must fit into 2^d−1−d nonsingle moments by inclusion-exclusion. For d=2,3,4 the available counts 1,4,11 fall short of 2,6,12. Small traceless kernel perturbations around I/d are physical. BT1205 supplies the upper bounds with the bare sea for these cases and for pairs. For d≥5 we construct a background attaining d.

## CB1206B · PROVED · Assigning spectator modes

Let m=d(d−1)/2. Match each edge e={i,j} to a distinct triple J_e containing it. Any collection of n edges has at least n(d−2)/3 neighboring triples by counting incidences. For d≥5 this suffices. Indeed in a maximal-cardinality partial matching start at an unmatched edge and follow arbitrary unmatched links to triples, then matched links back to edges. A free triple would allow path reversal increasing size. Otherwise all neighboring triples of reached edges are matched to reached edges excluding the root, violating the count. Write ℓ_e for the third vertex.

Use the k=d rotated sine counters from BT1205B with sea covariance A=I/2+iB and all off-diagonal B entries nonzero. Lift **2d** orthonormal packets in (0,W) with overlap matrix δ[I,I] by that proof, taking δ sufficiently small and positive. The first d are signal, the rest ancillary. This works for every T,W>0 and attains the minimum total squared derivative cost for d counters. No lower bound independent of T,W on δ is implied.

For each independent preparation draw an edge e uniformly. In ancillary coordinates occupy the orbital (e_i+σ e_j)/√2 with σ=±1. Also occupy e_ℓ with flag z=1, otherwise leave it empty. Use probabilities conditional on e

    Pr(σ,z | e) = [1+t σ(2z−1)]/4,     −1≤t≤1.

The flag and sign have fixed uniform marginals. This costs one or two extra particles per preparation, mean 3/2, plus classical randomization. The label is discarded. In each branch the compressed background covariance is

    K = A + δ²[(E_ii+E_jj+σ(E_ij+E_ji))/2 + z E_ℓℓ],

where E denotes matrix units. Thus the mean background is independent of t and differs from A only diagonally. In the ancillary basis the exchange observable a_i* a_j+a_j* a_i has zero mean, yet its product with n_ℓ has expectation t/(2m) for the matched edge (other edges have zero exchange there). The diagonal mean covariance would give zero by Wick factorization. Hence t≠0 produces a connected four-point function while remaining a convex mixture of Slater states.

## CB1206C · PROVED · Exact inversion and conditioning

Within each branch the all-click moment on J is

    det K_J + δ² Tr(adj(K_J) ρ_J)

by BT1205A, first conditioning on a pure signal and then mixing. Average the entire expression over branches. Singles determine the diagonal. Pair off-diagonal coefficients use only the mean K, hence determine all imaginary parts since B_ij≠0. Subtract known offsets, diagonals and imaginary terms from the m matched triples. Their remaining equations for real edges have matrix

    M(t) = M(0) − γ t I_m,       γ = δ⁶/(2m).

Indeed the ij cofactor entry is K_iℓ K_ℓj−K_ij K_ℓℓ. The only t-dependent quadratic term requires both σ and z. Their product has expectation t/2 in the chosen branch. Only the second product can contain both, only on the assigned triple, and only for its assigned edge. Its coefficient after the factor 2δ² for a real edge and the branch probability 1/m is −δ⁶ t/(2m). All other terms in these real coefficients are stationary. Constants including determinants must be calibrated or computed separately.

Thus all but at most m values of t work. More explicitly use t=j/(m+1), j=1,...,m+1. The m-th forward difference of det M has absolute value m! [γ/(m+1)]^m by iterated degree reduction. Since the absolute binomial weights sum to 2^m, some grid point has determinant magnitude at least m![γ/(2(m+1))]^m. Each entry has magnitude at most 4 by the cofactor formula and contraction of K. At that point the least singular value is at least this determinant bound divided by (4m)^(m−1), by the product formula and Frobenius bound. This prices only the real block after elimination. It can be extremely small. The full probe calibration argument of BT1205D applies with the selected moments since summing singles still identifies trace using the known positive baseline plus δ². Choosing t from noisy trials needs extra validation and shots.

## CB1206D · NO-GO · Attribution from injectivity alone

The unique gauge-invariant quasifree model at the same one-body background can be realized by independent ancillary occupations with probabilities given by their mean diagonal occupancies, leaving the sea unchanged. For that control, averaging each principal determinant and cofactor replaces those independent occupations by their means by separate affinity in diagonal increments. The diagonal-conjugation kernel of BT1205C returns. Thus a fixed quasifree covariance does not determine identifiability for general backgrounds. Conversely the explicit random Slater preparation above gives the advantage without any interacting dynamics. Injectivity alone cannot exclude classical randomization of free backgrounds or certify contextuality. At fixed settings even the output law itself admits a random string simulation.

## OPEN

Quantify stability against calibrated connected-moment drift at fixed T,W and total shots. Determine whether a specified coherent interaction can exceed the convex Slater control at matched one-body covariance and particle cost. No strict witness or device claim follows.
