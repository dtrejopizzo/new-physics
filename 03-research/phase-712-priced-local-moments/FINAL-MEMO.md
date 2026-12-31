# CLOSED · A sharp separation threshold and quartic shot cost

## Record check

[711-1](../phase-711-moment-order/FINAL-MEMO.md) reopens because every decoder now factors through a priced finite bank. [642](../phase-642-gapless-window-leakage/FINAL-MEMO.md) studies gapless access. The route search on capture probability and rank-one updates includes finite aperture determinants. [Search limits](bibliography/README.md). The Pauli partners, phase cycling and comparison to an empty lead were selected during analysis. No priority claim.

## PLM1 · PROVED · Separation threshold

Fix m≥1. On I=(0,T) select exactly m orthonormal complex envelopes u_j in H¹₀(I), extended by zero. Charge B≥Σ||u'_j||² in squared angular frequency relative to a fixed Fermi edge. This is a total second spectral moment by Plancherel. It includes carrier cost. There is no free frequency translation before capture. After capture allow the controls of MOM1 or MOM2 with k≥1 and r≥0, including vacuum auxiliaries. Change banks between independent shots. Set

    B₀ = Σ_{j=1}^m (πj/T)²,    D = min(m,k+r).

Below B₀ no bank exists. At equality only the first m Dirichlet sine modes as a subspace are available. Above B₀ the exact fibres are those of local moments through order D that fit a bank, as specified below. Equality restricts these moments to that single subspace.

Indeed in the sine basis the cost is Σ λ_j p_j with strictly increasing λ_j=(πj/T)² and projection diagonals in [0,1] summing to m. Moving weight above m strictly increases cost over filling the first m slots. Inside a bank the proof of 711 applies using spare vacuum directions, and CAR truncates the degree at 2m. Conversely take any orthonormal m-frame of smooth finite sine sums. It lies with the ground frame in some finite complex dimension. A unitary carries one to the other and has a skew Hermitian logarithm by diagonalization. Along the exponential path from identity the cost stays feasible near zero by strict slack. Each difference of moments in moving frame coordinates is real analytic in the path parameter by finite multilinearity. If invisible it vanishes near zero and hence at the endpoint. Finite sine sums are dense and orthonormal frames can be approximated by projection and Gram–Schmidt. For Majorana words involving more than m complex directions, use the following qualification.

**Paired controls.** An alternating real form of degree 2d need not be tested on arbitrary 2d-tuples by a single d-dimensional complex bank. In particular its pure creation component of degree 2d vanishes on every bank with m<2d. The precise paired statement above uses only moments fitting a bank. Explicitly retain normal words with p creations and q annihilations, p+q even, p+q≤2(k+r), max(p,q)≤m. All others with max(p,q)>m vanish after restriction by alternation. For sufficiency of these tests let l=max(p,q). Substitute arbitrary l complex vectors for bank slots, using the first p for creations and first q for annihilations. They fit in a bank even if dependent. The resulting polynomial in coordinates and conjugates vanishes identically for invisible differences. Independent extraction of holomorphic and antiholomorphic coefficients as in MOM2 recovers arbitrary separate lists. This proves the precise statement. Passive controls retain only p=q≤D. For instance vacuum and a 2m-particle determinant in equal coherent superposition with opposite signs give identical m-bank records even with pairing controls, since changing particle number by 2m requires at least 2m annihilations or creations. This obstruction matters even when the decoder has enough gates.

## PLM2 · PROVED · Calibrated phase risk on one occupied continuum channel

Fix B>B₀ and m,T. Use Fourier convention −iωt. Choose normalized real even f,g on the line with smooth real even disjoint compact Fourier supports within [−W,W], for example even bumps in separate radial bands. Write f_L,g_L for modulation by exp(iLt), L>W. Fill negative frequencies and add one electron in the two-dimensional density

    R_z = [[1,z],[conj(z),1]]/2,    |z|≤1

in this ordered modulated basis. This is a mixture of filled Slater states with one positive energy orbital, defined locally by the corresponding mixture of determinant correlations. Imaginary z gives identical time and energy excess densities for the whole diameter, including the two pure endpoints. In time the cross term uses real f g, in frequency it vanishes by disjointness. The carrier and templates are known. For N independent preparations counting also matched source-off shots, classical adaptation between banks and arbitrary measurements within each captured bank, the optimal worst-case mean squared complex error satisfies

    risk ≍ min(1,L⁴/N)   as L grows, uniformly in N≥1.

Constants depend on the fixed templates and apparatus, with time units fixed. The upper construction uses one counter. The lower bound even allows collective measurements on preselected product banks. No coherent reuse of the incoming lead between shots is assumed.

### Lower bound

The negative-frequency projector compressed to any feasible bank has spectrum uniformly in [δ,1−δ] for some δ>0. Indeed each unit combination has derivative norm ≤√B by Cauchy–Schwarz. This unit ball with the norm-one constraint is compact in L² by the uniform sine tail bound B/λ_{j+1} after j terms and lower semicontinuity. Neither half-line Fourier weight can vanish for a nonzero time-limited function since its transform is entire. Compactness gives the uniform gap. Diagonalizing the compressed covariance makes the sea density a product of Bernoulli factors by Wick determinants, so its least eigenvalue is at least δ^m.

For any unit bank mode u, each overlap with f_L or g_L is bounded by C/L by integrating by parts once, with C bounded by √B times the template L² norm plus its derivative norm. Boundary terms vanish. Thus a pure added orbital changes compressed covariance entries by O(L⁻²). In fixed dimension every density entry is a finite linear combination of normal moments (use the vacuum projector product of empty occupations), hence a polynomial in covariance entries for a Slater input. Uniform boundedness of the polynomial derivatives on the compact contraction set gives density change O(L⁻²) in Hilbert–Schmidt norm. Affinity in z and testing the two coordinate diameters then give

    ||ρ_z−ρ_w||₂ ≤ C' |z−w| L⁻²,    ρ_w ≥ δ^m I/2

for large L. For positive densities A,B with eigenpairs (a_i,x_i),(b_j,y_j), sum a_i log(a_i/b_j) with weights |〈x_i,y_j〉|². Using log t≤t−1 and equal traces bounds relative entropy by Σ weights (a_i−b_j)²/b_j ≤ ||A−B||₂²/min b_j. Data processing and the conditional KL chain rule therefore bound transcript divergence by C'' N |z−w|²/L⁴, including adaptive settings and identical blank controls. For fixed banks use product additivity before collective measurement. Take opposite imaginary parameters of modulus c min(1,L²/√N), with c small enough for total variation ≤1/2 by Pinsker. Nearest-point testing has average error at least 1/4 and on error squared loss at least the squared modulus. This proves the lower bound even with known sea.

### Upper bound

Let e be the first sine mode. Choose two smooth compactly supported complex functions h in I whose pairs (〈h,f〉,〈h,g〉) are (1,1) and (1,i). The two linear functionals are independent since any dependence on I extends by analyticity to the line, contradicting orthogonality. Test functions are dense. Project exp(iLt)h off the first m sine modes to obtain v. Projection coefficients decay faster than any inverse power by repeated integration by parts on compactly supported smooth products. Replace e in the ground bank by

    u± = (e ± a v/L)/sqrt(1+a²||v||²/L²)

for fixed sufficiently small a>0. The derivative cross term is zero by the sine eigenvalue equation and orthogonality. Since ||v'||≤L||h||+||h'|| (projection deletes sine energy), both banks fit the strict slack for large L.

For each bank estimate the occupation excess by subtracting independent blank means. Multiply by the known squared denominator and average both signs. Subtract the independently blank-corrected ground excess. The resulting mean is exactly a²/L² times the excess quadratic form on v. Multiply by L²/a² and subtract the known diagonal contribution. The two real linear rows on z converge to Re z and Im z respectively since the overlap pairs converge to the prescribed values and the cross term is Re(z b₁ conjugate(b₂)). Use the actual finite-L rows for inversion. Their least singular value exceeds 1/2 for sufficiently large L. Equal allocation over five settings with on and off shots gives variance O(L⁴/N) by bounded Bernoulli variance and independence, rounding down when N≥20. Projection onto the disk cannot increase error. Use zero when the rate exceeds one or samples are insufficient. A fixed known nonzero uniform efficiency only rescales the excess and constants.

## PLM3 · NO-GO · Transferring this lower bound to vacuum

With empty background the very same occupation probabilities are O(L⁻²) uniformly by the overlap estimate. Their variances are then O(L⁻²), so the upper construction costs only O(L²) shots at fixed accuracy. The sea changes the noise floor even though subtraction removes its mean. The quartic law depends on fixed m, fixed B, independent stationary blanks and a filled sharp edge. Growing bank size, carrier tracking, correlated blanks and unknown template drift require separate analysis. This is an RMS capture constraint, not an implemented coupler or a universal thermodynamic ceiling.

## Next dependency

Price a physical capture map and bound finite constants at a fixed carrier against matched alternatives. Determine whether the full-rank noise floor survives when the bank dimension grows with bandwidth.
