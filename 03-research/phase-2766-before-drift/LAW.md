# Four ports before the phase channel
## Record check
[Search](bibliography/), [2734 B–D](../phase-2734-shared-sea/LAW.md), [2765 A–E](../phase-2765-interacting-drift/LAW.md). Change the placement of one passive unitary. Do not change the source or introduce empty ancillary inputs.

## BD2766A · CONDITIONAL · Access
Keep the SS2734 square, arbitrary fresh common backgrounds with v≥1/64 chosen before each private label, and four captured columns within e≤10⁻⁹ of the injected U. One accepted signal or standard plus the fixed reference per trial. Allow one trusted fixed four-mode unitary before arbitrary output number-diagonal phase noise including label-dependent rotations. Count occupations in those outputs with independent thinning at static efficiencies η_i≥a>0 and no false positives. Start with known efficiencies. Unknown efficiencies require additional trusted calibration access in E. Pre-mixer drift is tested separately. No statement about unpriced synthesizability of this mixing or unknown pre-mixer loss.

## BD2766B · PROVED · Exact response
In the input order signal basis, orthogonal reference partner, injected reference, apply a normalized three-point Fourier matrix to the first three slots leaving the fourth alone. Choose the row phases on signal columns (1,exp(−2πij/3))/√3 for j=0,1,2. At ideal matching return the planar mark 2u_j for precisely the occupied pair j and fourth, zero for all other strings, with u_j=(cos(2πj/3),sin(2πj/3)). Total two after injection requires initial four-slot vacuum, on both sides of the effect. This sector therefore has accepted weight v/d(x) even with background correlations. The fourth mode is occupied and the single remaining particle has probabilities (1+u_j·x)/3 by the Pauli convention. Summing gives mean vx/d(x) since the three vectors sum to zero and their outer products sum to 3I/2. All strings are invariant in probability under subsequent diagonal phases. The third input need not be vacuum outside this sector.

## BD2766C · PROVED · Aperture
For each output number projector the change is at most 2e by CAR contraction and unitary column mixing. Each exact string uses four number or complement factors so changes by ≤8e by telescoping. Identifying the mark with a complex number gives operator difference ≤48e. As in SS2734C the same bound holds for unnormalized mean and its unit directional derivative by trace norm contraction of signed incident coefficients. Normalization contributes at most 48e(64+4096)<0.0002 to the Jacobian norm since d≥1/64 and |d'|≤1. The ideal symmetric slope is at least (1−0.213/0.787)/64. Thus actual strong monotonicity on the square holds with κ=0.01. No prior on the moving bath is needed.

## BD2766D · PROVED · Full record and price
For recorded bits b replace each occupied factor by b_i/η_i and each empty factor by 1−b_i/η_i. Conditional independence restores every string in expectation including contamination by higher sectors. The corrected mark is bounded by 6/a⁴. Flip a private fair coin between target and current estimate, multiply the mark by signed two (positive for target), and project the estimate plus 2/[κ(k+2)] times this vector onto the square, starting at zero at k=0. Given history the mean vector points toward the target with inner product at least κ times squared distance by C. Write L=12/a⁴. With conditional mean vector error bounded by b, projection and 2br≤κr²+b²/κ give

    R_{k+1} ≤ (1−2/(k+2)) R_k + 2b²/[κ²(k+2)] + 4L²/[κ²(k+2)²].

Induction gives R_n≤b²/κ²+4L²/[κ²(n+1)] (use the initial square bound). Known efficiencies give b=0. Every standard and zero mark counts.

## BD2766E · PROVED · Static unknown efficiencies
If available use m independent single-electron detector-input pilots per output, routed directly to that output with known unit occupancy. Clip each observed mean to [a,1]. Conditional on these estimates D still holds with b≤48 max_i|η̂_i−η_i|/a⁵ by telescoping four factors (each changes by at most the maximum error divided by a²). The expected squared maximum error is at most the sum of four variances ≤1/m. Thus the additional risk is at most 48²/(m a¹⁰ κ²). Taking m=n costs 4n pilot electrons plus 2n accepted additions. This is a distinct access model. Without such access the known-efficiency correction cannot be presumed unbiased: a true pair j and fourth contributes with relative factor η_jη_4/(η̂_jη̂_4).

## BD2766F · PROVED · Matching order and order of operations
For the interacting background of ID2765B the accepted state before capture is affine by constant success. Even before the mixer one can simulate targets (±t,0) with independent signs of mean ±t and common eigenstate preparations, with standards and pilots generated independently. ID2765C with γ=1 gives a lower risk min(1/10,1/(2√n))²/4 for any downstream processing. Hence the minimax order is 1/n for fixed a in both declared interfaces, independent of output phase coherence. This counterexample to geometry-independent drift scaling already holds without loss at identical shot and port counts.

If instead the ID2765D rotations act on the equalized captured signal before the unitary, its two averaged target states coincide with all standards unchanged. Every subsequent unitary preserves that equality. The earlier floor survives for that ordering. The gain requires a trusted phase relation at the mixing stage. It does not remove uncertainty in the preparation.

## BD2766G · NUMERICAL · Control
[Exact checks](checks/control.py) enumerate every latent string and thinning mask at unequal efficiencies, with the second coordinate divided by √3. The rational slope check uses the worst stated aperture. No finite-device gain follows from these loose constants.
