# CLOSED · A matrix frontier for distinguishable phase differences

## Record check

[882](../phase-882-three-rail-variational/FINAL-MEMO.md) MRTC3 matches two skew directions by reflection. Here replace that symmetry by independent transition characters and allow arbitrary diagonal regression. The full multiphase experiment is different from estimating one phase on equally spaced rails. [881](../phase-881-two-rail-transition/FINAL-MEMO.md) supplies the energy-fiber construction. [Search limits](bibliography/), [algebra check](checks/frontier.py), [receipt](experiments/frontier.txt). No priority assertion.

## MPVF1 · PROVED · Exact asymptotic moment region

Fix finite D≥2, positive rail populations r_j summing to one and thresholds λ_j in common energy units. Use N independently phased signals of amplitudes √r_j exp(i m_j·θ), where θ is uniform on a fixed torus and the m_j are distinct integer vectors. The oriented differences m_k−m_j for k≠j must be pairwise distinct. This holds for all relative phases (m_0=0 with the rest coordinate vectors), even at equally spaced energies. It also holds for single-parameter encodings by distinct-gap integer marks, for example 0,1,3,7. The energy thresholds enter independently of the phase encoding. Use the ideal product kinetic packets of 881 with bounded compact positive-band energy density, mean μ and variance v>0. Allow deferred total-energy-invariant POVMs, known synchronized kinetic preparation and no external asymmetric resource.

Let e_i be the reported minus actual phase vector. Require TV from the product of the actual error marginals to tend to zero. Set R_jj=r_j and R_jk for j≠k to the limiting copy average of the actual mean of cos((m_k−m_j)·e_i). The conditional phase visibility normalized to its amplitude scale is R_jk/√(r_j r_k).

The exact closed attainable region is real symmetric R≥0 with the prescribed diagonal and the following inequality for every real skew matrix K:

    b(K)² / v + sum_j d_j(K)² / r_j ≤ tr(R K Kᵀ),
    b(K) = sum_(j<k) (λ_k−λ_j) K_jk R_jk,
    d_j(K) = (K R)_jj.

This is a finite semidefinite test: in a basis of skew matrices use Q for the matrix of the right-hand quadratic form, B for the column of b coefficients and A for the linear map to d. Require the block matrix with rows [Q,Aᵀ,B], [A,diag(r),0], [Bᵀ,0,v] to be positive semidefinite by completing squares. All entries are affine in R. Every feasible point can be approached with identical marginals across ports. This concerns real Fourier moments, not the entire complex error law or arbitrary detector dynamics.

## MPVF2 · PROVED · Converse by diagonal regression

The TRKT2 construction applies with multidimensional Haar averaging: different strings have different character vectors across the N independent inputs. Replace the Hamming weight by the sum of their λ values and the input probabilities by products of r. Thus the virtual state has product charge diagonal and, jointly with the classical total energy E, the latter equals total rail energy plus independent kinetic sum in the diagonal law. On one site the canonical POVM has density F_jk(e)=exp(i(m_k−m_j)·e); write T(f)=∫f F. Distinct differences imply that each off-diagonal real part is exactly one cosine moment. The real part of the average marginal state is positive on real vectors and converges to R.

Fix K. Choose a real sine polynomial f with T(f)=Y=iK, by taking coefficients 2K_jk at frequencies m_k−m_j for j<k. Put B₀=T(f²)−Y²≥0 by Fourier compression. Every Hermitian matrix is a diagonal plus T(g) for a bounded real trigonometric polynomial g, by the distinct differences. Hence the average over sites of B₀ concentrates in the virtual state. Indeed the diagonal part has product statistics. For T(g) its average variance is bounded by that of the observed average of g, since distinct-site moments agree and T(g²)≥T(g)². The latter variance vanishes by boundedness and TV convergence. This argument does not require a product virtual state.

For completeness, center Y at its individual marginal means and sum divided by √N to obtain Y_N. Along a subsequence with converging averaged mean squares, the corresponding centered classical fluctuation has Gaussian characteristic limit by uniform bounded Taylor expansion under the product marginals and TV convergence. At fixed t the local characteristic effect factors as the centered unitary times exp(−t² B₀/(2N)) up to O_t(N^−3/2) in norm. Both factors and the exact compression are contractions. Telescoping and concentration of the average B₀ remove the second factor as a scalar in expectation, as in MRTC2. Thus E exp(itY_N) tends to exp(−t²V/2) with V the limiting averaged local quantum variance, at most tr(R K Kᵀ).

For any real list h and real c use the centered observable

    A_N = [sum_i (h(J_i)−r·h) + c(E−sum_i λ(J_i)−Nμ)]/√N,

where J denotes the rail index. Its variance is Var_r(h)+c²v. The expectation of its commutator with Y_N has modulus tending to 2|h·d+c b| (expanding each unordered pair). The commutator itself is an average of bounded single-site operators, commuting with Y_N up to O(N^−1/2) in norm. As in TRKT3, differentiate the exponential, divide the expected commutator with exp(itY_N) by t, and replace the final exponential by identity at cost at most a fixed norm times √(2−2 Re E exp(itY_N)). Centered Cauchy–Schwarz bounds the undivided commutator by twice the standard deviation of A_N times √(1−|E exp(itY_N)|²). Taking N to infinity before t to zero gives

    (h·d+c b)² ≤ (Var_r(h)+c²v) tr(R K Kᵀ).

Since sum d_j=0, maximizing with h_j=d_j/r_j and c=b/v proves MPVF1, including the zero-functional case.

## MPVF3 · PROVED · Attainment

Mix R with an arbitrarily small positive fraction of diag(r). This makes R positive definite and the inequality strict for nonzero K by convexity and positivity of the diagonal contribution. Use the mixed R below. Let u_j be real independent Gram vectors with Gram R. For each K form the tuple of vectors obtained by projecting sum_k K_jk u_k perpendicular to u_j. Its squared norm is exactly tr(R K Kᵀ)−sum d_j²/r_j. The tuple map is injective by independence and the zero diagonal of K. Therefore the functional sending this tuple to b(K) has squared norm strictly below v by compactness. Its representing tuple e_j satisfies e_j perpendicular to u_j and sum ‖e_j‖²<v. Testing elementary skew matrices gives

    ⟨e_j,u_k⟩−⟨u_j,e_k⟩=(λ_k−λ_j)R_jk.

Consequently H u_j=λ_j u_j+e_j defines a symmetric operator on their finite real span.

Diagonalize H and keep signed amplitudes u_j/√r_j. Attach a common auxiliary uniform density of mean μ and variance v−sum ‖e_j‖². Conditional virtual energy has mean μ+λ_j and variance v_j=‖e_j‖²/r_j plus that common variance. Thus sum r_j v_j=v. Auxiliary energies define only comparison vectors, and are never supplied to the apparatus.

For each rail string resolve the virtual product vector by its total auxiliary energy and normalize the directions in each fiber. Use their Gram matrix multiplied on both sides by the square roots of the physical string and energy densities. This positive seed has exactly the physical diagonal. Conjugating its normalized version by the report characters gives the invariant POVM of TRKT2. For missing virtual directions use arbitrary unit vectors. With the virtual diagonal in place of the physical diagonal the integrated seed is R to tensor power N.

The squared distance of these purifications is the mean squared root-density distance of the two energy sums. The MRTC4 proof applies with D fixed: conditional variances stay bounded above and away from zero; a common continuous uniform factor controls Fourier tails; the root-density Gaussian approximation costs O(1/N) squared uniformly by [880](../phase-880-kinetic-clock-conversion/FINAL-MEMO.md) KCCV2. The variance per site of the conditional sum differs from v with mean squared deviation Var_r(v_j)/N. The Gaussian affinity formula then costs another O(1/N) on average. The joint vector error is O(N^−1/2).

Symmetrize the seed over sites. A site-averaged norm-one test has variance at most 1/N in the ideal product, so centering and expanding the vector error gives marginal trace error O(1/N). The ideal angular density is at least D times the least eigenvalue of R, while the local POVM density has norm D. Thus squared root-density errors per marginal are O(N^−2). Tensorization and joint trace contraction give O(N^−1/2) TV to the product of actual marginals. Taking mixing fractions to zero along increasing thresholds proves all boundary points as limits. No rate uniform in D or in the mixing fraction is asserted.

## MPVF4 · PROVED · Uniform populations and equal pair visibilities

For r_j=1/D and R=[(1−t)I+t11ᵀ]/D, 0≤t<1, the common cosine moment is t/D. Let σ² be the uniform variance of the thresholds. The exact minimum kinetic variance for these moments is

    v_min = σ² t² / [(1−t)(t+2/D)].

Indeed for y=K1 the projected quadratic form is (1−t)(‖K‖_F²+t‖y‖²)/D and b=−t λ·y/D. Since sum y=0, the minimum squared Frobenius norm at fixed y is 2‖y‖²/D, attained by (y1ᵀ−1yᵀ)/D, orthogonal to the zero-row-sum kernel. Cauchy–Schwarz is tight for centered λ proportional to y when σ>0. The t=0 or σ=0 cost is zero as an infimum. For four equally spaced levels 0,1,2,3 in the full relative-phase experiment and t=1/5, the cost is 5/56. The check verifies the maximizing direction against every skew basis vector for D=2 through 10. Large costs need not be feasible with a fixed narrow packet band.

## MPVF5 · NO-GO · Blindly identifying scalar harmonics with individual entries

On four equally spaced scalar phase marks 0,1,2,3, the diagonal state I/4 and the matrix obtained by adding real symmetric entries R₀₁=ε and R₁₂=−ε have identical uniform angle densities because the first harmonic cancels. For 0<ε<1/8 the latter is positive by strict diagonal dominance. For thresholds equal to the marks and K₀₁=−K₁₀=1 alone, it requires v≥2ε² from the weaker bound b²≤v tr(R K Kᵀ) in the full relative-phase problem. Yet the common scalar law is achieved by a random angle without a clock. Thus one cannot apply the resolved-entry converse to an arbitrarily chosen lift of scalar moments. This does not rule out optimizing over lifts.

## OPEN

Determine the attainable region in the repeated-gap scalar problem. Price coherent preparation and finite resolution in the collective measurement. No priority or hardware claim is made. All four gates remain open.
