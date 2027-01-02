# A one-copy decision boundary for quadratic and interacting readout
## Record check
[Source](bibliography/), [density synthesis](../phase-2692-complement-rotations/LAW.md), [complement disk](../phase-2678-complement-disk/LAW.md), [qubit blocks](../phase-2683-disk-holevo/LAW.md). Reopen CR2692G with anomalous quadratic mixing. The decision is different from its squared-risk comparison.

## QB2693A · CONDITIONAL · One continuous prior
Use the lossless transmitted complement disk, known phase origin, uniform area prior |v|≤b=0.1, and an independent fixed gauge-invariant spectator. Choose one of three unit vectors n_j at angles 2πj/3. Score n_j·v, averaged over all trials including any failure. Read two occupation bits after a fixed circuit or a labeled random setting, followed by arbitrary classical processing. One fresh copy per decision, no intermediate measurements or postselection. Grant the quadratic arm arbitrary independent ancillary modes and full-line access. The number-preserving arm below uses the CR2692 aperture at WT=4000 and one clean empty orbital. The prior is continuous, not a promise of three input states.

For affine outcome probabilities p_j=c_j+s_j·v define score normalized by b²/4. Isotropy makes it Σ n_j·s_j. Positivity on the entire physical unit disk gives |s_j|≤c_j, hence the maximum possible normalized score is one.

## QB2693B · PROVED · All quadratic two-counter settings
The one-body and anomalous two-point data are constant on the disk, also on adding independent ancillary states. Each quadratic output counter has constant marginal. Its four word probabilities therefore have collinear slopes. In any one setting write them as c_i+t_i n·v for a unit vector n. Since c_i≥|t_i| and Σt_i=0, they are exactly simulated by the binary probabilities (1±n·v)/2 followed by the two stochastic columns c_i±t_i. Conversely CD2678B realizes every such binary law by two Majorana occupations and parity on the full line. This proves equality of the labeled quadratic class with classical processing of randomized equatorial binary projections, for this disk and known response.

A binary projection earns at most half the width of the triangle along n, hence √3/2 after optimizing. Choosing n parallel to a side attains it. Random labels cannot increase the bound. In particular the ideal full-line law of CR2692B is simulated by X with probability 1/3 or Y with probability 2/3 and keeping the setting. This last equality need not hold for a perturbed capture.

## QB2693C · PROVED · No spare dimension in four orbitals
Even arbitrary number-preserving unitaries confined to the four ideal signal modes followed by a projective readout cannot beat √3/2. On the two-particle sector they give a projection-valued measure. It suffices to treat deterministic assignments to the three decisions by linearity. Rotate axes to write their observables as Z, −Z/2±√3 X/2 with traceless anticommuting involutions Z,X, in dimension d=6. Let P be the first decision projection, rank r, and Q=I−P. The score times d is at most

    (3/2) Tr PZ + (√3/2) ||QXQ||₁.

Indeed the signed difference of the other two projections is a contraction on Q. Now ||QXQ||₁=d−2r+||PXP||₁: the squares on the two subspaces are their identities minus the two products of the off-diagonal block and its adjoint, with matching nonzero singular squares. For each unit PXP eigenvector of eigenvalue x, the expectation of Z is at most √(1−x²) by squaring real linear combinations of the involutions. Since (3/2)√(1−x²)+(√3/2)|x|≤√3, substitution proves the claim. The same argument works with an independent maximally mixed finite ancilla by tensoring the involutions. Extra vacuum modes or a measurement with nonprojective effects are outside this obstruction.

## QB2693D · PROVED · One empty orbital suffices
Add vacuum orbital 5 and read occupations 1,2. The two-particle sector has ten basis states. The three disjoint triples

    (13,34,24), (14,45,25), (15,35,23)

each report words 10,00,01 in order. The remaining state 12 reports 11. Route the three input complementary pairs (12,34), (13,24), (14,23) to two slots each in the respective triples (14,45,25), (13,34,24), (15,35,23). For instance swap basis labels 12↔45, then 14↔35, then 34↔14. Choose phases and order on each input pair as in DH2683B so X,Y are standard Pauli matrices.

On each triple use an isometry from those two ordered columns with row j equal to (1,exp(−2πij/3))/√3. The columns are orthonormal by the root sum. Complete by the remaining Fourier column. Each conditional qubit then reports probabilities (1+n_j·v)/3. The block weights sum to one. Thus the normalized score is one with no discarded record. Assign 11 to any decision on a leaked input.

Any two-level rotation on basis pairs with a shared orbital costs at most two density phases by conditioning on that orbital and absorbing fermionic signs in the orbital matrix as in CR2692C. For disjoint pairs use a controlled swap and its inverse around such a rotation, at most four phases. The three routing transpositions therefore cost ≤12. On each triple adjacent slots share an orbital. Three adjacent two-level rotations suffice to triangularize a three-dimensional unitary (eliminate entries 31,21,32 in that order). The triangular unitary is diagonal and each basis phase uses one density phase on its occupied pair. This absorbs ordering and phase choices. Hence ≤39 density phases of magnitude ≤π, interleaved with passive mixing, suffice. The argument specifies action only on the two-particle sector. Hardware timing remains unpriced.

## QB2693E · PROVED · Same bounded window
Use CR2692D's tapered isometry. Its four captured rows have RMS frequency below 10W for normalized superpositions. Supply the fifth orbital as an independent empty register, not a guaranteed empty sea mode. The trace-norm discrepancy on the four input modes is below 0.000121. With total circuit operator error ≤0.0002 it is below ε=0.000521 at readout by telescoping. A direct bound on normalized score loss is 4ε/b using |n_j·v|≤b. More sharply the same trace error holds for all |v|≤1, since the one-body density is unchanged throughout. For each decision the probability error is ≤ε/2 by zero trace. Testing antipodes bounds the norm of the affine slope error by ε/2, and the normalized score is at least 1−3ε/2>0.9992. This uses a fixed implemented channel independent of v. It exceeds the full-line quadratic ceiling. The same perturbation argument upper-bounds the four-captured-mode projective class of C by √3/2+3·0.000121/2 when confined to this tapered capture.

## QB2693F · PROVED · Reconstruction meaning
At the ideal center the trine Fisher matrix is I/2 since Σ n_j n_jᵀ=3I/2. The estimator 2n_j has mean v and mean squared error 4−|v|², divided by N for independent averaging. This attains the DH2683 separate-copy local cost at center. Randomized X,Y can attain that same local cost. The strict separation is for the three-action decision, not universal Fisher superiority. With known perturbed response the map remains injective: the ideal slope matrix has smallest singular value 1/√6 and its perturbation norm is at most √3 ε/2 by E. This does not supply calibration for unknown controls.

## QB2693G · NUMERICAL · Controls
[Code](checks/control.py), [output](experiments/control.txt). Exact slot routing, Fourier and risk-scale checks. No simulation of switching transients or claim of priority.
