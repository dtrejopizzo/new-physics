# Separation at fixed per-copy bandwidth
## Record check
[Design](DESIGN.md), [screen](bibliography/), [DL](../phase-2345-diffuse-lock/LAW.md), [FC](../phase-2343-finite-comparison/LAW.md), [RL](../phase-2344-random-lock/LAW.md), [OA](../phase-2339-occupied-aperture/LAW.md). Local record including context and routes searched for thermal cancellation and ellipsoid priors. Unlike [1636](../phase-1636-raw-stream/), use the charge of the complete six-station harmonic. Ellipsoid scaling, charge decomposition and bounds are post-design.

## FB2346A · CONDITIONAL · Claims compared
Fix W≥10^6 once, including as N≥100000 slots increases. Keep DL's complex one-draw supports, FC's five-dimensional ball, thermal complement independent of the reserved band, SS independent settings and FC's additional complete survival independent of the ideal outcomes for each probe. Keep RL's seven transitions costing 5600 slots. W, the aperture and the probe functions are known. The comparison fixes per-copy spectral support, not total consumed energy.

## FB2346B · PROVED · Exact surrogate normalization
Use DL's V, B and U, and write T=(V*BV)^(1/2), n₀=||BF|| with F=V e₀. The real symmetric T has spectrum in [.9999,1] by DL2345B. Put L=n₀ T^(−1). All singular values of L lie in [.999,1.001]. Draw η uniformly on the sphere of radius ρ=.0399(100000/N)^(1/4), and use θ=Lη. This prior is independent of the support draw and satisfies ||θ||≤.04. Write h=θ·φ and c=√(1−ρ²). The unit surrogate
    q(η)=B(cF+iVθ)/n₀=c p_1+iUη
has exactly unit norm because both components before multiplication by i are real after demodulation, and BVθ=n₀Uη. Unlike the earlier spherical comparison the physical constant component is exact.

For nonzero vectors x,y, squared distance equals the squared difference of lengths plus the product of lengths times squared distance of directions. Thus with p_z the normalized physical upper orbital,
    e(η)=||p_z−q(η)|| ≤ .51 ||h²−ρ²||₂.
Indeed both unnormalized lengths are ≥.9999 by PB2337B and the difference of the two square roots has denominator ≥√(1−.12²)+√(1−.04²). There is no additive bandwidth error.

## FB2346C · PROVED · Lottery floor
For each realized support choose DL's real unit kernel vector v for U and reflect η to η'=η−2tv, t=η·v. The accessible projections of q coincide. DL2345C's residual alignment therefore bounds squared purification distance by e(η)²+e(η')². The scalar target obtained by projecting the imaginary phasor onto the normalized cosine vector Lv/||Lv|| now has half-separation |t| ||Lv||. Its pair midpoint need not be zero; subtract that common midpoint for the two-point bound. With E_* weighted by 5t²/ρ², DL2345D gives conditional prior risk at least
    .999² (ρ²/5) (1−E_* e²)_+^(2N).
To check the moment, replace φ by Lᵀφ in the Gaussian identity there. Then K_L≤1.001²K and ∫ψ_L²≤1.001², so E_*∫h⁴≤3·1.001⁴ρ⁴. Also ∫h²≥.999²ρ² for each draw. Consequently
    E_* e² ≤ .51²(3·1.001⁴−2·.999²+1)ρ⁴ ≤ .53ρ⁴.
Bernoulli's inequality gives a worst risk above .00023√(100000/N), uniformly over all lotteries after integration. This uses no asymptotic approximation to T.

## FB2346D · PROVED · Which background moment matters
Let a_{j0},a_{j1} annihilate the selected lower and upper modes and denote their components outside the reserved band by c_{j0},c_{j1}. Before additional loss, averaging the fair independent settings gives
    E R = 2 ⟨∏_{j=1}^6 a_{j0}† a_{j1}⟩
because the measured number differences satisfy X+iY=2a₀†a₁ on the entire two-mode Fock space, including empty and double occupations. Expand every field into band and complement. In the band, diagonal branch expectations vanish for every nonempty subset of fields: each selected field changes a distinct rail charge. Between branches, changing the six occupied rails into their alternatives requires all twelve fields. Hence for the independent even source and complement, after additional survival,
    E R = w [v d^11 b + 2 ⟨∏ c_{j0}† c_{j1}⟩_out],
with FC's real d and complex b. No Wick factorization is used. Independent rail phase symmetry kills the second term, as does invariance under any rail rotation that multiplies the entire product by a nontrivial phase. The OA thermal complement satisfies this exactly. This is not a cancellation of count variance or the coincidence penalty.

Total charge conservation alone fails. Each selected compact-window mode has nonzero complement projection: its Fourier transform is entire by compact support and cannot vanish on an open frequency interval unless identically zero. Normalize the twelve projections on their distinct rails. A balanced coherent superposition of the two six-particle Slater branches on these projected modes has fixed total number and a product expectation of modulus half the product of the twelve discarded norms. This is nonzero. Such a background violates OA's thermal assumptions. Even this term cancels by differencing means under a controlled source coherence sign reversal if both background and w stay fixed, a separate two-setting contract.

## FB2346E · PROVED · Physical direction map
For each of FC's eight rows g let G=Vg, and define
    m_g(θ)=〈BPG,Fz〉.
Its direction equals that of b since the physical normalizations are positive. By FC and the derivative tail bound, ||BPG−G||≤.001+40/W≤.00104. Demodulated BPG is real. Thus Re m_g≥.59, |Im m_g|≤.041 and |m_g|≤.61: use |Re〈G,Fz〉−.6|≤.0048 and |Im〈G,Fz〉|≤.04. The imaginary map is exactly linear, with each row differing from g by at most .00104 in Euclidean norm by Bessel. Its least singular value is ≥√1.28−√8·.00104. The real component per row has Lipschitz constant ≤.122 since ||BPG||≤1 and |h|≤.12. Applying the determinant argument of DL2345E, the Euclidean distance between the eight unit directions is at least
    [.59(√1.28−√8·.00104)−.041·.122√8]/.61²
times the coefficient distance, a factor above 1.7. This compares actual directions, not perturbed data against an ideal inverse.

## FB2346F · PROVED · Fixed-band verdict
Use n=floor((N−5600)/8) independent copies per row. By D the exact physical directions are those of E R and the mean moduli exceed .17 by FC. Normalizing empirical complex means (one at zero) gives summed expected squared directional error ≤128/(.17² n) by the second moment bound four and normalization against the true mean. Fit the physical direction map by minimum Euclidean discrepancy on the compact ball. A measurable minimizer exists here by choosing one fit per possible finite sign table. The triangle inequality and E yield worst phasor risk at most
    4·128/[1.7²(1−.12²)·.17² n].
This is O(1/N) with no thermal or spectral error floor. The raw exclusion test still uses RL's separate proof of small thermal contamination in counts. Its sample size is at least 94400. The asymptotic switched-to-optimal-lottery risk ratio tends to zero at fixed W. At N=100000 the tighter RL estimator bound .001 still overlaps C's lower bound .00023. No finite advantage against all lotteries follows. The measurement uses calibrated known functions, not an independently certified physical inverse algorithm.

## FB2346G · NUMERICAL · Scope
[Checks](checks/control.py) verify rational bounds. No independent priority or device verification. The family is finite-parameter and the physical source preparation remains assumed.
