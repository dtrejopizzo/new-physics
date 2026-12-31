# CLOSED · Three hidden coherences with a counter-matched finite risk gap

## Record check

[369-1](../phase-369-reference-drift/FINAL-MEMO.md) reopens with a three-axis continuum experiment. [Search](bibliography/). Priority OPEN. The calculation compares two distinct benchmark classes, not their hybrids. Constants are design choices, not measured parameters. Rates and occupancy tolerances refer to independent preparations. [Exact checks](checks/) bound the rational constants.

## DPA1 · PROVED · A continuous ambiguity with full marginal count symmetry

Work in the detuning representation on the line with an aperture |t|≤T/2. Use six real even modes

    f_j(t)=2(1+cos(2πt/T)) cos(6πjt/T)/√(3T),   j=1,...,6,

zero outside. They are orthonormal since the squared envelope has harmonics only through order two, with constant term 3/2, and the carrier indices differ by at least three. Values and first derivatives vanish at the endpoints. The first three span S, the last three E in corresponding order. All orthogonal modes are vacuum. Time and detuning energy use the ordinary multiplication and Fourier representations on the line, without periodic boundary conditions.

Define J(v) as the real skew matrix x↦v×x. On S⊕E specify the effective gauge-invariant Gaussian covariance

    C = [ I/2+iJ(θ)        bI             ]
        [ bI               I/2+D+iJ(w)    ].

Here ||θ||≤r=.02, .480≤b≤.481, D is real symmetric of operator norm ≤.003, and ||w||≤ε=.0002. Estimate the entire real vector θ with squared Euclidean loss. The incoming covariance on these six modes is C_in=I/2+(C−I/2)/η for η=.99. Both it and its complement are strictly positive since ||J(v)||=||v|| by the cross product identity and

    (η/2−r)(η/2−.003−ε)−.481² = .002244 > 0.

Indeed the two block quadratic forms are bounded below after scaling by η by the corresponding positive two-by-two scalar form on component norms. The incoming model is a finite excitation on a continuum line, with independent copies and no assumed binary promise. The reference modes are part of the supplied state, not a free calibration standard.

For fixed nuisance the time and energy one-body densities are independent of θ: both mode evaluation vectors are real since the functions are real and even, and the skew quadratic form vanishes. On the subfamily w=0 the simultaneous reversal θ↦−θ conjugates the entire incoming matrix. In either representation all count correlations are determinants of the kernel at the specified points by Wick, unchanged since Hermitian determinants are real. They determine the complete counting law: expand the expectation of the product over detected particles of (1+g) in factorial moments, terminating at six particles, and use simple g to obtain every joint bin generating polynomial. This proves invariance even with coincidence readout. Choosing either representation adaptively on each fresh copy preserves identical transcript laws by conditioning.

Thus the minimax risk for this class is exactly r² at every sample size. For antipodes of norm r the average squared error is r² plus the mean squared norm of the reported vector under the common law. Reporting zero attains the bound. This does not cover mixing bases within one copy, coherent preprocessing, or simultaneous access to marginal and signal experiments on different copies. Higher correlations can still encode unoriented information.

## DPA2 · PROVED · Four compatible counts per copy

For each coordinate j take cyclic indices (j,l,m). On S measure the two vectors (f_l ± i f_m)/√2, with the corresponding vectors on E using indices shifted by three. These diagonalize the compressed iJ(θ) with eigenvalues ±θ_j in that order. The four modes within one setting are orthogonal. Cycle the three settings on disjoint groups of n=33333 copies, N=99999 total. In the selected four-dimensional compression use transmission η and independent half-occupied replacement modes. The resulting covariance is precisely the compression of C. Write X,Y for half the differences of the two signal and two reference counts respectively. Then

    E X=θ_j,   E Y=w_j,    Cov(X,Y)=−b²/2,
    Var X ≤ 1/8,            Var Y ≤ 1/8 + (.003)²/2.

The real symmetric D contributes equally to both reference occupations. In the circular basis its off-diagonal has magnitude at most .003 and iJ(w) compresses diagonally. For distinct ports Wick gives occupation covariance minus the squared modulus of the corresponding entry. The signal pair is diagonal and only matching signal and reference ports have cross entry b. These facts prove the displayed bounds including the positive variance cost from reference anisotropy.

Use the fixed coefficient c=4(.480)², and report each sample average of X+cY. No pilot, fitted slope or revealed nuisance value is used. The worst-case total risk is at most

    3[(1−c²+4c²(.003)²)/(8n) + c² ε²].

Indeed the covariance term is −cb²≤−c²/4 and each bias has magnitude ≤cε. The same bound holds for independent copies with deterministic nuisance variation within these envelopes. The three means identify θ exactly when w=0 and otherwise only up to an additive vector of norm ≤cε for constant w. Full expectation of X alone always identifies θ. The biased estimator prices the residual instead of assuming it away.

## DPA3 · PROVED · Even ideal signal access has larger minimax risk

Give the comparator all three incoming signal modes without transmission loss or restrictions on collective processing over N copies. Each coordinate derivative of its covariance has squared Hilbert–Schmidt norm 2/η². In PSC1 the symmetric variance weights (p_i+p_j)/2−p_i p_j are at least 1/4−r²/η² since all occupations differ from 1/2 by at most r/η. Thus the full quantum information per coordinate is at most 2/(η²/4−r²). Product scores add by differentiation and have zero cross-copy means. The PSC1 effect inequality applies to every joint measurement (for general outputs apply to finite partitions and approximate bounded clipped estimates by simple reports).

Use the product of the PSC3 cosine-squared priors with half-width r/√3, inside the ball. For each coordinate the same integration by parts and Cauchy argument gives risk at least the reciprocal of the coordinate information bound plus prior information in the denominator. Summing gives

    worst signal risk ≥ 3/[2N/(η²/4−r²)+30/r²] > 3.36 × 10⁻⁶.

The DPA2 bound is below 1.81 × 10⁻⁶ and below 54% of this lower bound. This is a worst-case risk comparison across continuous families, not an improvement at every parameter. It also holds against signal-only protocols using fewer counters or adaptive classical memory.

## DPA4 · PROVED · A finite-rate passive capture model

Here is an additional model-level realization, derived after the risk calculation. Put F(t) equal to the column of conjugated selected waveforms so that ∫ FF* = I₄. For a scalar incoming one-particle amplitude u, memory vector x and scalar outgoing amplitude y, use

    x′=Lx+g u,   y=u−g* x,
    A(t)=[I−η∫_t^{T/2} FF*]^(1/2),  L=−A⁻¹ A′,   g=√η A⁻¹ F.

Write h=√(1−η). Then hI≤A≤I. Differentiation of A² gives AA′+A′A=η FF*, hence L+L*=−gg*. Thus d||x||²/dt=|u|²−|y|². Solving backwards with u=y+g*x gives an inverse for arbitrary terminal memory and outgoing field. This is a causal forward unitary on one-particle data, hence number-preserving on exterior powers. The skew part of L is a required coherent memory control. Since (Ax)′=√η F u, terminal memory is h times initial memory plus the four desired amplitudes times √η. Independent initial memory at half filling supplies exactly the DPA2 noise. No measurement of its initial occupations is assumed.

For explicit sufficient caps let M= sup ||F||, V=sup ||F′||. Differentiating the waveforms gives M≤8/√(3T), V≤148π/(T√(3T)) by summing four squared bounds (each individual circular mode uses the sum of squares of two real modes divided by two). Put U=ηM²/(2h), W=(2ηMV+2U²)/(2h). Inverting AZ+ZA=B by integrating exp(−sA) B exp(−sA) from zero to infinity gives ||Z||≤||B||/(2h). The positive square root is differentiable by this invertibility and the implicit function theorem. Applying twice to A² yields ||A′||≤U, ||A″||≤W. Consequently

    ||g||≤√η M/h,  ||g′||≤√η(V/h+UM/h²),
    ||L||≤U/h,     ||L′||≤W/h+U²/h².

The envelope gives zero coupling at both ends. These are finite peak and slew requirements for a Markov model, not strict Fourier band limits.

## OPEN

The preparation has engineered real cross correlations. A sharp chiral Fermi sea does not automatically supply them. The signed detuning model allows both frequency signs and does not certify injection above a filled band. There are no measured noise or bandwidth receipts. Determine whether a common background and positive-energy source can realize this separation, and test hybrid benchmarks. The three independent coordinates are imaginary coherences, not arbitrary wave-function recovery. No gate closure.
