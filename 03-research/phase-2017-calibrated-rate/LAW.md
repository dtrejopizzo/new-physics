# Cost of paired calibration on a continuum
## Record check
[Design](DESIGN.md), [prior screen](bibliography/), [PF2016](../phase-2016-paired-fibres/LAW.md), [direct moment inverse](../phase-601-moment-minimax/FINAL-MEMO.md). The taper schedule below is a construction choice. No novelty claim.

## CR2017A · PROVED · Experiment and rate
Use PF2016A–B with angular frequency and time in reciprocal units, both intervals [−1,1], fixed time-bandwidth product. Write Wg(t)=∫exp(−ixt)g(x)dx/√(2π) on the aperture. Conjugating the gate on the hole rail undoes its reflected conjugation in absolute value. Thus after subtracting the off probability and correcting the known sign, each normalized complex gate h gives excess |〈h,W(a_j g)〉|² for g=f or pilot, a₁=√η₁ u and a₂=√η₂ conjugate(v). These are differences of physical probabilities. Assume independent preparations, fixed unknown off law as in PF2016, fixed unknown efficiencies η₀≤η_j≤1 with η₀>0 and one selectable single-rail count per attempt.

Fix normalized f in complex H¹₀ of the band, ||f′||₂≤M, M≥4. This prices rms duration around zero by Plancherel with zero extension. Assume |u|²+|v|²=1, each mask Lipschitz with constant ≤B fixed, and ||uvf||₂≥r for fixed 0<r≤1/2. Allow designed known normalized band pilots including the tapered family below. No coherent signal-pilot mixing. The minimax expected loss over this experiment, including adaptive choices and all N off, pilot and signal attempts, satisfies

    inf_strategy sup_model E ½|| |f̂〉〈f̂| − |f〉〈f| ||₁ = Θ(log log N / log N).

Constants may depend on M,B,r,η₀. The following upper and lower bounds prove the assertion. No useful shot threshold at 100000 is implied.

## CR2017B · PROVED · Charged ray tomography
Use first m real orthonormal Legendre polynomials on the aperture. For each rail measure every basis gate and each pair sum with relative phase 0 and π/2 divided by √2. These m² gates recover all entries of each projected outer product by polarization. For each gate and rail spend q=floor(N/(6m²)) trials in each of off, pilot and signal, reusing the off estimate. Each difference has variance ≤1/(2q). Each off-diagonal real or imaginary entry uses a difference minus half each diagonal, so its variance is ≤2/q by the L² triangle inequality. Thus mean squared Hilbert–Schmidt error ≤4m²/q without requiring independent entries.

Fit the nearest positive matrix of rank at most one by keeping the positive part of the largest eigenvalue and a corresponding unit vector (break ties by projected coordinate order). This minimizes by expanding the squared norm and maximizing the Rayleigh quotient. Its error is at most twice the original. For estimated and true factors x,y, let a,b be their norms and c the absolute inner product. Then

    min_phase ||x−phase y||² = a²+b²−2c ≤ √2 ||xx*−yy*||_HS

since the difference of squared sides in reverse order is (a²−b²)²+4c(a²+b²−2c). Hence expected projected vector error up to phase is ≤C m N^(−1/4) for N≥12m² by Jensen. Each of the four rays has its own phase.

## CR2017C · PROVED · Continuation with a separate Taylor cutoff
For any product g of norm ≤1, Taylor truncate Wg at degree m−1. The remainder in aperture L² is ≤4/m! by the integral remainder on real arguments and Cauchy–Schwarz. The estimated temporal polynomial thus differs from this Taylor polynomial up to phase by expected norm ≤C(m N^(−1/4)+1/m!). This comparison projects the remainder before inversion.

On degree <m polynomials extracting any monomial coefficient has norm ≤8^m. Indeed the ordinary Legendre recurrence bounds coefficient absolute sums by 3^j by induction from 1,x. Normalization multiplies by √(j+1/2), and the sum over j<m is ≤8^m. Recover spectral moments of orders j<k≤m by multiplying the corresponding temporal coefficients by √(2π)i^j j!. Combine these with the normalized spectral Legendre coefficients. The resulting degree <k estimator differs from the true spectral projection up to phase by expected L² norm at most

    C √k 8^(m+k) k! (m N^(−1/4)+1/m!).

For H¹ products the omitted tail is ≤||g′||₂/√(k(k+1)). Indeed for normalized Legendre L_j the functions √(1−x²)L′_j/√(j(j+1)), j≥1, are orthonormal by the Legendre equation and integration by parts. Bessel applied to √(1−x²)g′ gives the claim. Thus the signal products cost at most (B+M)/k beyond the inversion term.

Take m=3k and k=floor(log N/(16 log log N)) for sufficiently large N. Using log(k!)=k log k−k+O(log k), the noise term has log ≤(−3/16+o(1))log N and the remainder term log ≤−2k log k+O(k). Both are o(1/k).

## CR2017D · PROVED · Finite duration calibration and phase locking
Use pilot p_k proportional to min(1,k²(1−|x|)), k≥2. Before normalization its squared norm is 2−4/(3k²), derivative squared norm 2k². Thus each pilot has finite rms duration k/√(1−2/(3k²)), growing with N. Its distance to 1/√2 is O(1/k) by the edge width and normalization. Apply C to recover the projected pilot product, multiply by √2 and compare directly with the projection of a_j. Contractivity costs O(1/k). Only the tail of a_j itself is needed, ≤√2 B/k. Applying the derivative bound to the tapered pilot instead would lose this rate.

Clip estimated masks to the complex unit disk and signal products to radius √2 M, valid by integration of f′ from the endpoint. Nearest disk projection contracts errors. Write α_j,β_j for estimates and a_j,b_j=a_j f for targets. In the proof rotate each estimated pair by its mask phase, then remove one common signal phase. This leaves the estimator ray unchanged and only one relative signal phase to learn. For phase-aligned component errors with sum e, the two cross products β₁α₂ and β₂α₁ differ from a₁a₂f up to their respective signal phases by errors with sum ≤(1+√2 M)e. Choose a unit scalar on β₂ minimizing the cross-product distance, with arbitrary tie choice. By optimality and triangle inequality the remaining phase chord is ≤2(1+√2 M)e/(η₀r), since ||a₁a₂f||₂≥η₀r. This costs at most that much extra signal norm. The phase convention is equivariant for unique minimizers and the bound holds for every minimizer in a tie.

Form (conj(α₁)β₁+conj(α₂)β₂)/max(η₀,|α₁|²+|α₂|²). At the targets this equals f. The numerator changes in L² by at most (1+√2 M) times the updated error sum, the denominator by at most twice that sum. Subtract the denominator times f before dividing to get O(e) error. Normalize, paying at most twice the error, with any unit fallback at zero. Half trace distance is √(1−|〈f̂,f〉|²) by diagonalization on the span, bounded by aligned vector error. Taking expectations proves the upper bound.

## CR2017E · PROVED · Adaptive converse
Fix balanced constant masks u=v=1/√2 and unit efficiencies. Let f₀ be the first normalized Dirichlet sine on the band. Among the next k+1 real sine modes choose a normalized combination h orthogonal to monomials of degrees below k, possible by dimension. Its derivative norm is at most (k+2)π/2. Set δ=1/(k+2) and f±=√(1−δ²)f₀±δh. Orthogonality of derivatives gives squared duration ≤π²/2<16 and both have overlap norm 1/2. The ray distance is 2δ√(1−δ²).

Taylor cancellation gives ||Wh||₂≤4/k!. Every signal Bernoulli probability differs by at most Cδ/k! by expanding the squares and contracting the gate. All off and pilot probabilities agree. Couple choices while histories match. The union bound gives transcript total variation ≤CNδ/k! for arbitrary adaptive strategies. Take k=ceil(2 log N/log log N), making this o(1) by the factorial estimate. On coincident transcripts the sum of losses is at least the ray distance, so maximal expected loss is at least δ√(1−δ²)(1−o(1)). This two-point lower bound complements an upper bound over the continuous class.

## CR2017F · NO-GO · Signal localization alone
Drop only the uniform mask derivative bound. Take u=v=exp(iDx)/√2 and the first two Dirichlet sines as orthogonal alternatives. Both obey the rms and overlap bounds. The two effective masks translate in opposite directions and both aperture norms vanish as D tends to infinity by L² integrability. For each fixed N the adaptive transcript distance tends to zero by the same coupling even if the converter is revealed. Worst expected error is at least 1/2. No claim is made that this unrestricted converter family is causal in a specific circuit.

## CR2017G · NUMERICAL · Exact controls
[Script](checks/control.py) and [output](experiments/control.txt) check polynomial moment cancellation on an auxiliary family, taper normalization, and the factorial part of the continuation error. They do not simulate a detector or establish asymptotic constants.

Post-check correction. The initial stress assertion that k² times the factorial factor is below one at k=32 failed. The script now preserves this failure and separately tests k=64. This illustrates the preasymptotic cost of the bound.

## CR2017H · PROVED · One fixed finite-rms pilot suffices
This strengthening after G supersedes the resource requirement of construction D. Take p(x)=√15 (1−x²)/4 for every N. Direct integration gives norm one and squared rms duration 5/2. Use the same trial schedule. Do not divide aperture-inverted data pointwise by p.

Let S_k be polynomials of degree <k vanishing at both endpoints. For each real orthonormal basis element q of this space the coefficient of mask a along q equals the integral of (q/p)(pa). The quotient is polynomial of degree <k−2. Each q has coefficient absolute sum ≤8^k by C and Cauchy–Schwarz. Division by 1−x² gives coefficients equal to partial parity sums, hence quotient absolute sum ≤2k 8^k after normalization. Therefore using the recovered moments in C for pa yields the whole S_k projection up to phase with expected error at most

    C k^(3/2) 8^(m+k) k! (m N^(−1/4)+1/m!) = o(1/k).

To bound approximation bias let A be the unconstrained degree <k Legendre projection of a. For ordinary Legendre P_j, summing (2j+1)P_j=P′_{j+1}−P′_{j−1} with P′_{−1}=0 gives

    A(1)=a(1)−∫ a′(x)(P_k(x)+P_{k−1}(x)) dx / 2.

The lower endpoint term cancels. Reflection handles A(−1). Thus both endpoint values are bounded by 1+2B by Cauchy–Schwarz and Legendre norms. The two evaluation representers in degree <k have Gram diagonal k²/2 and off-diagonal (−1)^(k−1) k/2 by the normalized endpoint sums. Its least eigenvalue is k(k−1)/2. Subtract from A the linear combination of representers with coefficients given by the inverse Gram matrix times its endpoint values. The squared correction norm is at most 4(1+2B)²/[k(k−1)]. The corrected polynomial belongs to S_k and the unconstrained tail was already O(1/k) by C. Best approximation now gives the same order for S_k.

Use these two estimated masks in D with unchanged signal estimates. E still applies even to arbitrary pilots. This proves the matching order with fixed pilot duration, fixed aperture, and charged calibration. Gate complexity still grows and no hardware response bound is implied.
