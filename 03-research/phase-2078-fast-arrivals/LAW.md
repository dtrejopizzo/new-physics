# A time-tail boundary for fixed-aperture tomography
## Record check
[Design](DESIGN.md), [screen](bibliography/), [AE2077B–F](../phase-2077-arrival-envelope/LAW.md), [OE2076A](../phase-2076-one-excess/LAW.md). Reopen 2077-5 with non-doubling probabilities. The integral criterion, slack extension and explicit example were selected during analysis. No claim of originality for logarithmic-integral methods or rates.

## FA2078A · PROVED · Boundary and rate
Keep one electron in a compact positive band over the sharp sea, scaled to envelope frequencies [−1,1]. For R≥1 impose time tail τρ(R)≤M exp(−Φ(R)). Assume Φ is finite, positive, nondecreasing, Φ(2R)≤D Φ(R) and Φ(R)/log R→∞. Let M* be the infimum of admissible prefactors over trace-one excess densities. Then
    M* < ∞  iff  ∫₁^∞ Φ(R) dR/R² < ∞.
In the finite case for any M>M*, minimax expected trace distance r_N satisfies, with m_N=log N/log log N,
    −log r_N = Θ(Φ(m_N)).
The lower risk bound grants collective access to all aperture copies. The upper uses the complex single-counter protocol of 2077 with bounded peak, slew, fixed first-order response, known positive efficiency and counted source-off trials. Constants can depend on the envelope and aperture. The endpoint M=M* is excluded. For sufficiently large M the lower witnesses can be pure.

## FA2078B · PROVED · Necessity from time probability
A mixture satisfying the bound gives every positive-weight spectral component the same envelope with a finite enlarged prefactor. Take one such packet and write its time amplitude f. Its positive compact spectrum gives a bounded analytic Fourier integral in the lower half-plane by Cauchy–Schwarz. Normalize by a constant so |f|≤1 there and on the boundary. Pick an interior nonzero value and map the unit disk conformally to this half-plane taking zero to that point. For the composed g, circular means of −log|g| are at most −log|g(0)|. Indeed remove the finitely many zeros inside a circle avoiding zeros on it by disk Blaschke factors of boundary modulus one and center modulus ≤1, then apply harmonic mean value to the remaining log modulus. Along radii tending to one, Fatou and continuity at finite real times give
    ∫ −log|f(t)| dt/(1+t²) < ∞,
since the boundary angular density is proportional to the interior point's height divided by squared distance to it (differentiate the fractional linear map). On [j,j+1] concavity of log gives integral of −log|f| at least (Φ(j)−log M')/2 using the adjusted probability bound. Summation forces the integral in A to converge. In particular even a one-sided exponential bound would fail.

## FA2078C · PROVED · Compact spectral windows
When the integral converges, Σ 2^(−j) Φ(2^j) converges by monotonicity. For any requested B>0 convolve, at each j≥J, ceil(B D Φ(2^j)/log 2) independent uniform probability densities on [−2·2^(−j),2·2^(−j)]. The series of independent displacements converges absolutely, with support as small as desired by increasing J. The law has a bounded density by conditioning on all but the first displacement. Its characteristic function is the product of sinc factors by dominated convergence. For 2^j≤|t|<2^(j+1) each factor at level j has magnitude ≤1/2. Thus beyond the starting scale the modulus is ≤exp(−B Φ(|t|)).
Convolve this law with an interval indicator wider than its support to obtain a real spectral window g with a nonempty plateau of value one, contained in any prescribed interior spectral subinterval by translation and the choice of widths. Its time amplitude has the same decay up to constants. Normalizing gives a packet with τ(R)≤C exp(−B Φ(R)), by extracting one exponential factor from the squared bound and integrating the other using superlogarithmic growth. This proves existence. It also implies Φ(R)=o(R) by the tail integral on [R,2R].

## FA2078D · PROVED · Moment cancellation without shrinking windows
Use two disjoint such windows, a normalized anchor u and a plateau g. Choose B≥4D. Let L be a fixed plateau length. The n+1 functions g(ω) exp(2πi kω/L) for k=0,…,n have Gram matrix at least L times identity by integration on that plateau. Some normalized linear combination v cancels n polynomial moments and its coefficient vector has squared norm ≤1/L. Thus for R≥C₀n with C₀≥max(1,4π/L), all temporal translates are shifted by at most R/2 and
    τ_v(R) ≤ C(n+1) exp(−B Φ(R/2)) ≤ C' exp(−Φ(R)).
The last step uses doubling and superlogarithmic growth. For smaller R use the trivial bound one. With p=exp(−Φ(C₀ n))/4, both √(1−p)u ± √p v satisfy a common finite envelope prefactor for all n by the squared triangle inequality. The construction shifts a fixed spectral window because shrinking n independent windows would rescale their far tails.

## FA2078E · PROVED · Matching statistical orders
Set n=ceil(2m_N). AE2077F gives worst risk at least a constant times √p because N b_n→0. To fit any M>M* mix each witness with the same state of prefactor strictly below M, giving the witnesses a common fixed positive weight small enough. Input distances scale by that weight and aperture distances cannot increase. Thus −log r_N≤C Φ(m_N) by fixed-factor iteration of doubling.
Conversely AE2077D with d=floor(c m_N) for a sufficiently small positive c bounds r_N by a constant times exp(−Φ(d/8)/2)+exp(−c' d)+N^(−1/4). The last terms are negligible since Φ is sublinear. Doubling gives A. If Φ(kR)/Φ(R)→1 for each fixed k>0 the same inequalities give the sharper limit
    −log r_N / Φ(m_N) → 1/2.
The fixed-factor limits also apply to rounded scales by monotonicity. This includes Φ(R)=log²(e+R).

## FA2078F · NO-GO · Fast tails do not imply a polynomial sample rate
For Φ(R)=R^s with 0<s<1 the risk is exp(−Θ(m_N^s)). For Φ(R)=R/log^q(e+R) at sufficiently large R, continued monotonically at smaller R, the integral test requires q>1. Then −log r_N has order log N/(log log N)^(q+1). Both evaluations follow by direct substitution and the integral of 1/(R log^q R). In fact all nonempty slack classes of A have −log r_N=o(log N), excluding any uniform N^(−δ) rate with δ>0. The conclusion concerns unrestricted full-state recovery at fixed aperture. A finite-dimensional model or a growing aperture changes the question.

## FA2078G · PROVED · Explicit finite test
Take a=1 and the envelope τ(R)≤min(1,2^(32−√R/2)). Use a variant of C with levels j≥6, each with 2^j copies of half-width 2/4^j. Total support half-width is 1/16. Normalize the density in L². For |t|≥4096 choose 4^j≤|t|<4^(j+1). Its time amplitude is bounded by 2^(−√|t|/2) since the normalization and Fourier prefactor are at most one by the support length. Translate nine copies in frequency to centers (k−4)/5, k=0,…,8. Their supports are disjoint inside the band. Take the last as u and the normalized combination of the first eight with weights (−1)^k binomial(7,k) as v. Moments through degree six vanish by finite differences applied to translated polynomials.
With p=1/2 both packets have time amplitude bounded by three times the single-window bound by coefficient Cauchy. For R≥4096 the squared tail is bounded by
    36 ∫_{√R}^∞ x 2^(−x) dx ≤ 2^(−√R/2),
since 36 ∫₆₄^∞ x exp(−x/4) dx <1. For smaller R the promise is automatic. AE2077F thus forces worst expected trace distance above .434642 at N=100000. The envelope is deliberately loose until dimensionless time 4096. This is an obstruction for a broad class, not an estimate for a typical triggered source or an improvement over a different rms class.

## FA2078H · NUMERICAL · Replay
[Code](checks/control.py), [output](experiments/control.txt). Exact rational checks of support, translated moments, tail constant and the collective lower bound using π>3 and outward integer square root. The asymptotic conclusions use B–F independently of this example.
