# Equality with arbitrary vacuum extensions
## Record check
[Design](DESIGN.md), [screen](bibliography/), [BS1906A–E](../phase-1906-blind-spectrum/LAW.md). Use its disk, spin flip J, cross matrix X and sorted eigenvalues b of 2B. Assume b₁>0. The two objectives are center Fisher trace and worst angular entropy at any fixed positive disk radius.

## SS1907A · PROVED · Compact upper relaxation
A refined charge-two record defines a positive measure on unit decomposable wedges in complex dimension four, with weights the squared norms of refined vectors. Its projector integral is the six-dimensional identity. This holds also after integrating settings. The unit wedge set is compact by the closed determinant relation. For either angular-average objective, the integral has continuous integrand z f(μ/z), extended by zero at z=0 since f is bounded on [p,∞). Here μ is the center probability density for a unit vector, z the absolute logical product and f as in BS1906A. Total measure is six by trace. The attainable projector and objective moments of this relaxation form six times the convex hull of a compact set in finite real dimension. Indeed any convex combination longer than dimension plus one reduces by varying weights along an affine dependence until a weight vanishes. Thus the hull is compact by the finite simplex parametrization and contains integral limits of finite combinations by uniform approximation. Fixing the projector moment leaves a compact slice. Consequently a passive supremum equal to the spectral bound requires an exactly saturating finite weighted wedge frame in this relaxation, even for worst-phase entropy since its average is bounded by the same number.

## SS1907B · PROVED · Necessary and sufficient condition
The spectral bound is sharp for either objective exactly when there are orthonormal J-fixed eigenvectors for b₁ and b₂ respectively. The condition is simultaneous for all radii. Sufficiency uses only these two real lines in the rotation construction of BS1906B, regardless of the other eigenvectors.

For necessity use A. Equality forces Σz=1 since f(p+b₂)>0. On every informative atom put R equal to half the squared projection on a chosen lowest unit eigenvector, y=min(R,z), and D=‖X‖²_F/2. The center lower bound is

    μ ≥ pz+b₂D−(b₂−b₁)R ≥ (p+b₂)z−(b₂−b₁)y.

The second slack is at least b₁(D−z) since R≤D. Strict decrease forces D=z on each such atom and no component above b₂. Equal singular values then make X proportional to a unitary. Its line admits a J-fixed representative because J acts on X by conjugating the entries and exchanging diagonal entries and negating exchanged off-diagonals, giving the adjoint of the adjugate, equal to X times a phase for a scaled unitary.

If b₁<b₂ strict convexity forces y=0 or z and the total y is 1/2 by equality in the budget. Thus some cross lines lie entirely in the first eigenspace and others entirely in the second. If b₁=b₂ all informative lines are in the common eigenspace. They cannot span just one complex line since half its integrated squared projection is at most 1/2 whereas ΣD over informative atoms is one. Real Gram-Schmidt on two independent J-fixed representatives gives the required pair. This argument excludes equality of suprema without giving a numerical deficit.

## SS1907C · PROVED · Same marginals, spectrum and auxiliary states
Set p=7/10 and 0<c≤p. In the ordered orthonormal basis

    (24, 13, (14+23)/√2, (14−23)/√2)

give 2B the eigenvalues (3,4,1,2)/20 in experiment A and (1,2,3,4)/20 in experiment B. Both have blind trace 1/4. Both cross one-body matrices are diagonal with entries (11,9,11,9)/80 because the Bell coherences change both occupied rails. To both experiments add identical diagonal words 2, 4, 234 and 124 each of weight 1/80. Their occupation vector is (1,3,1,3)/80. Together with the logical contribution 28/80 per rail the total is I/2. No auxiliary distribution changes. The full families are unitarily equivalent by a fixed exchange of blind eigenvectors leaving the logical block intact.

In A the lowest two lines are J-real up to phases. In B they are product lines exchanged by J with distinct eigenvalues. Thus A reaches the bound and B lies strictly below it even with arbitrary passive vacuum ports. This disproves determination by spectra and sectorwise one-body data. It does not separate unrestricted measurements. The example is an abstract preparation, without a device realization.

## SS1907D · NUMERICAL · Arithmetic check
[Script](checks/control.py) and [output](experiments/control.txt) check exact normalization, marginals and the spectral Fisher upper value for c=1/2. No numerical gap estimate.
