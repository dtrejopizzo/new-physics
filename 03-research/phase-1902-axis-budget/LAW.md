# The cost of finitely many detector axes
## Record check
[Design](DESIGN.md), [GS audit](bibliography/), [AR1901A–D](../phase-1901-aperture-recovery/LAW.md). Reopen 1901-2 under a finite setting budget. One incoming disk, one independent random choice among at most N equatorial axes modulo π, retention of setting, intact sign and loss flag. Charge p=η^m as before. All entropy quantities use nats. No assertion about unrestricted N-outcome POVMs.

## AX1902A · PROVED · The prior mean misses the cost
At fixed radius 0<r≤1 let μ be the probability law of doubled axes on the circle and t the doubled input angle. On intact trials a single axis gives relative entropy H(r cos((t−a)/2)) to the center, with H from AR1901A. Its uniform phase average is J(r) for every axis. The prior-averaged state is the center, so the mutual information of the full record for uniform input phase is p J(r) even with one axis. This does not imply uniform directional performance. The one-probe continuous equatorial readout is prior art in [Digital Quantum Estimation](bibliography/).

Subtract J(r) from the intact directional entropy and call the result f(t). By antipodal averaging in AR1901B,

    f(t)=Σ_{k≥1} c_k Re[μ̂(k) exp(ikt)],
    c_k=2 q^(2k) [1/(2k−1)−q²/(2k+1)] / [2k(1+q²)],
    q=r/(1+√(1−r²)),     μ̂(k)=∫exp(−ika)dμ(a).

Write d=−min f. The actual shortfall is p d. All series converge absolutely. Uniform spacing on N doubled angles gives d≤Σ_{j≥1} c_{jN}. For N≥2 this design also gives isotropic second moment and hence exact optimal recovery by AR1901C. The lower bounds below hold even without the recovery constraint.

## AX1902B · PROVED · Fixed mixed radius
For 0<r<1 the optimal d is of order q^(2N)/N² with constants depending on r. Indeed c_{k+1}≤q² c_k by writing the bracket as (1−q²)/(2k−1)+2q²/[(2k−1)(2k+1)]. Thus uniform spacing gives at most c_N/(1−q²). Since f+d is nonnegative of mean d, |μ̂(k)|≤2d/c_k. The moment matrix on powers 0 through N has rank at most N, diagonal one and every absolute off-diagonal row sum bounded by 4d Σ_{k=1}^N 1/c_k. Singularity requires at least one row sum ≥1 by testing a largest entry of a null vector. Consequently

    d ≥ (1−q²)c_N/4.

These bounds are not uniform as r increases to one.

## AX1902C · PROVED · Pure boundary
At r=1 the optimal d is of order N^(−3). Indeed c_k=2/[2k((2k)²−1)]≤1/(3k³), giving d≤1/(2N³) on the uniform grid by integral comparison. For the lower bound put n=2N. In the polynomials of degrees 0 through n with circle L² norm (normalized Haar measure), the subspace vanishing at every support point of μ has dimension l≥N+1. For any orthonormal basis of this subspace let P be the average of their squared moduli on the circle. Then P has degree at most n, mean one, vanishes on the support and satisfies ||P||∞≤(n+1)/l≤2 by projection of the evaluation vector.

Define L by multiplier |k|. The inverse test R=(8L³−2L)P has zero mean. Since 2/c_k=8k³−2k, Fourier pairing gives

    ∫ f R dt/(2π) = ∫ P dμ − 1 = −1.

For explicit norm control any trigonometric polynomial Q of degree ≤n satisfies ||Q^(j)||∞≤3 j! n^j ||Q||∞ for j≥1. Multiply the Laurent polynomial by z^n inside the unit disk and use the reversed polynomial outside. The maximum principle bounds its angular extension at imaginary height y by exp(n|y|)||Q||∞. Apply Cauchy on radius 1/n. Also

    LQ(t)=∫₀^∞ [2Q(t)−Q(t+h)−Q(t−h)] dh/(π h²).

On each Fourier mode this follows by integration by parts and ∫₀^∞ sin(u)/u du=π/2 (insert exp(−εu), integrate the cosine transform to obtain arctan(1/ε), then use uniform Dirichlet tails). Split at 1/n to bound ||LQ||∞ by (6+4)n||Q||∞/π. Apply this also to −P'' to get ||R||∞≤400 n³. Since f+d≥0 and R has mean zero, 1≤d||R||∞. Hence d≥1/(3200 N³). No spacing or lower bound on the probabilities is assumed.

## AX1902D · PROVED · Operational consequence
At fixed p>0 and fixed mixed radius the least N for shortfall ≤ε and exact optimal recovery satisfies N/log(1/ε)→1/(2 log(1/q)) by B. At the pure boundary the least N is of order (p/ε)^(1/3) by C. The same cubic order holds for a single design required to cover every radius: the uniform grid works since c_k(r)≤c_k(1) by the positive even Taylor coefficients of H and nonnegative Fourier coefficients of even powers of cosine. Specifically H(z)=Σ_{j≥1} z^(2j)/[2j(2j−1)] by integrating artanh, absolutely convergent through the endpoints. The pure state supplies the lower bound. These are setting counts, not copy complexity, phase accuracy, switching speed or guaranteed performance on a filled background.
