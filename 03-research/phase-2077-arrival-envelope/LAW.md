# Arrival tails and uniform reconstruction above a filled sea
## Record check
[Design](DESIGN.md), [screen](bibliography/), [OE2076A,G](../phase-2076-one-excess/LAW.md), [MMR1](../phase-601-moment-minimax/FINAL-MEMO.md), [MEAR2](../phase-919-many-electron-aperture-rate/FINAL-MEMO.md), [capture](../phase-085-capture-action/FINAL-MEMO.md). Reopen 2076-7. The rms order already occurs in 601. The doubling-envelope extension and Chebyshev improvement were selected during analysis. Priority open.

## AE2077A · PROVED · Exact threshold
Use OE2076 with band translated to [−1,1] by a fixed known carrier above one, time aperture [−a,a], a>0, and arbitrary single-excitation density ρ. Let τρ(R) be its probability outside [−R,R] in the unitary time representation. For any nonempty class C the following are equivalent.
* sup over C of τρ(R) tends to zero as R increases.
* C is totally bounded in trace distance.
* Worst expected trace distance tends to zero for some sequence of aperture protocols.
Even a collective receiver cannot drop the first requirement. One programmable complex occupation counter suffices with stable source-off calibration. Only independent preparations are considered.

## AE2077B · PROVED · Compactness and necessity
For normalized f in the band let P_d project onto polynomials of degree below d. For |t|≤R replace the inverse Fourier kernel by its degree d−1 Taylor polynomial in frequency. The real exponential remainder gives
    ||(1−P_d)f|| ≤ √τ_f(R)+√(2R/π) R^d/d!.
Indeed split the time wavefunction into its tail and interior, use Fourier contraction on the tail and the Hilbert–Schmidt remainder on the interior. The same bound holds for √Tr((1−P_d)ρ) by mixture and the Euclidean triangle inequality. Projection of tail mass p costs ≤2√p in trace norm by factoring through √ρ. Taking R=d/8 proves total boundedness under tightness. Conversely a finite net gives uniform tightness by testing the tail effect.
For necessity of total boundedness, the map from all band densities to aperture states has totally bounded image in functional norm. For band vectors f,g the restricted transition functional on an even contraction X is
    ω_F(a(f) X a†(g)) = ⟨f,g⟩ω_F(X)+ω_F([a(f),X] a†(g)).
The remainder is bounded by 2||Tf|| ||g|| and also by 2||Tg|| ||f|| by adjunction. Here T is restriction as in OE2076. Odd tests vanish. Replacing both vectors in the remainder by a finite-rank projection P costs at most 4||T(1−P)|| on unit diagonal inputs, hence also on mixtures. Keep the sea term fixed. Since T is Hilbert–Schmidt the resulting finite-dimensional bounded images give arbitrarily fine nets. If C contains an infinite ε-separated sequence, two of its images are arbitrarily close for each fixed sample size even after tensoring by telescoping. The common part of the two outcome laws forces worst risk at least ε/2 in the limit. C–D prove sufficiency below.

## AE2077C · PROVED · Finite-slew synthesis
For each normalized Legendre polynomial p of degree below d on the band, construct g supported on [−a,a] with
    ||T*g−p|| ≤ exp(−d log d),  ||g||_{C²} ≤ exp(C_a d log d)
for sufficiently large d. Remove the known carrier during synthesis and restore it by modulation, which changes constants. Write p=Σ b_l ω^l and prescribe moments ∫t^l g(t)dt=√(2π) l! b_l i^(−l) up to J=4d, extending coefficients by zero. Take g=(a²−t²)^4 q inside, zero outside, where q is the polynomial solving the weighted moment system through J. Its Gram matrix dominates a positive constant times the unweighted monomial Gram matrix on [−a/2,a/2]. The latter inverse has operator norm ≤exp(C_a J) because it is the transpose times itself of the orthonormal Legendre coefficient matrix with row sums ≤exp(C_a J) by MEAR2. Thus q coefficients cost at most exp(d log d+O_a(d)), including the factorial. Differentiating twice preserves this bound. The Fourier remainder is at most √(a/π)||g|| a^(J+1)/(J+1)! pointwise, giving the claim.
For g or a polarization combination of two such tests, choose a common small factor κ=exp(−C d log d) so h=κ conjugate(g) has arbitrarily small C² norm. In the scalar capture model of 085 set b(t)=h(t)/√(1−∫_t^a |h|²). Direct integration gives terminal row h. The denominator stays above 1/2. The drive b+τ b' and its derivative therefore meet any fixed positive peak and slew caps for fixed response time τ≥0 by choosing C large. Both endpoints are flat through second order. This grants complex phase control and known transfer, not strict Fourier support.

## AE2077D · PROVED · Estimation cost
For each diagonal or pairwise polarization use independent source-on and source-off trials with the same row. Their click difference divided by κ² estimates the excess quadratic form of g with the sea subtracted, including any fixed known positive efficiency by further division. The input is a fresh empty register. Four phases recover each complex off-diagonal by polarization. Split N evenly over O(d²) groups. Bounded Bernoulli variance and C imply expected entry error ≤O(exp(−d log d))+exp(C' d log d)/√N (absorb polynomial factors in the exponent). Use a Hermitian estimate of P_d ρ P_d, then a nearest trace-one density in that span in trace norm. Normalizing the true block or replacing its missing mass by one basis projector costs at most its missing mass. Summing absolute entry errors and using the triangle inequality bounds worst expected trace distance by
    C₁[√sup τρ(d/8)+exp(−c d)] + exp(C₂ d log d)/√N.
The net projection may be implemented to arbitrarily small additive tolerance. Constants are fixed by apparatus and aperture. Choose d a sufficiently small fixed multiple of m_N=log N/log log N rounded down. This proves A and includes calibration shots. No finite-N performance claim follows from the unspecified constants.

## AE2077E · PROVED · A family of matching rates
Let w be positive nonincreasing on R≥1, bounded by one, with w(2R)≥δ w(R) for fixed δ>0. For classes τρ(R)≤M w(R) for all R≥1 and sufficiently large fixed M, the minimax expected trace distance is
    Θ(√w(m_N)).
This includes power tails R^(−2s) for any s>0, logarithmic tails and a constant floor. D gives the upper bound by doubling, which also bounds w below by a power. For the lower bound take a fixed smooth compactly supported unit band packet u. On a disjoint interior interval put n+1 equally rescaled disjoint smooth unit bumps. A normalized combination v cancels n frequency moments by dimension. Disjointness gives ||v^(j)||≤C_j n^j for each fixed j. Thus τ_v(R)≤min(1,C_j²(n/R)^(2j)) by Plancherel. Choose 2j>log₂(1/δ). Iterating doubling for R≥n shows w(n)τ_v(R)≤C w(R), also true for R<n by monotonicity. The fixed u satisfies the same envelope with a constant. Consequently √(1−p)u ± √p v belong to the class for p=w(n)/4 and large enough M by the squared triangle inequality. F makes their outputs indistinguishable at n=ceil(2m_N), giving the lower order. Pure packets suffice. For a single fixed gate a strictly slack probability promise alone likewise fails: take any admissible pure u with slack, impose orthogonality to u as one extra linear constraint on the bumps, and take a small fixed p using continuity in trace distance.

## AE2077F · PROVED · Collective lower bound
For v cancelling n moments interpolate exp(−itω) at the n Chebyshev roots in ω. The monic node product has sup norm 2^(1−n) by the cosine multiple-angle recurrence. The scalar interpolation remainder is ≤2^(1−n)|t|^n/n!, also for complex values by applying the real remainder to the projection along the error at the evaluation point. Integrating the squared bound and using ||v||₁≤√2 gives
    ||Tv||≤ b_n=√(2a/(π(2n+1))) 2^(1−n) a^n/n!.
By B the two pure inputs in E have aperture functional norm difference ≤8√(p(1−p)) b_n since only cross terms differ. Their source trace distance is 2√(p(1−p)). Tensor telescoping and the common-law argument bound worst risk below by
    √(p(1−p)) [1−4N√(p(1−p)) b_n]₊.
This grants all N signal copies and arbitrary collective aperture access, including a known stationary sea. Extra independent reference copies cannot lower the bound. At n=ceil(2m_N), N b_n tends to zero by the factorial bound.

## AE2077G · PROVED · A finite-budget obstruction
For the rms class of 601 take a=1, second moment ≤16, N=100000. Use its first Dirichlet sine for u and a moment-cancelling combination in modes 2 through n+2 for v. Orthogonality of derivatives gives moment ≤(π/2)²(1+p((n+2)²−1)). With n=7, p=663/9680 the rational control gives worst expected trace distance above .235908. This concerns full source estimation in normalized time, not the earlier squared phase loss. The general rms order is already in 601. Here Markov gives the power-tail upper bound via D and the sine construction gives the lower bound for every rms cap strictly above π/2 by taking p proportional to n⁻².

## AE2077H · NUMERICAL · Replay
[Script](checks/control.py), [output](experiments/control.txt). For n=4 through 29 use 3<π<22/7, outward integer square roots and rational arithmetic. Rows show improving certificates only, with n, p and the floor in millionths. The earlier Taylor-only calculation yielded .188644 before the interpolation improvement. No Monte Carlo data.
