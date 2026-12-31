# Optimal shared readout with a resolved two-level field

## Record check

[Design AE](DESIGN.md), [AD](CLASSICAL-LABEL.md), [B](CURVATURE.md), [K–M](DOMAIN.md), [screen](bibliography/). Reopen 1828-30 with N=M. The qubit trace constraint is the familiar Gill–Massar mechanism. The comparison here concerns the error after rotation-labelled recovery of the optimal record. No priority clearance.

## EC1828AE · PROVED · An exact two-cost comparison

Let M=L∞(Z,μ) ⊗ M₂ for a standard probability space, with faithful reference given by measurable faithful density matrices ρ_z integrated against μ. Take any finite list of centered finite-curvature score columns x_i. Allow variation of the central probabilities. Let W be the sum of squared score norms, K summed entropy curvature, F optimal single-POVM Fisher trace, and I the summed labelled error of **any** optimal full-access readout. Use standard Borel outcomes. Then

    I ≤ (W−F) + c (K−W),
    c = max_{u>0} (1+v−2h)/(g−1),      1 < c < C_*,

with g=u coth u, v=sech²u, h=gv as in AD. Both coefficients are individually sharp. The result permits a diffuse center, arbitrarily small local eigenvalues, and noncommuting scores. It does not assume a common measurement basis.

### Sector optimum

Split each x_i into its local mean and a centered column w_i(z). In the three-dimensional real centered score space put G=Σ_i w_i ⊗ w_i, λ=largest eigenvalue of G. All statements below until integration are pointwise. Diagonalize ρ with Bloch bias r in [0,1), so u=atanh r. The orthonormal score basis is X,Y,(Z₃−r1)/√(1−r²) for Pauli matrices X,Y,Z₃. A POVM has density 1+n·σ against its half-trace measure ν, with |n|≤1 and ∫n dν=0. Its real prediction operator P from AD fixes constants and has centered trace

    Tr P = ∫ [n₁²+n₂²+(1−r²)n₃²]/(1+r n₃) dν ≤ ∫(1−r n₃)dν = 1.

This follows by pairing each basis score with the density in the symmetric inner product. Hence Tr PG≤λ. Measuring the spectral projections of a unit top score realizes its rank-one centered projection and attains λ. For λ>0 equality requires and suffices for Tr P=1 and support on the top eigenspace, by positivity. In particular PG=GP=λP. At λ=0 these identities hold for every P.

### Why a hidden sector cannot evade the identity

Any POVM can be refined by recording the central variable. Concretely the four scalar entries of its integrated joint measure with central events disintegrate over μ. To see positivity, disintegrate the positive scalar measures of the two coordinate vectors and their real and imaginary sums, then polarize. Positivity and normalization hold simultaneously outside one null set by testing a countable generating algebra of events and a countable dense set of vectors, then extending by monotone classes. This yields a measurable field of POVMs. The refined outcome derivatives are the local score pairings, initially for bounded scores and then by L² contraction. Coarsening takes their conditional expectations. Consequently

    F = ∫ [Σ_i local_mean_i² + λ] dμ.

Indeed measurable maximizing directions exist by projecting the first basis vector with nonzero top projection and normalizing (the spectral projection is a pointwise limit of powers of G/λ for λ>0). Choose a fixed direction at zero. The local diagonalizations can use the same measurable projection rule.

If the original record is optimal, refinement loses no squared norm for any derivative. Each refined posterior score then equals its coarse counterpart almost surely. Pulling it back through the effects gives identical prediction columns y_i for both records, first by integration for simple reports then by contraction. Thus AD's labelled error agrees as well. The refined POVM is locally optimal almost everywhere since the local deficits are nonnegative. This avoids assuming that every optimizer explicitly reports z.

### Exact slack

The modular multipliers on centered columns are diagonal with entries (g,g,1), (h,h,1), (v,v,1) respectively. Central means incur zero error. Write Q for the projection onto the transverse plane and set R=1+v−2h as a scalar. For the local optimal record, AD and PG=GP give the local error

    Tr G − 2 Tr(h_op PG) + Tr(v_op PGP)
    = Tr G − λ + R Tr(Q PG) − Tr[v_op (P−P²)G],

where h_op and v_op denote the diagonal operators above. Also K−W has density (g−1)Tr(QG). Therefore the full slack is the integral of

    [c(g−1)−R] Tr(QG) + R Tr[Q(1−P)G] + Tr[v_op (P−P²)G].

Each term is nonnegative since P commutes with G, and R is the mean squared transverse rotation error in AB. Vanishing of all three almost everywhere is necessary and sufficient for equality. At r=0 take g=h=v=1. Integrability follows from finite K and contraction. Orientation of the transverse plane at zero is immaterial.

### Strict separation and sharpness

As u→0, g=1+u²/3+O(u⁴), v=1−u²+O(u⁴), h=1−2u²/3+O(u⁴), so R/(g−1) tends to one. At infinity it tends to zero. AB gives a value above one, hence a positive interior maximizer. At that maximizer the AD pencil tested on (1,1) gives c. It cannot be a maximizing eigenvector since the second component of A(1,1) is zero whereas that of B(1,1) is v−h≠0. Thus c<C_* strictly.

A transverse score alone at a maximizing bias attains the second coefficient with W=F. At the trace state take two orthogonal Pauli scores and read one sharply. Then K=W and I=W−F=1. For simultaneous equality with incompatible scores and both costs positive, use two positive-measure sectors carrying these two examples, with the absent second score set to zero in the first. Read the sector and the indicated projective measurement. Scores can be rescaled independently by sector. This also works over a nonatomic base.

## EC1828AF · PROVED · Full-access bracket beyond the field

On arbitrary von Neumann algebras the least universal coefficient for I versus K−F over attained full-access optima lies in [c,C_*] by AE and AD. The lower example survives on type III factors: tensor the one-score qubit example with a fixed faithful type III reference. Any joint POVM slices to a qubit POVM with the same derivatives, and the chosen tensor readout has unchanged recovered error by product modular action. For genuinely incompatible inputs add an independent tracial qubit with two Pauli scores scaled by ε. The joint product measurement attains the sum of the separate optima by slicing in both directions. Its ratio tends to c as ε decreases to zero.

## OPEN

In higher factors an optimal readout need not be diagonal in the score covariance. In AD's local expression the cancellation needed for AE is control of the cross term between y_i and x_i−y_i after applying the modular multiplier 1−h. Determine whether optimality supplies this control without the two-level trace constraint. A continuous center represents classical sector labels, not coherent continuum electron dynamics.

Update: [AG–AH](OPTIMAL-FACTOR.md) refute the general AE extension and close the AF bracket at its upper endpoint for arbitrary list sizes.
