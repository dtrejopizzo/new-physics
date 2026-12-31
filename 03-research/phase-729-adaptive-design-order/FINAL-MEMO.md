# CLOSED · Adaptive risk from a worst-point design

## Record check

[728-1](../phase-728-mirror-bayes-order/FINAL-MEMO.md) does not permit feedback in its product argument. [724](../phase-724-adaptive-resonance-bound/FINAL-MEMO.md) supplies a disk prior. [019](../phase-019-optimal-reconstruction/RISK.md) treats an earlier reconstruction experiment. [Search limits](bibliography/README.md). The finite support count, prior scaling and additive gap were selected during analysis. No originality claim.

## ADO1 · PROVED · A global design formula for affine binary records

Let z range over the closed real unit disk. Each repeatable action a yields a fresh bit with known probability p_a(z)=d_a+b_aᵀz strictly between zero and one on the disk. The available action set is fixed and arbitrary, with at least two independent slopes. Drop uninformative actions, which can be simulated by private randomness. Assume measurable policies and uniformly bounded Fisher matrices. An action may depend on the entire classical past. Every action costs one trial, with no cross-trial constraints, hidden drift or quantum memory. Define

    V_a(z)=p_a(z)(1−p_a(z)),   I_a(z)=b_a b_aᵀ/V_a(z),
    C=sup_z inf_π tr[(Σ_a π_a I_a(z))⁻¹],

where π ranges over finite probability mixtures and singular matrices cost infinity. C is finite by the independent pair and positive by bounded information. Write R_N for the minimax squared Euclidean error allowing arbitrary feedback and estimators and R_N^fixed for its predetermined-design counterpart. For N>28 and 0<r<1,

    (1−r) C / [1+12(1−r) C/(N r²)] ≤ N R_N ≤ N R_N^fixed ≤ N C/(N−28).

In particular both leading constants equal C. The statement concerns worst-case squared error over the entire disk, including its boundary.

### Lower bound for arbitrary feedback

Fix any z₀ and use the prior z=(1−r)z₀+r y with y of density 3(1−||y||²)²/π on the disk. Its score covariance is 12 I/r² by ARB1. Let S be the joint prior and data score. Conditional on the private seed, differentiate the finite binary transcript probabilities at fixed histories. The chosen actions have no derivative there. The data score increments are conditionally centered, giving

    E SSᵀ = 12 I/r² + Σ_i E I_{a_i}(z).

The score identity E[(estimate−z) Sᵀ]=I follows by integration by parts since the prior vanishes at the boundary. Estimators may be projected first. Uniform information bounds justify averaging over seeds by Cauchy–Schwarz. Subtracting the linear predictor (E SSᵀ)⁻¹ S from the error and expanding its squared norm gives the lower bound tr[(E SSᵀ)⁻¹].

By concavity of V_a, V_a(z)≥(1−r)V_a(z₀) simultaneously for all actions. Thus the data contribution is at most N M/(1−r) in matrix order, where M is the average expected information evaluated at z₀ for the actions actually chosen. M belongs to the closed convex hull at z₀: bounded matrix values can be approximated in expectation by a finite partition of their range. No independence given the realized design is used.

Set t=12(1−r)/(Nr²). For any finite design with positive eigenvalues λ_j,

    tr[(M+tI)⁻¹] = Σ_j λ_j⁻¹/(1+t λ_j⁻¹) ≥ L/(1+tL),   L=tr(M⁻¹).

This holds also in the singular limit, whose right side is 1/t. Replace L by the local infimum using monotonicity and take limits to cover the closed hull. Inversion reverses positive definite order by conjugation and scalar spectral inversion. Supremizing the resulting lower bound over z₀ proves the claim.

### Fixed upper bound without knowing the worst state

A linear design has weights π_a and real two-vector coefficients l_a satisfying Σ π_a l_a b_aᵀ=I. Define its variance cost

    Q(z)=Σ π_a ||l_a||² V_a(z).

For a given nonsingular mixture M=Σ π_a I_a(z₀), coefficients l_a=M⁻¹ b_a/V_a(z₀) attain Q(z₀)=tr M⁻¹. They minimize Q there: any feasible perturbation has zero cross term by the matrix constraint. At each point choose a design with Q(z₀)<C+ε. Four actions suffice to represent its information matrix in the three-dimensional symmetric matrix space. Specifically, if more are used, an affine dependence of the matrices allows moving weights until one vanishes while preserving the barycenter. Recompute the indicated coefficients after reduction.

These local designs are fixed unbiased rules on the whole disk. Their costs are concave quadratic polynomials in z. Continuity and compactness give finitely many Q_j whose pointwise minimum is strictly below C+ε everywhere. There is one convex combination bounded by C+ε everywhere. Indeed the set of vectors x with x_j≤Q_j(z) simultaneously for some z is closed by compactness, convex by concavity and downward closed. The constant vector (C+ε)1 lies outside it. Subtract its nearest point in this set from the constant vector. The resulting nonzero separating normal is nonnegative by downward closure (the nearest-point inequality follows by differentiating along segments). Normalize it to sum one. This gives the desired weights. At most seven polynomials are needed by the same affine elimination in six coefficient dimensions. Combining the designs with these weights preserves the matrix constraint, hence uses at most 28 labeled actions.

Repeat each label at least ceiling((N−28)π_a) times, which fits in N. Ignore any unused observations. For empirical means Y_a use Σ π_a l_a(Y_a−d_a). This estimator is unbiased at every z, with squared risk at most Q(z)/(N−28) by independent replication. Projection onto the disk can only improve it. Let ε decrease to zero. This proves the finite upper bound without an attained saddle point or an implementable oracle for z.

## ADO2 · PROVED · Strict leading separation for adaptive mirror receivers

Take the LCD disk and any repeatable common class of real nonnegative capture magnitudes on the unit aperture with q≤0.30 as in MBO1. Each action starts in the same calibrated condition. Include two independent slopes, for example the two rested LCD2 pulses. Use known action-wise response and known readout parameters identical for a pulse and its mirror. Denote the two constants by C₀ and C₁₀ in reflected coordinates.

For each informative action the probabilities meet ADO1. In particular a nonzero compact capture has strictly positive mass on every frequency half-line by analyticity. The background alone bounds the probability away from zero for that action and the total is ≤0.301. For uniform information even when loads vanish, the compact-band signal excess at any disk point is ≤0.30. For the shifted class a uniform bound also follows directly from spectral mass: the shifted kernel spectrum at positive signal frequencies samples the real kernel on [−10,0]. Its mass there need not be small compared with the tail below −10. We therefore give the needed independent argument below.

**Uniform tail lemma.** For any real nonnegative magnitude w, put M=∫w. A constant c>0 independent of w satisfies ∫_{10}^{11}|ŵ|²≥c M². Otherwise normalize a sequence to mass one. All moments on [0,1] are bounded by one. Extract a diagonal subsequence converging for each moment by successive subsequences. The unnormalized Fourier integrals converge uniformly on compact complex sets by the exponential series and factorial tail domination. The entire limit equals one at zero yet has zero integral of squared modulus on [10,11], contradicting analytic uniqueness. This proves the assertion including Fourier normalization. By reality the negative tail has the same bound. Both signal gradients have norm ≤η M² by CCM2, so the Fisher norm is bounded by a constant times M²≤q, as required.

Write B_a=||b_a||. By MBO1 the signal gradients agree after reflection and the variance difference is at least 0.09 B_a, with B_a≤0.075. For every feasible linear design, its cost decreases uniformly by at least

    0.09 Σ π_a ||l_a||² B_a ≥ 0.09 · 4 / 0.075 = 4.8.

Indeed tracing the unbiasedness constraint gives 2≤Σ π_a ||l_a|| B_a and weighted Cauchy–Schwarz gives the inequality. The same coefficients work after changing the known offsets. Taking pointwise design infima and then suprema proves C₁₀≤C₀−4.8. In particular

    liminf N (R_N,resonant − R_N,mirror^fixed) ≥ 4.8,

where the resonant receiver may use arbitrary feedback. The product is N times the risk difference. This is an additive bound on the leading constant in the specified disk coordinates, not a fixed percentage gain. It strengthens an exponentially small nonadaptive guarantee in a repeatable calibrated model. It does not require that the adaptive resonant policy can be simulated.

### Finite sufficient condition and limitations

Combining the bounds, a sufficient condition for strict separation at N>28 is

    r C₀ + 12 C₀²/(Nr²) + 28 C₀/(N−28) < 4.8.

Use 1/(1+x)≥1−x in the lower bound. Taking r=N^(−1/3) gives a controlled vanishing remainder. For the LCD2 pair a coarse C₀≤7000 follows by equal allocation, squared inverse slope norm below 276²/0.9² and click probabilities below 0.037, giving 2·276²·0.037/0.9²<7000. This sufficient test with that upper envelope is inconclusive at 100000. It must not replace the narrower finite certificate of phase 727.

The theorem prices trials but assumes repeatable reset, known readout and transfer, and constant detuning available within a common cap. Arbitrary feedback refers to classical selection of the next waveform within each receiver class. It does not include coherent cross-shot strategies. No signal-plane dominance or universal uncertainty law follows.

## Next dependency

Extend the design comparison to unknown readout with standards counted, or tighten the finite lower bound on a realistic pulse class. Investigate controlled reset error before treating repeatability as an experimental fact.
