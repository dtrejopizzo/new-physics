# Escaping frames in bounded-aperture paired optimization
## Record check
[Screen](bibliography/), [PO2631](../phase-2631-paired-optimum/LAW.md). Reopen 2631-3 for noncompact contrast and possibly noncommuting symbols. PO2631E already handles opposite symbols. The example below has a common term on the same fibres.

## EF2652A · CONDITIONAL · Experiment
Take the infinite separable real aperture space H, charge structure J, two bounded real skew contractions G₊,G₋ and fixed d=2k. Use PO2631's even quasifree states, word variations and ideal control classes. A frame U is a real isometry from R^d. Write

    M(X) = (X*X, X*JX, X*G₊X, X*G₋X)

for any d columns. Keep J even in the paired optimization. The passive restriction is second component J₀ with J₀ mapping each odd coordinate to its even partner and each even to minus its odd. Relabel outputs to fix orientations. For a frame this compression forces JU=UJ₀ by equality of norms.

## EF2652B · PROVED · Escaping cone
Let C contain all limits M(Z_n) of bounded weakly null column sequences. It is a closed convex cone in a finite-dimensional real space. Scaling columns gives positive homogeneity. To add two limits take the nth term of the first sequence and a sufficiently late term of the second so every cross entry with I,J,G₊,G₋ in both orders is below 1/n in absolute value. Their sum remains weakly null. For closedness, from the nth approximating limit choose one realizing term within 1/n with projections onto the first n basis vectors smaller than 1/n. Its Gram bounds all norms uniformly.

A spectral specification independent of frames is as follows. For every real linear functional ℓ on tuples let A_ℓ be the bounded self-adjoint real operator on H^d representing ℓ(M(Z)) by polarization. Define

    h(ℓ)=lim_n sup {〈Z,A_ℓ Z〉: ||Z||_HS=1, columns perpendicular to the first n basis vectors}.

The limit exists by nesting. Then C consists exactly of tuples R with positive semidefinite Gram R₀ satisfying ℓ(R)≤h(ℓ) tr R₀ for every ℓ. Indeed on tr R₀=1 the slice is compact by boundedness of the entries. Removing a fixed finite projection and normalizing leaves a weakly null unit sequence unchanged in the limit. Conversely near-maximizers on successive tails are weakly null and their moments have a convergent subsequence. Thus h is the support function of the slice, giving the assertion by separation. For zero trace both signs of every functional force R=0. These spectral limits are not assumed computable from finitely many matrix entries.

## EF2652C · PROVED · Exact global law
The closure of the frame tuples is exactly

    M(X)+R,     X*X≤I, R in C, X*X+R₀=I.

For necessity extract a weakly convergent subsequence of frames with limit X. Subtract X: all mixed terms vanish and the difference moments converge. Conversely add X to a realizing weakly null sequence and right multiply by the inverse square root of its resulting Gram, which tends to I. This gives frames converging in moments.

For passive access intersect this same closed set with second component J₀. In the converse the resulting frames satisfy ||JU_n−U_n J₀||_HS→0 by expanding the square. Their odd vectors therefore have complex Gram tending to I (the real cross-products and J cross-products converge). Complex orthonormalization of those vectors and inserting their J partners changes the real frame by o(1). This proves the intersection rule without assuming exact passive representatives of the tail.

Maximize PO2631B's finite Pfaffian word variation on the corresponding closed bounded tuple set. Continuity gives exactly the physical supremum. Attainment holds iff some maximizing tuple has a representation with R=0. A nonzero remainder in just one representation does not prove nonattainment. This law includes all bounded symbols, with no universal numerical convergence rate implied.

## EF2652D · NUMERICAL · Control
[Check](checks/), [results](experiments/). Exact quaternionic relations, noncommutation and concentrating bins are checked. No sampling or inference of a universal bound from these examples.

## EF2652E · PROVED · Effective noncompact subclass
On L²((0,1),R^m) suppose J is constant and both symbols are bounded measurable matrix multipliers plus compact skew perturbations. Assume available certified simultaneous simple-function approximations and finite-rank approximations making each total error ≤ε. For example use common step cells for Lipschitz fibres and certified singular tails for compact terms. Compress without clipping the approximants by restricting the original problem to a finite core as follows.

On each positive-measure cell span in scalar L² all component functions of restricted vectors in both finite-rank ranges. Add dm orthogonal scalar directions there, then tensor this enlarged span with R^m. The direct sum is the core. Every real frame can be moved into the core by cellwise scalar orthogonals fixing those range components: there are at most dm residual components of its columns per cell. These rotations commute with every constant matrix on each cell, preserve J and fix the skew finite-rank operators (their kernels contain the range complements). Therefore both original compressed symbols move by at most 2ε each. By the telescoping bound of PO2631C the supremum exceeds the true core maximum by at most 4 C_k ε. This uses contraction bounds only on original symbols. With certified core entries a δ-net of frames in operator norm gives additional error ≤4 C_k δ by the same argument. Such nets follow by rounding in finite dimensions and polar normalization: rounding within δ/2 in Frobenius norm changes singular values by at most δ/2, and polar correction costs at most another δ/2 for δ<1. For passive frames use complex columns. No joint spectral diagonalization is required.

## EF2652F · NO-GO · Nonattainment
Use m=4 with anticommuting orthogonal complex structures J,K and symbols

    G±(s)=(1−s)J/2 ± sK,    0<s<1.

Their pointwise norms are √((1−s)²/4+s²)<1. The contrast is noncompact since disjoint normalized indicators above 1/2 have orthogonal images of norm at least one. The two symbols do not commute on the interior. Charge rotation by J exchanges them, so every passive law agrees. For a normalized constant-direction indicator on the last 1/n of the interval and its K partner, the single sign variation is the average s=1−1/(2n). Add arbitrary orthogonal pairs for k>1 and retain that marginal. Thus the paired supremum is one. No finite frame attains it: each compressed symbol has norm strictly below one by pointwise strictness and compactness of the frame unit sphere. Its quasifree density is faithful by the finite canonical decomposition into independent planes with both occupation probabilities positive. Every word then has positive probability under both hypotheses. This bounded-aperture CAR example is not a proposed finite-energy material or a free reference source.
