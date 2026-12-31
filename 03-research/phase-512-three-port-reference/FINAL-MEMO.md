# CLOSED · A coherent second input changes the rate

## Record check

[511-2](../phase-511-exchange-gap-regression/FINAL-MEMO.md) reopens by changing the second input and output unitary. [Search](bibliography/). Priority OPEN. The fixed Fourier device, taper, index cuts and robust block argument are post-design. [428](../phase-428-energy-exchange-reference/FINAL-MEMO.md) used randomized reference states on translated slots. [510](../phase-510-exchange-clock-diagnostic/FINAL-MEMO.md) used identical independent inputs on separate rails. Here a single known reference waveform suffices on a separate rail. The change in rate compares observation classes, not a violation of a quantum lower bound.

## TPRX1 · PROVED · A linear complex observable

Use the EGRS1 source class on angular envelope band [−π,π] with second time moment ≤M² and probability measure convention dμ=dx/(2π) in frequency (rescale wavefunctions unitarily). Take a known positive carrier above 6π/5. As in XCD1 assume synchronized product inputs before fermionic antisymmetrization, spin polarization, empty auxiliary modes, ideal energy-resolved number detection, no false pairing and no clipping. The second electron has real spectral amplitude h constant on the source band, falling linearly to zero on each exterior strip of width π/5. Write γ=16/15. Integration gives plateau height 1/√γ, since the two squared ramps add 1/15 relative mass. Its second time moment is 5/(γπ²) by the squared derivative integral. This extra spectral room and the common alignment are explicit resources.

Use two columns 1/√3 and ζ^a/√3 of a three-port Fourier unitary, ζ=exp(2πi/3), a=0,1,2, leaving the remaining input empty. Uniformly order the two detected electrons. With port indices a,b and frequencies x,y, the density relative to μ² at each port pair is

    [p(x)|h(y)|² + |h(x)|²p(y) − 2 Re(ζ^(b−a) ρ(x,y) h(y) conj(h(x)))] / 18.

Indeed for a pure packet f the ordered amplitude is the antisymmetric determinant divided by √2, proportional to f(x)h(y)ζ^b−h(x)f(y)ζ^a. Mix linearly. Include equal ports and equal energy cells. Weight by Z=−2γ ζ^(a−b) inside the source square, zero outside. Summing over ports cancels the direct terms and the conjugate harmonic since Σ ζ=Σ ζ²=0. The signed complex measure has density exactly ρ(x,y). Thus a joint count law yields both quadratures without time reports. Post-detection clock noise drops out. A relative delay before scattering instead rotates the reference and must be controlled.

For a bounded test function F, Z F(x,y) estimates ∫Fρ dμ². With digital energies use the cell average of F. This replaces the target by the cell-projected kernel ρ_L on L equal intervals in each axis, still using all m independent pairs. Physical energy sorting only needs the source cells and an outside label. For unbounded L² tests use the same identity by truncation: on the square the unsigned density is (p(x)+p(y))/(2γ), uniformly bounded at fixed M. Indeed each normalized occupied mode has zero edge traces by finite second moment and hence sup norm ≤2π times its derivative L²(μ) norm by integration and Cauchy–Schwarz. Summing with the eigenweights gives p≤4π²M². Thus scalar second moments are bounded by a constant depending only on M times ‖F‖²₂, also after cell averaging.

## TPRX2 · PROVED · An explicit finite linear estimator

Use the orthonormal modes exp(ijx) and write w_j=max(1,|j|). For each occupied packet, periodic extension is H¹ because the zero extension is H¹. Parseval gives Σ j²ρ_jj≤M². Positivity gives

    Σ w_i² w_j² |ρ_ij|² ≤ (1+M²)².

Estimate entries w_i w_j≤R by sample means with the corresponding averaged Fourier tests; set others to zero. Each entry variance is ≤4γ²/m by unit modulus. The omitted squared mass is ≤(1+M²)²/(R+1)². On retained entries the squared bias is ≤‖ρ−ρ_L‖²_HS≤8M²/L². Indeed projection of each packet onto cell constants costs ≤2/L times its derivative norm by the interval cosine expansion, and the two orthogonal tensor-coordinate losses together cost at most twice the one-coordinate squared bound by convexity over pure states.

Hermitize and project onto trace-one positive matrices supported on |j|≤R. This is Frobenius projection onto a closed convex set. By nonexpansiveness relative to the projection of the truth, add at most M²/(R+1)² to the full root mean square bound: the truth's orthogonal projection to the matrix span omits trace l≤M²/(R+1)², and adding l times the normalized identity to the compression is its simplex projection. More explicitly, compare the estimate to the compression plus that identity term using invariance under scalar shifts as in TSM4. The resulting in-span error is at most the raw in-span error plus l; the out-of-span error is the raw tail. Apply Minkowski.

The [certificate](checks/linear.py) and [output](experiments/linear.txt) give expected Hilbert-Schmidt error below .198 for M=1, R=17, L=256 and m=50000, counting **50000 signal and 50000 reference electrons**. Columns are R, number of retained ordered coefficients and RMS upper millionths. This is not a trace-distance or success probability claim. It presumes known cell weights and a trusted interferometer. No optimization of the actual data was run.

## TPRX3 · PROVED · Removing the logarithmic counting loss

For m large set L=ceil(m^(1/3)). Group Fourier indices by a≤w_i<2a for dyadic a=1,2,4,..., and similarly b for j. Use blocks a≤b, reflecting the others after Hermitization. The following estimators target ρ_L. Its block nuclear norm is ≤C_M/(ab). To see this, the exact source block population at scale a is ≤(1+M²)/a². Projecting onto cell constants changes the square root of this population by at most 2M/L by the packet projection inequality and Minkowski in the weighted direct sum. For a≤L this gives the same order. Positivity factors a block through two Hilbert-Schmidt factors, giving the asserted nuclear bound for a,b≤L. Set all blocks touching scales above L to zero, charging O_M(L^(−2)) squared bias directly against the true kernel by TPRX2.

The entry sample means give squared Frobenius risk O(ab/m). A second estimator achieves O_M(√(b/m)/(ab)). Here are details to avoid a hidden logarithm. On each of the two complex unit spheres choose a 1/4-net of size ≤9^(2d) in dimension d by disjoint-ball volume. For each net pair, estimate the complex bilinear form by separate real and imaginary medians of group means with an odd number G of groups between 100b and 100b+2. The underlying rank-one Fourier test has L² norm one, so each component has uniformly bounded variance by TPRX1. For m≥2G use equal groups of floor(m/G) and discard leftovers. At radius t√(G/m) a component group fails with probability ≤C_M/t² by Chebyshev. The median fails only if half fail, giving ≤2^G(C_M/t²)^(G/2) for sufficiently large t. Union over both nets and components costs ≤2·9^(12b) since each block dimension is ≤3b. Integrating the resulting tail beyond a sufficiently large constant depending on M gives expected maximum complex error O_M(√(b/m)); below the cutoff use probability one.

Minimize maximum net discrepancy over the closed nuclear ball of radius C_M/(ab) containing the target, taking minimum Frobenius norm among ties. Compactness and convexity ensure existence, and vanishing positive quadratic regularization gives a measurable choice. The operator error is at most four times the maximum net estimation error by feasibility and approximating both unit vectors (two errors of at most one quarter the operator norm). Squared Frobenius error is bounded by operator error times nuclear error, proving the second estimate.

Use entry means for b≤m^(1/3) a^(−4/3), the nuclear-ball estimator above this threshold. For fixed a the dyadic sum of ab/m below threshold and of 1/(a√(bm)) above it is O_M(m^(−2/3) a^(−1/3)) by geometric sums. Summing over dyadic a is finite uniformly in m. The total cell bias and omitted squared tail are O_M(m^(−2/3)). Hermitization and physical projection as in TPRX2 preserve the resulting O_M(m^(−1/3)) expected Hilbert-Schmidt rate. The net construction is for existence and may be computationally expensive. TPRX2 is the separate finite-budget estimator.

## TPRX4 · PROVED · Matching quantum lower bound

Fix M>1/2. Use normalized Dirichlet sine modes e_j on the band, with squared derivative norms j²/4 and orthogonal derivatives. Take d=floor(n^(1/3)), a=κ/√n with fixed 0<κ≤1/4 and κ²<M²−1/4. For sign vectors θ of length d use pure packets

    √(1−da²) e₁ + a Σ_{i=1}^d θ_i e_{i+1}.

These belong to the source class since the excess derivative cost is at most da²(d+1)²/4≤κ². With n copies two neighboring sign choices have trace distance √(1−(1−2a²)^(2n))≤2κ by Bernoulli's inequality. No measurement with independent reference resources or classical adaptation increases this distance. For uniform signs, testing any bit has error at least (1−2κ)/2 by averaging neighboring pairs. Read the bits from signs of the real first-row entries of any proposed estimate. If H bits are wrong, the Hilbert-Schmidt error is at least √(1−da²) a√H. Use √H≥H/√d and average to obtain a constant times n^(−1/3) worst expected loss.

Thus even with a budget of n signal copies alone the rate cannot be improved uniformly. Counting reference copies as well, TPRX3 matches it in order with m=floor(n/2). For the overlapping moment regimes of EGRS4 and this theorem the observation class changes the exponent from 1/4 to 1/3. This is a comparison of uniform rates, not evidence that the specific finite estimator beats every other receiver at 100000 attempts.

## OPEN

How much uncertainty in the relative arrival or reference spectral phase destroys this rate? The reference, three-port dispersion, same-port pair resolution and isolation from occupied backgrounds require separate physical accounting.
