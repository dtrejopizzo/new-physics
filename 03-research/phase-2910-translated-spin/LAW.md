# Calibrated spin reconstruction without a Wick expansion
## Record check
[Design](DESIGN.md), [source](bibliography/), [stationary contrasts](../phase-2909-stationary-contrast/LAW.md), [attempts](../phase-2901-vacancy-risk/LAW.md), [gate synthesis](../phase-2907-thermal-gates/LAW.md). Reopen 2909-7. The restriction below is on where the correlations live.

## TS2910A · CONDITIONAL · Interface
Keep the locked disk, attempted pairs, four positive-band columns, common efficiency floor η₀, gate slack δ>0 and private trine labels of SC2909. Signal spinors are in rails f₀,f₁ with disjoint closed frequency intervals separated by a positive gap. The two B columns and both rails lie in a known bounded interval K. Conditional on each pre-label history allow any gauge-invariant CAR state on K with joint four-column vacancy ≥a. Outside K take a stationary gauge-invariant state independent of K, with arbitrary spectral occupation. Both states can drift before the private choices. Classical mixtures of these contracts are allowed. No equilibrium or Gaussian assumption inside K. This does not include arbitrary correlations between K and its complement.

## TS2910B · PROVED · Exactly what survives
For the successful unnormalized state let R denote its one-body compression to K. It is a positive contraction since the instrument is contractive. Gauge invariance and independence kill the cross blocks. The exterior one-body block is its original stationary multiplier times success probability. A difference between occupations of a gate and its translate annihilates that multiplier exactly for each label. No determinant was used.

The ideal signed differences X,Y on A yield s x, where s is the expectation of A vacuum times vacancy of the B reference orbital, so s≥a. Indeed after creation only initially empty A contributes to single A occupancy. A full final A gives zero signed difference. Pullback on the initially empty A sector contributes the incident Pauli mean times the B vacancy projector by CAR. Thus R tested on X,Y gives the desired vector even with nonzero higher cumulants. R need not be Hilbert–Schmidt, so the earlier Hilbert–Schmidt error certificate alone is insufficient.

## TS2910C · PROVED · Translation inverse on the coherence
Choose τ positive less than T and small enough that Z, multiplication by exp(−2πiτf), is injective on K. On trace-class operators write D(M)=M−ZMZ*. On the rail cross block D is invertible. Indeed the dual annihilator of the range consists of intertwiners between two disjoint spectral arcs and is zero: polynomials in Z and Z* approximate a continuous function equal to one on one arc and zero on the other. This proves density. For a direct bounded inverse, subdivide both intervals into finitely many cells. On each cross rectangle choose unit phases z₀,z₁ in the two arcs and radii r₀,r₁ bounding the variations on the cells. Make r₀+r₁<d=|1−z₀ conjugate(z₁)| by the positive gap and compactness. Writing E(M)=ZMZ*−z₀ conjugate(z₁)M gives trace norm operator bound r₀+r₁ by expanding one multiplier at a time. Hence the geometric inverse of D converges there with ratio ≤(r₀+r₁)/d. Applied to |f₀〉〈f₁| restricted to that cell, truncation at degree n leaves residual trace norm ≤ratio^(n+1) times the cell trace norm. Each term has finite rank by binomial expansion. Summing cells and adding adjoints yields Hermitian approximants for X and Y.

## TS2910D · PROVED · From kernel to attempts
Fix ε=a/8. Reserve half the trace norm tolerance for truncation. Diagonalize each finite Hermitian preimage. Approximate its eigenvectors on K by Fourier restrictions of smooth gates supported in (0,T−τ), dense by analytic uniqueness for compact-band functions. The trace norm error for replacing a unit vector projector by the outer product of a vector at distance b is ≤b(2+b) by rank-one expansion. Multiply by absolute eigenvalue and sum, allowing factor two for D. This makes the residual ≤ε including truncation. Normalize each physical gate absorbing its squared norm in the coefficient, and use its translate. For each normalized gate synthesize its quadratic form with the legal RMS settings of TG2907D. Translation cancellation applies to the synthesized mean, not each component shot. All coefficients are finite. W is the maximum absolute coefficient sum of either final list. This is an existence proof without a small W guarantee.

## TS2910E · PROVED · Risk
Trace duality bounds each coordinate error before loss by ε. Affinity of the unnormalized input then bounds the spatial slope error by 2ε via opposite endpoints. Hence cumulative least singular value is ≥aΣη_t/2. Choose one list uniformly and an entry proportional to absolute coefficient, returning its signed click times twice the list norm on that coordinate. The conditional squared score moment is ≤4W²η_t. The trine residual estimator and predictable normalization of VR2901B–C give squared disk risk at most

    min(4,3000 W²/(N η₀ a²)),

since the coefficient 64·4·65/6 is below 3000. The vacuum/full blocking family of VR2901D is allowed within K and supplies an inverse-N lower order at fixed parameters even with collective processing. The upper bound requires no bath model during decoding beyond the common design assumptions.

## TS2910F · NUMERICAL · Arithmetic
[Checks](checks/control.py) and [output](experiments/control.txt) cover binomial sums and risk constants only. They do not evaluate W or prove the continuum inverse.

## TS2910G · OPEN · Test outside Gaussian mixtures
Exhibit a stationary continuum source with an unconditional finite-counter separation from convex Gaussian mixtures and a matched one-body control. Distinguish a shift in the reconstruction coefficient from an intrinsically quantum advantage over arbitrary classical records.
