# A common two-dimensional input for every passive frame
## Record check
[Screen](bibliography/), [2772](../phase-2772-thermal-retention/LAW.md), [2773](../phase-2773-coherence-price/LAW.md), [2774](../phase-2774-fisher-planes/LAW.md). Reopen 2774-7 without imposing conjugate reflection on the receiver. Separate the bound on the entire experiment from an approximation of the two-plane optimum.

## VE2775A · CONDITIONAL · Scope
Use CO2773A–C at the midpoint. Let A be the window sea, B the two columns QLf_j/√d for the incident cosine basis with common endpoint normalization d. Thus u_±=B(1,±i)ᵀ/√2. At each copy the receiver selects any fixed finite complex orthonormal frame G in the window and obtains the modes after uniform η=.8 vacuum attenuation. It may subsequently process these modes arbitrarily. Common independent off trials and preparation bias as in CO2773C. No undamped access to other modes or the preparation environment.

## VE2775B · PROVED · Channel simulation
Write P=I−ηA≥.2I, U=√η P^(−1/2)B and H=U*U. On the span of the columns of U use the vacuum plus a single unnormalized particle U(1,±i)ᵀ/√2 with complementary vacuum probability. This is a rank-one covariance quasifree state: in an adapted basis just one mode can be occupied. The vector norm is at most one by positivity of the original vacancy P−ηu_±u_±*. Add independent vacuum on the orthogonal complement. The map taking the two independent input fields to the selected outputs has row

    [ G* P^(1/2), G* (ηA)^(1/2) ].

It is coisometric. Fill the second input completely. The computed output covariance is η G*(A+u_±u_±*)G. The output is quasifree by multilinearity of the determinant rule under isometric substitution. Only finitely many input test vectors are needed for each frame, so this is an ordinary finite CAR channel after restricting to their joint span with the columns of U. Linearity gives the entire continuous mixture, including its non-Wick midpoint. This construction is for a converse, not a proposed source.

## VE2775C · PROVED · Information ceiling
H is real by conjugate reflection. In a real orthonormal basis of the input span the one-particle block at zero has trace tr H/2 and derivative ±√det(H) Y/2 by the two-dimensional alternating form. The vacuum derivative vanishes. Anticommuting Y with a real symmetric matrix gives its trace times Y. Hence the input symmetric logarithmic derivative is ±2√det(H) Y/tr H in that block, zero elsewhere. The rank-deficient case has zero derivative. By CO2773B and the simulation,

    I(G) ≤ J(H) = 2 det H / tr H.

This also bounds joint measurements on independent copies by the product-score argument. Under the paid contract choose the nuisance submodel dz/dx=−1/2, with fixed bath. The total bound becomes 22500 d J(H), including adaptive frame choices simulated downstream of the same input. For positive matrices J is monotone in Loewner order since it equals 2/tr(H⁻¹), extended continuously to the boundary.

## VE2775D · NUMERICAL · Sharp and thermal bounds
At zero temperature H=B*(1.25−A)⁻¹B. The [interval replay](checks/control.py) uses Paper 02's polynomial moment calculation with c=1.25 and sign −1, retaining the raw columns. The 004 Taylor padding and log interval are carried over. The [output](experiments/control.txt) gives J below .306353 and ||H||<.81 by row sums. For θ≤1/75, TR2772B gives ||Bθ−B₀||≤√2 s from the two endpoint vectors by unitary column change. Since ||B₀||≤1, the resolvent identity with both inverse norms ≤5 gives

    ||Hθ−H₀|| ≤ 16 b + 4(2+2s)2s < .016.

Thus J(Hθ)≤J(H₀+.016I)<.328120. Relative to the ideal thermal signal information above .17731 from CO2773E this is less than 1.851. The ratio compares the same local calibration contract. It does not imply attainability.

## VE2775E · PROVED · Tighter bound for two modes
For any common output measurement the midpoint information functional of its endpoint laws is Σ(P−Q)²/[2(P+Q)]. Its variation is at most three times the sum of endpoint total variations by CO2773D. This holds for continuous outcomes by integration against a common dominating measure. TR2772C therefore changes every two-mode information by at most 6η(b+2s). Optimize at each temperature, using the same frame and measurement at zero temperature for comparison. The resulting bound is below .311 through θ=1/75, less than 1.755 times the signal benchmark. It applies to optimal one-copy measurements and thus to fixed-frame product quantum information by the spectral measurement of the symmetric logarithmic derivative (diagonalize ρ and solve L_ij=2ρ'_ij/(ρ_i+ρ_j), zero on the common kernel). The derivative vanishes on that kernel by two-sided positivity. The wider D bound suffices for arbitrary collective adaptive access.

## VE2775F · PROVED · Convergent sharp two-plane reduction
At zero temperature partition the uniform spectral interval of A into m bins of width 1/m. In each bin keep the two restricted signal columns and two orthogonal spectators perpendicular to both. This gives a space of dimension at most 4m. For any complex frame of two vectors, preserve its signal projections in each bin and realize the remaining two-column Gram exactly in the two spectators by a square root. The resulting frame is isometric and preserves B overlaps. Replacing A by the bin midpoints preserves its compression as well. Returning to A on both frames changes the two compressed seas relative to one another by at most 1/m in operator norm. Thus the finite-space supremum with the actual compressed sea lies below the true supremum and within 6η/m of it by E. No near-zero probability needs inversion.

For an explicit finite model, the two restricted spectral signal functions are independent on each open bin: their expansions in the Paper 02 polynomials converge analytically on compact log-coordinate sets by the generating function on a circle of radius 1/2 and factorial input tails. A vanishing combination would extend to the line. Spectators can be chosen by orthogonalizing the first independent polynomials against these columns in each bin (density ensures termination). Gram and first spectral moments are computable to arbitrary accuracy by polynomial truncation in the unitary transform and integration on compact subintervals, with log-power endpoint tails bounded by integrating powers against exponential decay. Specifically z=log(λ/(1−λ)) gives dλ/dz≤exp(−|z|). On this finite space round the real and imaginary frame coordinates on a lattice of mesh h and polar normalize all full-rank results. Some rounded frame is within 4√m h in Hilbert–Schmidt norm of any given frame before normalization. For that bound below one the polar correction costs at most the same by nearest-isometry projection. The resulting operator distance ≤8√m h changes information by at most 96η√m h by telescoping and E. A measurement net can likewise be confined to a two-by-two unitary on the one-particle sector, since states and derivatives preserve number. Its continuity bound is the same frame estimate applied to a basis change. This establishes convergence without claiming computational efficiency.

## VE2775G · OPEN · Remaining gap
The lower construction and the global upper bound remain far apart. The finite net is not an evaluated maximum. Next seek a sharper continuous upper bound by retaining the distinguishability lost to the filled port. The source-specific ceiling here does not settle the universal IV alternative.
