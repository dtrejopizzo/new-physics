# Selective transfer with finite thermal excess
## Record check
[Search](bibliography/), [CL2242B](../phase-2242-causal-loading/LAW.md), [LT2739](../phase-2739-local-transfer/LAW.md). Reopen 2739-6 with memory. Test finite changes to the destination one-body operator, not exact identity of spectator modes.

## CM2740A · CONDITIONAL · Local model
Use four independent empty lossless fermionic levels, one per lane. Each couples first to a source branch then to a destination branch, in disjoint finite time intervals. Retarded time is the channel coordinate at the coupling point. Assume the linear wide-band input-output law

    c' = −|k|²c/2 − conjugate(k)ψ_in,    ψ_out = ψ_in + k c

for one-particle amplitudes and a smooth compact complex control k. This defines a causal scattering model, not a derivation from a microscopic Hamiltonian. The squared level norm changes by incoming minus outgoing flux. Solving the same equation backward after substituting the output proves surjectivity, hence a one-body unitary and a number-preserving CAR map. Use LT2739's source accuracy, positive-band packets, acceptance and detector assumptions. Temperature is strictly positive and finite.

## CM2740B · PROVED · Exact rank and cost
Let f be a unit smooth compact pulse and r in (0,1). On capture take

    k=−√(1−r) f / √[r+(1−r)∫_{−∞}^t |f|²].

Integration gives final c equal to √r times initial c plus √(1−r) times the f overlap: the survival from t to the end is the denominator by logarithmic differentiation. On release use the positive numerator with a translated unit pulse h and denominator √[r+(1−r)∫_t^∞ |h|²]. Initial memory contributes √(1−r)h. Thus the source-to-destination block is exactly (1−r)|h〉〈f|. No other source mode crosses. Each pulse costs ∫|k|²=log(1/r), exact unit transfer is excluded at finite action in this two-pass law. Peak ≤||f||∞/√r and slew ≤||f'||∞/√r+||f||∞³/(2r^(3/2)) for capture, similarly for release. These sufficient bounds can be large.

## CM2740C · PROVED · Thermal displacement
The destination field block is V=I+K with kernel

    K(t,s)=−1_{s<t} k(t) conjugate(k(s)) exp(−∫_s^t|k|²/2).

It is not the identity. For initial level occupation m at release, independent of the destination, the output covariance is VFV*+m(1−r)|h〉〈h|. Unitarity gives VV*=I−(1−r)|h〉〈h|. Thus the difference from the thermal multiplier F equals

    [K,F]V* + (1−r)(mI−F)|h〉〈h|.

For multiple lanes replace m by a finite covariance matrix, adding only finite-rank smooth terms. In frequency coordinates the transformed K and all frequency derivatives decay faster than any power of |ω−ν|: integrate by parts in the simultaneous time direction ∂t+∂s, tangent to the jump, with compact support even after multiplication by time powers. Multiplication by F(ν)−F(ω) gives a Schwartz kernel. Indeed when |ω−ν| is small compared with the larger absolute frequency the frequencies have the same sign and the difference and all positive derivatives decay exponentially at infinity. Else the simultaneous-direction estimate controls all powers.

Consequently [K,F] is trace class even after left multiplication by any polynomial in frequency. For example integration by parts with arbitrary powers of the two harmonic oscillators bounds Hermite coefficients by C_m(1+i)^(-m)(1+j)^(-m), summable for m>1. V* is bounded and h has Schwartz transform. Thus the one-body excess has finite trace norm and finite absolute first frequency moment in the sense of trace norm after frequency weighting. This controls the integrated absolute change of spectral occupancies, not total work or thermal fluctuations. It avoids the infinite displacement of LT2739F.

## CM2740D · PROVED · Finite positive-band transfer
Set r=10⁻¹⁴. Smoothly truncate and normalize the ideal source packets and translated destination packets to obtain f,h within 10⁻⁷ in norm each, with positive real overlaps (real nonnegative tapers). Choose separated pulse slots by delaying release. Although no nonzero compact-time pulse is strictly band limited, the specified target packets remain band limited. Under the full unitary each source packet image overlaps its intended destination with real amplitude at least (1−r)(1−10⁻¹⁴/2)². Hence its vector error is below 10⁻⁶. This compares columns in all ports, including the residual level.

## CM2740E · PROVED · Retained gap
Before discarding levels and source outputs rotate these four image columns to their intended packets for analysis only. The finite-rank rotation argument of LT2739C bounds the four-rotation distance by 0.000004. With the ideal source the corrected packet plane therefore factors from a parameter-independent exterior, not necessarily thermal. Adding the source vector error 0.00001 bounds half dual distance by 0.000014. Each lane's evolution preserves its total charge, so the actual destination four-mode marginal is diagonal by independent lane phase symmetry as in LT2739D. Endpoint normalization and the bounded directional score give the same Fisher perturbation 6d, d=2D/(1/4−D), D=0.000014. Using TE2736D's exterior-independent bound via [LT2739E](../phase-2739-local-transfer/LAW.md) yields a directional ratio above 2.8 per accepted pair for the specified 99 percent capture geometry. The comparison is with all minus destination measurements, excluding displaced source outputs and memories.

## CM2740F · NO-GO · Exact spectator transparency
For nonzero smooth release K has infinite rank. On an open interval where k is nonvanishing the restricted triangular kernel is a product of nonzero factors on either side of the integration sign. Inputs on disjoint ordered subintervals with nonzero weighted integrals yield arbitrarily many independent outputs by testing the first active interval successively. Thus rank-one cross transfer is not a rank-one modification of the destination scattering operator. Finite excess does not establish a realistic bandwidth, lifetime, absolute energy budget, or a complete detector design.

## CM2740G · NUMERICAL · Checks
[Exact margins](checks/) verify the column and ratio bounds. B–F DERIVED. Priority open.
