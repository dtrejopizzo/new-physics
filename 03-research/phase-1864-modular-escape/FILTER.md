# The cost of a one-sided modular filter
## Record check
[Extended design](DESIGN.md), [screen](bibliography/), [ME1864A–C](ESCAPE.md). The earlier Gaussian shift costs an exponential in inverse width. Keep the order of limits and the W seminorm. No stationary spectral law on raw models is assumed.

## ME1864D · PROVED · Logarithmic filter
Use the convention that averaging α_s against a kernel k has multiplier ∫ k(s) exp(isλ) ds. For 0<t≤1 set

    m_t(λ)=exp(−tλ²)(1+tanh(λ/2)),
    K(t)=4+log(1/t).

On any norm continuous isometric flow, applying this multiplier costs at most K(t) in operator norm. Its imaginary translate by i/2 costs at most one. More precisely first average by the probability density sech(πs), then by the Gaussian of variance 2t and translate by −i/2. This gives m_t since the first transform is sech(λ/2) and exp(λ/2)sech(λ/2)=1+tanh(λ/2). The regular Gaussian produces an entire element, so the opposite translation cancels exactly.

For completeness the transform of sech(πs) follows by integrating exp(iλz)/cosh(πz) on a rectangle of height i. The upper edge contributes exp(−λ) times the lower integral and the pole at i/2 contributes 2exp(−λ/2) after multiplication by 2πi. Vertical edges vanish by exponential decay. Similarly the symmetric principal value transform of 1/sinh(πs) is i tanh(λ/2). Integrate on the strip from −i/2 to i/2 with the same numerator and denominator sinh(πz). The lower line integral left to right is i exp(λ/2)sech(λ/2). Moving it to the real axis indented below zero subtracts i to obtain the principal value, by the residue 1/π.

Consequently the kernel of m_t is the Gaussian g_t plus the Gaussian convolved with −i times that principal value. The latter has L¹ norm at most

    ∫₀^∞ min(2,2s/√t)/sinh(πs) ds.

Indeed pair opposite translations before integrating, and use ||g_t'||₁≤1/√t. The paired integral converges in L¹ and its transform follows by dominated convergence for each λ. Splitting at √t and 1 gives at most 2/π + log(1/t)/π + 6exp(−π)/π, using sinh(πs)≥πs and 1/sinh(πs)≤3exp(−πs) for s≥1. Including the original Gaussian proves the stated estimate. Fourier uniqueness identifies the two kernel constructions.

## ME1864E · PROVED · Improved two-scale law
In the regular limit of ME1864A put R=S_r, x=m_t applied to R. The identity G(x)=ψ(α_{i/2}x) holds by integrating the Gaussian-translate identity against the probability kernel above, so |G(x)|≤1. Replacing raw S by R as in ME1864B costs at most (21/2) K(t) D(r). For the positive spectral measure of R under H the remaining absolute value is the integral of

    [15 m_t(−λ)+6 m_t(λ)]/7 ≥ (12/7)exp(−tλ²).

The right side integrates to (12/7) H(R S_{t+r}). The product estimate from B now gives

    1+(21/2) K(t) D(r) ≥ (12/7)[1−(7/2)(D(r)+D(t)+r/t)].

Thus if d_n(t)≤1/20 eventually, for every 0<r≤t/100,

    liminf_n d_n(r) ≥ 1/[100(4+log(1/t))].

Indeed at a smaller value the left side would be at most 1.105 and the right side at least (12/7)(1−3.5·0.07)>1.29. Use a free ultrafilter along a lower-limit subsequence. The estimate improves the dependence on short anchor widths, without implying a model-independent floor.

## ME1864F · NO-GO · A uniform linear test of this kind cannot remove the scale
Consider arbitrary scalar spectral multipliers m, possibly depending on an integer band limit N. Suppose their shifted responses satisfy |exp(−λ/2)m(λ)|≤1 at all integer frequencies in [−N,N]. Require a pointwise comparison

    Re [15m(−λ)+6m(λ)]/7 ≥ c>0

on that band with c independent of N. Then their unshifted norm on modular orbits of self-adjoint unitaries grows at least logarithmically. This applies to D on bands N≤1/√t with c=12/(7 exp(1)).

Indeed |m(−k)|≤exp(−k/2) and Re(m(k)−m(−k))≥7c/6−(7/2)exp(−k/2) for 1≤k≤N. On N+1 coordinates indexed 0 through N take a faithful density proportional to diag(exp(j)). Modular frequency of entry j,l is j−l. Let A have zero diagonal and A_{jl}=i/[π(j−l)] off diagonal. It is a Hermitian contraction, being the compression to the Fourier modes 0,…,N of multiplication by (θ−π)/π on the circle with normalized Lebesgue measure (integrate each coefficient by parts). Test the filtered matrix on the normalized all-ones vector and take the imaginary part. The norm is at least

    (1/π) Σ_{k=1}^N (1−k/(N+1)) Re(m(k)−m(−k))/k
    ≥ (7c/(6π))(log(N+1)−1) − (7/(2π)) Σ_{k≥1} exp(−k/2)/k.

The same lower bound holds on symmetries by doubling the density with equal weights and using the block matrix with diagonal A,−A and both off-diagonals √(1−A²). It squares to identity and filtering preserves the original corner. Thus logarithmic order is unavoidable even for the actual operator norm of this test class, independent of kernel representation.

This rules out replacing K(t) by an absolute constant via a different uniformly bounded scalar filter satisfying these two pointwise conditions. It does not show that the extremal symmetries here occur as classifiers in a near-saturating star. The remaining question is whether the joint score constraints control the filter error in the particular state W, or through a nonlinear test. No assertion about existence of near-saturating sequences follows.
