# What can two counters extract from the same pair standard?
## Record check
[Comparison](bibliography/), [PO2631F](../phase-2631-paired-optimum/LAW.md), [replicas](../phase-2416-replica-pairing/LAW.md). Change 2631-6 by supplying a charged reference to both receivers. A known reference is different from two identical unknown copies. Priority open.

## PR2639A · CONDITIONAL · Contract
Use the two incident vectors (vacuum ± occupied pair)/√2 on f,g from PO2631F and its unchanged gauge-invariant sea. Write s=√det D for the restricted packet Gram area. On the aperture all normal moments agree, and the anomalous two-point difference is a simple alternating form of norm s. The full difference has only charge harmonics ±2 by restriction of the incident off-diagonal pair terms.

Supply the same fresh independent reference state σ on 2m fermion modes supported on charges 0,2,...,2m. Globally twirl the product of signal and reference, preserving relative phase. No extra coherent standard. Compare fixed passive one-particle mixing with two output number bits against selecting two orthogonal complex aperture modes, applying arbitrary total-charge-preserving unitaries on those modes and the reference, and reading the two signal occupations. The second class includes many-body control. Both can choose the same modes; even the signal components of two passive outputs span at most two dimensions. No feedforward or unobserved extra detector. Write V for total variation, success (1+V)/2. The resource equality covers state, copy and bit count, not interaction complexity.

## PR2639B · PROVED · Passive value
Put F=max |Tr σ a(v)a(u)| over orthonormal reference modes (zero for m=0). Then

    V_pass = s F.

Each output mean agrees between hypotheses by evenness and equal normal covariance. Thus the four probability differences are ± the coincidence difference and V is twice its magnitude. With outputs b_i=a(x_i)+a(y_i) split into aperture and reference components, expand b₁* b₂* b₂ b₁ before twirling. Pure signal terms are gauge invariant, odd terms vanish, and normal cross terms cancel. Only a product of the signal pair difference and reference pair expectation plus its conjugate survives. Its absolute value is bounded by 2sF√(det X det(I−X)), with X the two-by-two Gram of the x_i, by orthogonalizing each pair. Each eigenvalue λ gives λ(1−λ)≤1/4. Equality uses two balanced mixers between the maximizing pairs, with phase aligned. The same proof covers arbitrary even reference correlations. Positivity of the two-mode reduction gives F≤√(p₀₀p₁₁)≤1/2, attained for m≥1 by one balanced vacuum-pair standard with unused modes empty.

## PR2639C · PROVED · Charge-conserving value
Let σ_ab be the block between reference sectors with a,b pairs. Then

    V_exchange = s T,     T=Σ_{j=1}^m ||σ_{j,j−1}||₁.

Indeed on any two selected signal modes the density difference has only the vacuum-pair entry and its conjugate, of magnitude ≤s. Choose a maximizing pair. In total charge 2j the twirled difference is off diagonal between signal vacuum with j reference pairs and signal pair with j−1. The off-diagonal block is σ_{j,j−1} times the signal coefficient up to conjugation convention. Singular vectors give eigenvalues ±s times singular values. Rotate positive vectors into the vacuum subspace and negative vectors into the occupied-pair subspace within each total charge. Each rank fits both subspaces. Extend by a unitary on the remainder. Two occupation bits now attain the trace half-norm, with no measurement of reference charge. This implements a sector-dependent exchange, not a claim of quadratic BdG implementability.

With p_j=Tr σ_jj, factoring σ through its square root and applying Hilbert–Schmidt Cauchy–Schwarz gives T≤Σ√(p_j p_{j−1}). The latter is the Rayleigh quotient of the path with off-diagonals 1/2 on the unit vector √p. Substitution gives eigenvectors sin((j+1)kπ/(m+2)), k=1,...,m+1 with distinct eigenvalues cos(kπ/(m+2)), hence maximum cos(π/(m+2)). Equality requires the positive first profile and saturation of each block bound. A pure superposition of any one unit vector per sector with these normalized first amplitudes attains both. Even unrestricted invariant aperture measurements cannot exceed T: before restriction the incident pair has coefficient one, the independent invariant sea factors out after twirling, and restriction contracts distinguishability.

## PR2639D · NUMERICAL · Control
[Exact check](checks/) verifies the two-pair sine vector, the balanced Gram bound on a rational grid and the contrast ratio. No continuum discretization.

## PR2639E · PROVED · Same standard and continuous phase
Choose reference sector vectors occupying the first j disjoint mode pairs. If their pure amplitudes are c_j, the anomalous matrix has disjoint pair blocks of magnitudes |c_j c_{j−1}|: removing two electrons must turn one nested occupation set into its predecessor. Thus F is their maximum while T is their sum. At m=2 choose (1/2,1/√2,1/2). The same reference gives

    V_pass=s/(2√2),    V_exchange=s/√2.

Even reoptimizing the passive standard gives only s/2. At m=1 both optima are s/2; at zero both vanish. These statements include the sea on the bounded window and make no reducing-subspace assumption after gating.

Replace ± by e^(iθ) in the incident vector. For each optimal binary decision (passive coincidence parity or exchange sign), use its ±1 observable with the following symmetry. Randomize equally between the original setting and a signal charge rotation by π/2 with output sign reversed. This cancels the common offset and retains the first harmonic. Aligning the reference phase yields mean V cos(θ−φ) since the antipodal difference is 2V and no larger amplitude is possible by charge rotation. Two settings in quadrature identify θ modulo 2π if V>0. At quadrature the Bernoulli Fisher information is V² by direct differentiation, a fourfold ratio for the same nested m=2 standard. This is a protocol comparison, not an information optimum over all word processing.

## PR2639F · NO-GO · No generic amplification
Independent phase twirls remove the incident difference completely. Also any gauge-invariant incident hypotheses and gauge-invariant background produce exactly the same invariant output statistics with σ as with its charge dephasing: move the rotation through the invariant effect and average. This includes number-definite single-electron Pauli partners. Consequently the calculated advantage does not prove enhancement of their contrast by reference coherence. Charge-sector populations and available interactions must still be matched separately.
