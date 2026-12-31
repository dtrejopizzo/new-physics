# CLOSED · One reference for the whole record

## Record check

[Protocol](DESIGN.md), [priority](bibliography/), [fresh references](../phase-007-finite-reference/FINAL-MEMO.md), [trusted benchmark](../phase-1240-direct-phase-control/FINAL-MEMO.md). Here the symmetry counts occupation of the second signal rail, not total electric charge. No absolute rail phase standard is supplied. All resources transforming under this symmetry must be included. The benchmark is a risk threshold from another model, not a claim about implementing its receiver.

## SR1241A · PROVED · Exact restricted circular law

Let M be a von Neumann algebra with commuting circle actions α (signal alone) and γ (common rotation), normal automorphisms continuous on the predual in norm. Let N be any α-stable von Neumann subalgebra of the γ fixed points. For normal preparation ω set ωθ=ω∘αθ. Allow all POVMs in N reporting a phase. Define the normal functional

    f(x)=∫ exp(−iθ) ωθ(x) dθ/(2π).

Then minimax squared chord risk is exactly 2−2||f restricted to N||. Restricting further to an α-stable inclusion costs exactly twice the drop of this norm. No trace or spectral gap is used.

Indeed the first moment T of a POVM is a contraction (approximate the circle by finite partitions and compress the diagonal phases via the column of square roots of effects). Conversely any contraction is the first moment of a POVM: compress the spectral measure of the unitary with block rows

    (T, √(1−TT*)), (√(1−T*T), −T*).

Unitarity follows by polynomial approximation to the square root using T(T*T)^k=(TT*)^k T. The spectral projections lie in M₂(N). Average cosine reward is Re f(T), attaining the dual norm by ultraweak compactness. Replacing T by ∫exp(−it)α_t(T)dt/(2π) keeps its value and norm bound and gives αθ(T)=exp(iθ)T. Thus the expected cosine is constant over θ. This proves minimax equality. A given POVM is minimax exactly when its first moment attains the real norm and the cosine reward is constant, since continuous risk with maximum equal to average is constant.

For independent signal and reference algebras with spatial tensor product, product preparation and common rotation of both factors, take N the full fixed algebra. Write f_S for the signal harmonic and g_R for the opposite reference harmonic (positive exponent). On N the functional equals the restriction of f_S tensor g_R by averaging over the common action and changing variables. Its norm is the product: the upper bound follows by polar decompositions of the normal functionals into positive parts and contractions, since the positive product has norm its value at identity. For equality tensor the two norming contractions projected onto their respective opposite rotation weights as above. Their product is invariant. Consequently for standalone optimal chord risks r_S,r_R,

    r_joint = r_S + r_R − r_S r_R/2.

A rotation-invariant reference gives risk two even with arbitrarily many probes. The product formula requires independence and full invariant access. It need not hold for correlated resources or a smaller receiver. Any adaptive protocol producing invariant effects is subject to the lower bound, without a promise that it realizes the optimum.

## SR1241B · PROVED · Shared ladder threshold

Use one reference with d consecutive integer weights 0 through d−1. For a density matrix the first harmonic norm is the sum of moduli of adjacent entries because Fourier projection selects one matrix diagonal with orthogonal rows and columns. Positivity bounds this by Σ√(p_j p_{j+1}) for populations p. A pure state with these populations realizes equality. The maximum is cos(π/(d+1)): the real path matrix with off-diagonal 1/2 has eigenvectors sin((j+1)kπ/(d+1)) by the addition formula and zero endpoints, with distinct eigenvalues cos(kπ/(d+1)), k=1,…,d. Equality requires the top sine population profile squared and all adjacent bounds tight, hence rank one by parallel neighboring Gram vectors for d>1. Phases are arbitrary for a known preparation.

Use N₀=100000 independent pure equatorial signal electrons with fixed unknown phase and independent flagged erasures before measurement at survival p=4/5. No further noise. Allow arbitrary collective invariant measurement and a single shared reference. Conditional on n survivors the normalized symmetric charge vectors have amplitudes √(binom(n,j)/2^n) by grouping strings. The first harmonic norm is again their adjacent sum. Orthogonal erasure flags make the unconditional norm its binomial average. Equivalently for m=n+1 and K binomial(m,1/2), this sum equals

    E √(1−X²),   X=(2K−m)/m,

by substituting adjacent binomial coefficients including zero endpoints. This gives an exact finite formula through SR1241A. Since 2(1−√(1−u))−u=(1−√(1−u))² lies between zero and u² on the unit interval, and independent fair signs give E X²=1/m and E X⁴=(3m²−2m)/m⁴ by counting paired indices, the standalone signal risk is between

    1/(N₀p+1) and 1/((N₀+1)p)+6/((N₀+1)(N₀+2)p²).

Use Jensen below. Above use 1/m²≤2/[m(m+1)] and absorb each reciprocal rising factorial into the binomial coefficient by increasing both indices, bounding remaining probability sums by one.

The [rational enclosure](checks/threshold.py) uses x²−x⁴/12 ≤ 2−2cos x ≤ x² for the tested x=π/(d+1), by alternating Taylor bounds. It encloses π using 16 atan(1/5)−4 atan(1/239) (double-angle twice gives tangent 120/119, subtraction gives tangent one in the first quadrant) with alternating series. The [receipt](experiments/threshold.txt) proves risk above 0.0000176 for d=1390 and below it for d=1391. Monotonicity proves minimality. This counts distinct weights, not electrons, energy or control bandwidth.

## OPEN

The shared optimum assumes ideal storage, erasure flags and all invariant POVMs. It is not a direct-versus-cyclic comparison at equal finite reference. Determine which part of this bound survives sequential destructive readout with bounded reference memory and whether the pentagon preparation itself supplies unpriced relative phase. Priority remains open.
