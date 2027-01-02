# The aperture price of four equal transmissions
## Record check
[Design](DESIGN.md), [screen](bibliography/), [loss record](../phase-2964-drain-access/LAW.md), [equalization](../phase-2763-shared-tangents/LAW.md). Reopen 2964-7. The fourth concentration eigenvalue, rather than a one-pulse optimum, controls this contract.

## AC2965A · CONDITIONAL · Units and controls
One spin-resolved chiral line, four freely designed orthonormal incident packets in a common positive frequency interval of full width B Hz, one aperture of full length T seconds. Use Fourier phase exp(2πift). Assume flat propagation or known compensated spectral phase. Optimize the common intensity u of four orthogonal output modes supported in the aperture with overlap matrix √u I after known passive rotations. Hidden components see vacuum as in DA2964. Keep the three-branch bath in those incident modes and no extra filled modes. This is a signal bandwidth cost. It places no bound on the slew of a physical mode sorter. Independent parallel lines, translated copies of a fixed envelope and unequal transmissions are different constraints.

## AC2965B · PROVED · Sharp equalized transmission
On the incident band let K be restriction in time followed by its adjoint, so the quadratic form is captured energy. Demodulation and centering remove the carrier and time origin. Put W=BT. In scaled frequency coordinates x∈[−1,1] with measure dx/2 the kernel is

    K_W(x,y)=W sinc(πW(x−y)/2),   sinc z=sin(z)/z.

This follows by integrating the Fourier phase over the aperture. The compact positive contraction has eigenvalues λ₁≥λ₂≥…>0: zero energy on an interval forces the entire Fourier integral of a compactly supported spectrum to vanish identically. The same argument outside the aperture excludes eigenvalue one.

Every unit vector of a feasible incident four-plane must transmit at least u into the aperture. Intersect with the orthogonal complement of the first three eigenvectors to see u≤λ₄. Conversely take the first four eigenvectors. Their restrictions normalized by √λ_j are orthonormal. Multiply each normalized restriction by √(u/λ_j) and add an orthogonal aperture mode with coefficient √(1−u/λ_j), choosing four such modes orthogonal to the restriction span. This realizes the required overlaps for u≤λ₄. For smooth compactly supported spectra inside the band and smooth interior capture controls the supremum persists: approximate the incident plane and orthonormalize, preserving strict slack by norm continuity. For the aperture choose a finite span of smooth interior approximants to the four restrictions plus four independent smooth directions. Its projected Gram still exceeds uI for sufficiently accurate approximation. Diagonalize that Gram and apply the same padding inside this span. Exact equality at the endpoint is not required for this smooth class.

## AC2965C · PROVED · Threshold
At fixed band, increasing T strictly increases the captured norm of every nonzero vector by analyticity. On the previous maximizing four-plane the increase has a positive minimum by compactness of its unit sphere. Thus λ₄ strictly increases. It is continuous by kernel norm continuity, tends to zero at W=0 and tends to one by testing any fixed four-plane as T grows. Trace W also gives W≥4u.

Use v=1/64, r=1/2, monitor efficiency h and retain the drain rails. By DA2964B the central directional information is at least v/2 precisely when

    M(u,h)=2vz−v−[.99−v+.005(1−u/2)] · (1−z) ≥ 0,
    z=u(1+h)/2.

M is strictly increasing in u and in h for positive u. For h=1 its unique root u₀ determines the sharp infimum W₀ by λ₄(W₀)=u₀. For h<1 a finite solution exists exactly when M(1,h)>0. The target concerns one local direction per attempt. The alarm alone gives only half of full-drain information at h=1 and r=1/2, so it cannot reach v/2 at any finite W.

## AC2965D · PROVED · Continuum enclosure
Use the cosine integral sinc(z)=∫₀¹ cos(sz)ds. For W≤6 the symmetric polynomial through total degree 70 has uniform error ≤6(6π)⁷²/73! by Taylor through degree 71 and integration. Replace π by the script's rational p. The Machin identity π=16 atan(1/5)−4 atan(1/239) follows by the double-angle formula twice (tan(4 atan(1/5))=120/119, subtraction gives tangent one in the first quadrant). Alternating remainders bound |π−p| below 10⁻¹⁹. Apply the Taylor bound at p and add 18·10⁻¹⁹ by differentiating the exact cosine integral in π. Rounding each expanded coefficient to the nearest multiple of 10⁻¹⁸ costs at most 71²·10⁻¹⁸/2 on the square. Since the measure is normalized the operator norm error is below 10⁻⁹ by Cauchy–Schwarz.

For coefficient matrix C in monomials 0 through 70, write the polynomial operator as V C V* with V sending coordinates to monomials. The Gram G=V*V has entries zero for odd i+j and 1/(i+j+1) otherwise. Conjugating onto an orthonormal basis gives G^(1/2) C G^(1/2), so the count above a positive threshold b is the positive inertia of C−bG⁻¹. The orthogonal complement gives only zeros. Split even and odd degrees. The replay inverts each Gram exactly and clears denominators with a checked positive scale. Fraction-free symmetric elimination uses the update (pivot times entry minus column times row) divided by the previous pivot, initially one. Inductively the active matrix is the ordinary Schur complement times the previous pivot. Hence each ordinary pivot has the sign of the current pivot divided by the previous one. All divisions and nonzero pivots are checked. The spectral threshold transfer follows by Rayleigh quotients on every subspace.

## AC2965E · NUMERICAL · Certificate
[Rational replay](checks/control.py), [output](experiments/control.txt). Preliminary midpoint quadrature with 128 nodes guided the choice of endpoints only. The initial exploratory inertia scan at 5,6,7 gave 3,4,5 positive directions near the required threshold. The final enclosure uses no sampled eigenvalues.

    .984501525611180 < u₀ < .984501525611181
    5.519 < W₀ < 5.521

At 5.519 only three polynomial eigenvalues exceed the lower u bracket minus 10⁻⁹. At 5.521 four exceed the upper bracket plus 10⁻⁹. Thus a 100 GHz full signal band requires more than 55.19 ps and 55.21 ps suffices in A with complete downstream access. This is an ideal design conversion, not a response-time specification.

## AC2965F · NO-GO · Imperfect monitoring
The exact sign test gives M(1,.968)<0<M(1,.970). Thus 96.8 percent efficiency cannot meet the specified target even with arbitrarily long windows, whereas 97 percent can with sufficient aperture. The bracket in E is for complete monitoring only. No generic chip performance follows.

## AC2965G · OPEN · Next dependency
The padding proof gives localized orthogonal capture functions with no explicit derivative budget. A finite-rate causal absorber must also leave unused norm for bounded coupling. Determine the combined frontier with that extra loss and a common time budget, avoiding double counting the same unavailable modes. Independent priority and experimental review remain open.
