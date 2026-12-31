# CLOSED · Blind tomography from compatible triples

## Record check

[Design](DESIGN.md), [screen](bibliography/), [two-arm precedent](../phase-1010-blind-plane-separation/FINAL-MEMO.md), [aperture](../phase-1203-aperture-reference/FINAL-MEMO.md), [control](../phase-1204-yield-information-frontier/FINAL-MEMO.md). The resource here is one fixed set of orthonormal temporal modes with all occupations recorded together per copy. Reconstruction concerns the law across copies. Pair data means only expectations through degree two, excluding sample fluctuations encoding higher moments.

## BT1205A · PROVED · Minimum counts

In the zero-temperature chiral model inject one electron with arbitrary density matrix ρ in d≥2 orthonormal engineered packets in any positive band (0,W). Require each individual counter expectation to depend only on the diagonal in this packet basis for every ρ. Among packet and receiver choices the minimum number of counters is

* 2d−1 for data through pairs,
* d+1 for all records.

Triples suffice. These minima can simultaneously attain the least total squared derivative cost for the stated number k of normalized complex H¹₀ modes on duration T, namely (π/T)² Σ_{j=1}^k j². This is an existence statement with freely designed packets, no uniform conditioning assertion.

Write A for compressed sea covariance, L for the matrix of overlaps mapping packet coefficients to mode amplitudes, and S=LρL*. For any subset J the all-click probability is

    det A_J + Tr(adj(A_J) S_J).

Indeed for a pure packet the occupied projection gains a rank-one term. The squared norm after the corresponding annihilations is the Gram determinant of the occupied projections of the modes (successive holes wedge by CAR, with the squared wedge norm given by the alternating permutation sum). Expand the determinant in columns, where two added columns are dependent. Average over pure packets by linearity. In particular using det(A+S) for mixed inputs would generally be incorrect.

Each row of L has at most one nonzero entry since the outer product of that row must be diagonal by testing arbitrary small off-diagonal Hermitian perturbations of I/d. Every packet must occur or its coherence with another is invisible even to the full law by inclusion-exclusion. If two labels each occur once only their single shared pair sees their mutual coherence through degree two, giving at most one real linear functional of two unknowns. A nonzero kernel perturbation scaled small preserves positivity. Thus at most one singleton is allowed with pairs, proving the pair bound.

## BT1205B · PROVED · Continuum construction

Use the first k real Dirichlet sines after a real orthogonal mixing so that A=I/2+iB with B real skew and every off-diagonal nonzero. Indeed half-line Fourier projection on real modes has real part I/2 by reflection. Its imaginary form is nonzero on the first two sines. To see this, regularize negative frequencies by exp(εν) for ε>0. The inverse kernel is 1/[2π(ε+i(t−s))]. Antisymmetrizing the imaginary integral leaves a factor

    sin(πt/T) sin(πs/T) [cos(πs/T)−cos(πt/T)]/(t−s)

up to a nonzero constant on (0,T)² in the limit. This is positive almost everywhere and bounded by the cosine Lipschitz bound, which also dominates the regularized expression. For each pair the rotated entry is nonzero on an open dense set of rotations. From any rotation connect to one making the entry nonzero by a product of plane rotations with angles scaled by a common parameter (plane elimination generates SO(k)). The entry is analytic along this path and cannot vanish on an initial interval. Intersect finitely many open dense sets. Total cost is unchanged and minimal since in the sine expansion the total weight at each frequency is at most one by orthogonality and the weights sum to k. Each individual RMS cost is at most kπ/T.

The map R from band functions to these k overlaps is onto. Its adjoint is injective since the Fourier transform of a time-limited linear combination vanishing on an open band vanishes identically by analyticity. For any prescribed k by d matrix L₀ choose columns of F=R*(RR*)⁻¹ L₀. Scale by δ>0 so δ²F*F≤I, then add columns in ker R with Gram matrix I−δ²F*F (use d orthonormal kernel vectors times its positive square root). This realizes L=δL₀ with orthonormal physical packets. The kernel is infinite dimensional by finite codimension.

For pairs give label one a single row and each other label two rows, with entries 1 and i respectively before scaling, the singleton using 1. Singles determine the diagonal. Subtracting the background and diagonal contributions from pair ij gives −2 Re(conj(A_ij) S_ij). Taking the first row of the earlier label and each row of the later recovers both quadratures since B_ij never vanishes. This also handles d=2 with full records.

For k=d≥3 choose L₀=I. Pairs give all imaginary parts. In each unordered triple the remaining real equation after subtracting known terms is

    −2δ² Σ_{i<j in triple} B_iℓ B_ℓj Re ρ_ij

where ℓ is the third index, by the off-diagonal cofactor A_iℓ A_ℓj−A_ij A_ℓℓ. **This is only one equation for three edges.** The attempted inversion of individual edges from a lone triple is withdrawn (2026-12-28). The following obstruction covers every dimension and every full record at k=d.

## BT1205C · NO-GO · Diagonal phase symmetry

At k=d the coverage argument forces L invertible monomial. If A has an off-diagonal entry choose a real diagonal H separating its endpoints. The nonzero Hermitian Z=i[H,A] has zero diagonal. Every principal determinant has zero derivative at A along Z because diagonal unitary conjugation exp(itH) preserves every principal determinant. By the affine formula this is an exact invisible direction, even for singular minors. Pull back Z by L⁻¹ Z (L⁻¹)* to obtain a traceless nonzero Hermitian perturbation of I/d. If A is diagonal every off-diagonal perturbation is already invisible. Hence d counters never suffice, irrespective of bandwidth.

## BT1205D · PROVED · One extra row and finite calibration

Use k=d+1 with two rows for label d (1,i) and one real unit entry for each other label before scaling. Pairs determine all coherences incident to d and all remaining imaginary parts. For each pair i,j of singleton labels take the triple containing the first row of d. The two incident edges are now known. The displayed triple equation on the first rows isolates Re ρ_ij with nonzero coefficient. This proves the corrected minimum including d=2, where no triple is needed. The pair and triple counts concern the full mixed family. Even for the uniform pure relative phase circle in dimension two, two blind counters give at most one sinusoid with a repeated value, while three recover both quadratures.

For an explicit calibration bound take m recorded moments used above, and n=d² known probe states consisting of basis projectors and projectors onto normalized sums e_i+e_j and e_i+i e_j for i<j. They form a real Hermitian basis by subtracting diagonals. Let G be the m by n matrix of their exact moment columns. It has full column rank since the singles recover every diagonal including trace after accounting for the sea baseline (summing one row per label gives (d/2+δ²) times trace), then the preceding inversion applies. The unknown moment vector is Gc for real probe coefficients c. Each superposition coefficient has magnitude at most one by |ρ_ij|≤1/2 and each diagonal coefficient at most d by subtraction. Thus ||c||₂≤d√n.

Assume stationary independent shots, trusted probes and identical detection for training and target. With M shots per probe and M target shots, all entries of estimated G and target y have error at most ε except with probability at most m(n+1)/(4Mε²) by variance and a union bound. If the measured smallest singular value s of estimated G is positive, ordinary least squares gives

    ||ĉ−c||₂ ≤ ε(√m + √(mn) d√n)/s.

Indeed apply the left pseudoinverse to the target error minus the matrix error times c, using Frobenius domination. Hilbert–Schmidt state error is at most √n times this by unit probe norms. This is a conservative confidence guarantee costing (n+1)M shots, potentially vacuous under a finite budget. It assumes no device drift.

## Scope and controls

The same complete fixed-setting distributions admit a classical mixture of deterministic strings with probabilities given by the law itself. Independent Bernoulli draws with the specified singles cannot track varying coherences at fixed diagonal. Neither fact certifies contextuality or non-Gaussian dynamics. The density matrix lives in an engineered finite band subspace of the continuum and the RMS budget concerns capture only. Small δ and small sea entries can make inversion unstable.

## OPEN

Determine whether a quantitative conditioning bound survives fixed source bandwidth, capture cost, and calibration within 100000 shots, and whether higher connected terms remove or enlarge the diagonal symmetry kernel.
