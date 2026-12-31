# CLOSED · A matched three-rail phase frontier

## Record check

[881](../phase-881-two-rail-transition/FINAL-MEMO.md) TRKT2–4 give the error-state representation and the binary transition. [880](../phase-880-kinetic-clock-conversion/FINAL-MEMO.md) KCCV2 controls continuous densities. Here the second harmonic and the dispersion of the conditional comparison densities are optimized. [Search limits](bibliography/), [rational example](checks/three.py), [receipt](experiments/three.txt). The numerical example was selected after the analytic reduction.

## MRTC1 · PROVED · Exact variational answer

Use the independent uniform phases, pure synchronized kinetic packets of bounded compact energy density, invariant joint POVM, and vanishing total variation to the product of the actual error marginals of TRKT1. No external clock. Change to D=3 and the sine rail amplitudes (1/2,1/√2,1/2). In squared threshold-spacing units let 0<v<1/4 be kinetic variance. Put κ=1/2+1/(4v).

The maximum limiting mean first-harmonic modulus s (limsup converse and common marginal achievability) is given by

    s² = max_z min{1/4+z, (3/8−z/2)(1/8−4κz²)/(κ/8+1/16−κz)},
    |z| ≤ 1/√(32κ).

Here z is the real second error harmonic after centering first harmonics. The maximum is over a compact interval. The denominator is positive since κ>3/2 and (κ/8+1/16)²−κ/32=(2κ−1)²/256. At v=11/100 the certified optimum lies between 0.3574 and 0.3576. Setting z=0 cannot attain that interval. The two-rail optimum at the same v is below 0.28. These comparisons are for ideal joint detection and do not price the larger signal spectrum.

## MRTC2 · PROVED · Fluctuation converse

TRKT2 extends directly to strings x of trits with amplitude squared r_x=product r_(x_i), r=(1/4,1/2,1/4). Replace 2^(−N) by r_x on the fiber diagonal. Write τ for the integrated virtual state and J=diag(0,1,2). Its full charge diagonal is the product r. The canonical angle POVM has density F_ab(e)=exp(i(b−a)e) relative to Haar measure. Write T(f)=∫ f F. Center the first harmonic of each reported error by deterministic rotation as in 881. Take a subsequence realizing the score limsup along which the averaged local density converges. Its real part averaged with its reversal is the positive matrix

    R = [ 1/4   s/2    z  ]
        [ s/2   1/2   s/2 ]
        [  z    s/2   1/4 ].

This averaging is used only for real reflection-even tests, not to assume independence. For f=a sin e+b sin(2e), put Y=T(f), X=T(f'), and B=T(f²)−Y². In the following a,b are arbitrary real numbers. Y=iK with real skew K having upper entries K₀₁=K₁₂=a/2, K₀₂=b/2. Direct multiplication gives [J,Y]=−iX and

    tr R X = a s + 2 b z = t,
    tr R Y² = (3/8−z/2)a² + (s/2)ab + b²/8.

The positive noise matrix B is a diagonal plus a multiple of T(cos e). Indeed its 02 entries cancel and its 01 and 12 entries coincide. For the first harmonic alone in any fixed D≥2 the same noise matrix is diagonal, equal to one quarter of the two endpoint projections.

Here are details ensuring that the fluctuation limit needs no unproved moment convergence. Put Y_N=sum_i (Y_i−m_i I)/√N with m_i the local expectation of f. Pass to a further subsequence with convergent averages of m_i². Under product marginals the centered classical fluctuation has characteristic function tending to exp(−u² V_cl/2) by bounded Taylor expansion, with V_cl the limiting average local variance. The TV assumption transfers this limit to the true record. The averaged operator B̄=sum B_i/N has variance tending to zero in τ. Its diagonal part concentrates by the exact product diagonal. For the T(cos e) part, the variance of its operator average is at most that of the observed cosine average by equality on distinct sites and positivity of the local added noise. The observed variance vanishes by boundedness and TV closeness. Combine the two centered parts by the state L² triangle inequality.

For fixed real u the local centered characteristic effect equals

    exp(iu(Y_i−m_i I)/√N) exp(−u² B_i/(2N)) + O_u(N^(−3/2))

by expansion. Exact effects are contractions by Fourier compression and both approximating factors are contractions. Telescoping, then commuting distinct sites, gives the expectation of exp(iuY_N) exp(−u²B̄/2) up to o(1). By concentration and state Cauchy–Schwarz the second factor may be replaced in expectation by the scalar exponential of its mean. Consequently the characteristic function of Y_N tends to exp(−u² V/2), with V=V_cl−lim tr τ B̄ equal to the limiting average local quantum variance, between zero and tr R Y².

As in TRKT3, subtract from the centered sum of J divided by √N its linear regression on the centered total energy label. Its variance is v/(1+2v), since rail variance is 1/2. Denote this observable by A. The classical energy correction commutes with all matrices and [A,Y_N]=−i X̄. The commutator of X̄ with Y_N is O(N^−1/2) in norm. Thus the expectation of [A,exp(iuY_N)]/u differs from that of X̄ exp(iuY_N) by o(1), by differentiating the exponential. The latter differs from the mean of X̄ by at most ‖X‖√(2−2 Re tr τ exp(iuY_N)). Centered Cauchy–Schwarz bounds the commutator expectation in modulus by twice the standard deviation of A times √(1−|tr τ exp(iuY_N)|²). Taking N to infinity first, then u to zero, gives

    κ t² ≤ V ≤ tr R Y².

Hence the matrix with diagonal 3/8−z/2, 1/8 and off-diagonal s/4 dominates κ(s,2z)(s,2z)ᵀ. The lower-right entry and determinant give precisely the interval and rational upper bound in MRTC1. At a zero lower-right entry the determinant forces s=0 because the denominator is positive, and the first diagonal remains positive. Positivity of R adds s²≤1/4+z by the symmetric two-dimensional block. The same first-harmonic calculation for arbitrary D gives s²≤4uv tr(RY²)/(u+v) for Y=T(sin e), where here u is the single-rail charge variance and R the corresponding averaged symmetrized state. No general-D sufficiency is inferred.

## MRTC3 · PROVED · A matching virtual energy operator

Choose a feasible R and first mix it by any positive fraction less than one with diag(r). This gives positive definiteness and strict matrix slack since the diagonal state has zero t and positive tr R Y² for nonzero f. We approach the original point at the end. Use s,z for the mixed values. Take real independent vectors u_j with Gram R. Seek a real symmetric operator H with

    H u_j = j u_j + e_j,     e_j perpendicular to u_j,
    sum_j ‖e_j‖² < v.

The constraints for symmetry are ⟨e_j,u_k⟩−⟨u_j,e_k⟩=(k−j)R_jk for j<k. For arbitrary skew K multiply by K_jk and sum. The required functional on K is t_K/2=sum_(j<k) K_jk (k−j)R_jk. The representing test vector for the unknown tuple e has components the orthogonal projections of sum_k K_jk u_k onto u_j perpendicular. Its squared norm is

    D(K)=tr R K Kᵀ − sum_j ((K R)_jj)²/r_j.

For K of MRTC2 the subtracted term is t²/2 (the outer diagonal entries are ±t/4 and the middle entry zero). Thus strict slack is exactly (t/2)² < v D(K) for nonzero K of that form. For general skew K, the involution K ↦ −P K P with P the reversal preserves D and the functional by symmetry of R. Its fixed space is precisely the tested two-parameter family. The complementary space has zero functional and is orthogonal for D. D is positive definite by independence of the u_j, since a zero projected tuple forces each row combination to be parallel to its omitted vector. The strict inequality therefore holds in the full skew space.

By compactness on the D-unit sphere the functional norm is strictly below √v. Represent it on the finite-dimensional subspace of projected tuples by its Euclidean Riesz vector e. This gives all required constraints simultaneously. Take the u_j in three dimensions, so their prescribed images define H on a basis and symmetry gives self-adjointness. This establishes existence, not just independent bounds on its entries.

## MRTC4 · PROVED · Continuous measurement synthesis

Diagonalize H. In its real eigenbasis prepare mathematical conditional amplitude vectors u_j/√r_j. Their spectral laws have means j and variances w_j=‖e_j‖²/r_j. Attach an independent common continuous coordinate of mean μ and variance v−sum r_j w_j>0, with uniform density on a centered interval translated by μ. The virtual energy is the sum of the eigenvalue and this coordinate. Signs of eigenvector coefficients are retained, and the auxiliary real energies need not be positive. Only the physical input energy fibers enter the POVM.

For a trit string x take the product of those virtual vectors with their common continuous factors. Resolve by total virtual energy E as in TRKT4, retaining all discrete eigenvalue labels. Its density h_x has mean Nμ+sum x_i and variance N v_x with v_x=v+sum_i(w_(x_i)−sum r_j w_j)/N. Normalize the conditional vectors in each fiber, completing arbitrarily on missing energies. Multiply their Gram matrix by the physical diagonal square roots √(r_x g_N(E−sum x_i)), with g_N the kinetic sum density, exactly as in TRKT2. This realizes an invariant POVM. Replacing the physical densities by h_x gives the ideal virtual state R to tensor power N by the signed inner products.

The squared distance of the two purifications is the r_x-weighted mean of squared root distances between these sum densities. KCCV2's Fourier proof applies uniformly to the three conditional laws after centering and scaling the sum by √(N v_x). Indeed v_x stays in a compact positive interval; Taylor coefficients and supports are uniformly bounded, the averaged quadratic coefficient is fixed, and the common continuous uniform factor gives both an integrable squared transform and a strict modulus gap away from zero. Thus squared distance to the respective matched Gaussian is O(1/N). At equal means the Gaussian affinity is √(2√(v v_x)/(v+v_x)), so the additional squared distance is O((v_x−v)²). Its mean is O(1/N) by the independent trit law. The triangle inequality gives total vector error O(N^−1/2).

Symmetrize the seed by port permutations. As in TRKT4 the ideal product variance of any averaged norm-one single-site test is at most 1/N. Centering this test and expanding the vector difference gives local trace error O(1/N). The ideal angular density has positive floor at least three times the smallest eigenvalue of R. The Fourier effects have norm three. Tensorization of squared root distances now bounds TV from the actual product of marginals by O(N^−1/2), including the joint trace error. Each mean approaches s. Let the mixing fraction tend to zero by a diagonal sequence of increasing N thresholds. This proves MRTC1 without assuming uniform rates at a singular optimizer.

## OPEN

Beyond three rails, reflection-even tests of the angular readout need not exhaust the skew constraints on a virtual energy operator. Resolve that obstruction or exhibit a separation. Finite resolution, synchronized packet preparation, filled backgrounds and priority remain open.
