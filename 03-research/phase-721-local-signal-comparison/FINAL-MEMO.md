# CLOSED · Local signal simulation at equal capture probability

## Record check

[720-1](../phase-720-low-carrier-disk/FINAL-MEMO.md) asks about matched signal access. [719](../phase-719-finite-shot-obstruction/FINAL-MEMO.md) permits global qubit tests. [003](../phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md) concerns optimal binary sufficiency, a stronger question than simulating one receiver class. [Priority limits](bibliography/README.md). The quantitative angle, equal capture and Fisher comparisons followed inspection of the rational moments. [Check](checks/sea.py), [receipt](experiments/sea.txt). No priority claim.

## LSC1 · PROVED · Two local operator inequalities

On I=[0,1] let S be the complex span of the restricted LCD1 orbitals F,G, P its orthogonal projection and A the negative-frequency projector compressed to I by zero extension. Then

    P A P ≤ P/2,       ||P w||² ≤ (17/20)||w||² for every real w.

These are specific to the fixed templates. Here are the details of the certificate. Write x=t−3/5. Use unnormalized columns U,V given by integrating exp(iωx) over [2,8] and by the difference of integrals over [8,10] and [0,2], respectively. Thus U and −iV are positive multiples of F,G. For either column the Taylor coefficient of (ix)^k is the corresponding moment divided by k!, as in coeff in the check. Through degree 32 the uniform function and derivative errors are at most

    ε=6·6^33/33!,    ε'=60·6^32/32!,

by the real-variable integral Taylor remainder before spectral integration. Column bounds are 6 and 60.

In the U,V basis let H be the form of 2π(1/2−A). With inner product conjugate linear first, its kernel is i PV(1/(x−y)). Indeed weighting negative frequencies by exp(δω) gives the kernel 1/[2π(δ+i(x−y))] for the regularized projector. On the Fourier side convergence follows by dominated convergence. The real part is half the Poisson approximate identity (its mass outside any fixed neighborhood tends to zero), and the imaginary part converges after antisymmetrizing the numerator under x,y exchange. For the latter the divided difference is bounded by the derivative bounds, so dominated convergence applies. Replacing columns by their polynomials costs at most 6ε'+(60+ε')ε per entry by subtracting the two products one factor at a time and applying the same divided difference bound on the unit square.

For k>l the antisymmetric monomial difference divided by x−y equals the sum of x^(k−1−j)y^(l+j) for 0≤j<k−l. Integrating via exact power moments gives the first two tables in the receipt (real and imaginary parts in enclosing units of 1/10000). Including errors, H has diagonal entries above 81 and 15 and off-diagonal modulus below 13. Hence it is positive definite.

Now switch to U,−iV. Let D be the Hermitian Gram matrix and C the symmetric bilinear Gram matrix without conjugation. The next six rows of the receipt give entries with sign −1 for D and +1 for C. Each error is at most (12+ε)ε. The resulting bounds are

    D₁₁>27.8, D₂₂>8.67, |D₁₂|<2.74,
    |C₁₁|<3.4, |C₂₂|<4.5, |C₁₂|<1.6.

For any coefficients take their absolute values. The lower quadratic bound for 0.7D minus the upper one for the absolute bilinear form has diagonals 0.7·27.8−3.4 and 0.7·8.67−4.5 and off-diagonal −(0.7·2.74+1.6). Its determinant and diagonals are positive. Thus |∫v²|≤0.7 for unit v in S, so every phase rotation of v has real part of squared norm at most 0.85. Taking the supremum of |〈v,w〉| over unit v proves the real projection bound.

## LSC2 · PROVED · Receiver ordering and its operational limits

Keep the full LCD2 controls and allow other real commands under the same caps, with initial c(0)≤3·10⁻⁹. Write q=||w||² for the capture weight of the terminal kernel and λ=||Pw||². Since c(t)≤t+3·10⁻⁹, the integrated square is below 0.34 and q≤1−exp(−0.34)<0.30 by the cubic lower Taylor bound. The same comparison below applies whenever q≤0.30.

Give an ideal receiver access only to the two **windowed** modes, an empty ancillary port and the same capture weight q. For λ>0 it measures occupation of v=Pw/√λ with attenuation q. Let p_S be its ideal click probability. The dot probability p_D satisfies for all disk inputs, reference mixtures and blanks

    p_D = h p_S + β,    h=λ/q≤0.85,    β=q/2−〈Pw,A Pw〉.

Indeed the added electron covariance is supported on S after restriction, while reality of w gives background q/2. By LSC1, 0≤β≤q/2≤0.15≤1−h. For λ=0 use a constant Bernoulli output of mean q/2. Otherwise retain the signal bit with probability h and replace it with an independent bit of mean β/(1−h) on the remaining trials. The resulting law is exact and independent of z. Performing this randomization **before** the same readout noise also simulates the complete adaptive record by induction on common histories, with the dot control state tracked classically. This needs a programmable pre-readout bit or access to the ideal outcome. With known fixed affine readout d+ηp it can instead be done on noisy bits by using replacement mean d+ηβ/(1−h). Unknown drift does not in general allow that latter implementation.

For fixed conditional readout parameters the signal receiver also has at least 20/17 times the dot classical Fisher matrix in the semidefinite order at regular interior points. Indeed the noisy dot probability is a convex mixture of the noisy signal probability with a parameter-independent probability. Its Bernoulli variance is at least h times the signal variance by concavity, and its gradient is h times the signal gradient. This is a per-setting inequality, not an efficient information bound after nuisance fitting.

## LSC3 · NO-GO · Exact signal-only capture by the same real terminal row

LSC1 excludes every nonzero real kernel from S, even up to global phase. Thus a resonant dot restricted to real coupling cannot implement the projected row itself. The comparison matches aperture, terminal weight, and number of measured modes per shot. It grants arbitrary complex mode selection in S and does not match its synthesis cost. Conversely a benchmark restricted to literal signal-only rows and real controls would have no nontrivial test. Neither comparison establishes a physical advantage. The occupation row here is for a single dot and does not exclude a joint many-mode benefit.

## Next dependency

Price a common phase-control resource and allow approximate signal alignment under the same dynamical constraints. Test whether any genuine multi-counter contribution survives after this comparison, before attributing the marginal advantage to the filled sea.
