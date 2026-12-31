# CLOSED · Local resolution and global instability

## Record check

[917](../phase-917-energy-counter-resolution/) varies all banks, [702](../phase-702-finite-mode-buffer/) fixes a band, [832](../phase-832-local-aperture/) prices spatial access. Here the same output subspace is retained on every copy. [Search](bibliography/). Priority pending.

## ATRX1 · PROVED · Local compression

Fix T,E>0. Take normal gauge invariant Fock inputs on L²(0,∞;dε) of mean total energy ≤E for the second quantization of multiplication by ε on its maximal domain. Fourier transform into time with kernel exp(−iεt/ℏ)/√(2πℏ), then restrict to I=(−T/2,T/2), giving contraction R. The output is the Fock state after discarding the complementary time interval (negative energy inputs empty). This is a vacuum loss model, not a filled sea. A k-dimensional output space P is fixed before seeing the state. Allow the exact reduced state there, equivalently all passive settings within P by 916. Measure reconstruction error for the entire aperture state in half trace norm. The infimum over P and reconstructions of worst error is Θ(k^(−1/2)) at fixed E,T.

For the upper bound choose polynomials of degrees <k. Let γ be the one-particle density, a positive contraction by CAR, defined by the two-point form even if total mean count is infinite. The output density is RγR*. For cutoff W and Q=1−P, split QR√γ into contributions from below and above W by inserting spectral projections before √γ. Their Hilbert-Schmidt norms are bounded respectively by

    √(WT/(2πℏ)) (WT/(2ℏ))^k/k!    and    √(E/W).

Indeed the first uses the exponential Taylor remainder on the real axis by integral remainder and best projection. The second uses contraction and the energy bound on expected count above W. Thus the squared sum bounds expected omitted count and hence the probability of any omitted particle. With W=ℏk/(eT) the first term is at most √(k/(2πe)) 2^(−k) by integrating log x to bound log k!. If a is the sum truncated at one, vacuum extension of the retained marginal has error ≤a+a² by the compression argument of 917. No bound on total particle number or Wick assumption was used.

For the lower bound take a fixed unit packet f supported inside (0,E/4) with c=||Rf||>0, for example a normalized constant on a subinterval. Put n=k+3. On each of n equal subintervals of I take the normalized first Dirichlet sine extended by zero. They span a space on which the derivative norm is πn/T times the norm by disjoint supports and vanishing boundary traces. Modulate by exp(−iMt/ℏ), M=4πℏn/T. For each unit modulated vector u, its energy Fourier coefficients have second moment about M equal to (πℏn/T)² by Plancherel applied to the weak derivative. Projection to [0,2M] thus discards norm at most 1/4. The resulting frequency space has dimension n and every unit vector g there satisfies ||Rg||≥3/4 by the triangle inequality before normalization.

Choose g orthogonal to f with Rg orthogonal to P and to Rf, at most k+2 linear conditions. Set p=min(1/2,E/(4M)). The unit one-electron states √(1−p) f ± √p g have identical P marginals. Their energies are ≤E/4+2Mp≤E by choosing the sign pair with relative phase making the energy cross term purely imaginary (rotate g once). In the full aperture their vacuum weights coincide and the one-particle difference has off-diagonal entries of magnitude 2√(p(1−p)) c ||Rg|| in the normalized output pair. Any common reconstruction incurs worst error at least √(p(1−p)) c ||Rg|| by triangle inequality. This proves the rate for a continuous state class. Varying P across trials is outside this lower bound.

## ATRX2 · PROVED · Source risk

Even unrestricted collective processing of any fixed finite N aperture copies has minimax expected source trace distance exactly one. This holds already for unknown pure one-electron states on a fixed compact band inside (0,E). Take any orthonormal sequence there. Restricted R is Hilbert-Schmidt by integrating its squared kernel, so arrival probabilities tend to zero. Choose m such states with arrival probabilities ≤δ/N. Each N-copy output is within δ of all vacuum in trace distance by the orthogonal vacuum decomposition. Consequently each expected bounded loss differs by at most δ from that using the same estimator on vacuum (integrate its level sets). For any vacuum-based estimate the average distance from the m source states is ≥1−1/m by testing each rank-one projector and summing. Send δ to zero and m to infinity. The trivial upper bound is one. This includes N=100000, counting all misses.

On that compact band exact one-electron aperture data nevertheless identify the source density. A band vector vanishing on I after transformation has an entire transform by the bounded frequency power series, hence vanishes everywhere by analytic uniqueness and Plancherel. Thus R* has dense range and RρR* determines every matrix element by continuity. The risk obstruction uses packets with arbitrarily poor arrival, not an exact phase ambiguity or a ceiling on a synchronized experiment. Next impose a calibrated arrival guarantee and test whether it alone restores source stability.

## ATRX3 · PROVED · Arrival-constrained limit (post-analysis extension)

On the compact band of ATRX2 let λ be the largest eigenvalue of K=R*R. It lies in (0,1) by compactness, nonzero kernel transform and impossibility of exact time support by analyticity. For pure one-electron inputs with arrival probability at least a, 0<a≤λ, the minimax expected trace distance for source estimation tends as N→∞ to

    √(1−a/λ).

For the upper bound use the compact self-adjoint eigenbasis in decreasing order with eigenvalues λ_j>0 tending to zero. If t is input weight on the leading d modes, a≤λt+λ_(d+1)(1−t). Take d large so λ_(d+1)<a. The normalized projection has trace error √(1−t). It can be estimated uniformly for fixed d: measure occupations of normalized output singular vectors and their pairwise real and imaginary superpositions on evenly divided independent copies. Differences recover real and imaginary entries after division by known nonzero singular factors. Each empirical probability has expected absolute error ≤1/(2√shots) by variance. Thus expected trace norm error of the unnormalized d-block tends uniformly to zero by summing entry errors. Fit the nearest positive block of trace between (a−λ_(d+1))/(λ−λ_(d+1)) and one in trace norm (compact, at most doubles error), then normalize, costing at most twice the inverse lower trace bound. One may use finite nets of vanishing mesh with fixed tie order for measurability. Take N to infinity first and then d to infinity. This is not a finite budget rate.

For necessity put q=1−a/λ. Superpose √(1−q) times the leading eigenvector v with √q times the jth eigenvector u_j for j>1. Each arrival is ≥a. Their aperture states converge in trace norm to a common state with vacuum mass 1−a and occupied block (1−q)|Rv⟩⟨Rv|, hence so do the N-copy laws for fixed N by telescoping. For any fixed source estimate σ, let t=⟨v,σv⟩. Its u_j diagonal tends to zero by summability and the corresponding cross entry tends to zero by positivity. Pinch onto span(v,u_j) and its complement (average with a sign flip). The limiting lower bound on distance is

    (√((1−t)²+4tq)+1−t)/2 ≥ √q,

by diagonalizing the two-dimensional difference of determinant −tq and squaring when the right side after rearrangement is positive. The complementary positive block contributes 1−t in trace norm. Apply Fatou under the common limiting outcome law, with bounded-loss transfer as above. This holds at every finite N. Thus even a high fixed arrival guarantee below the maximum leaves a uniform error floor. Next price timing localization or spectral regularity rather than a scalar arrival threshold.
