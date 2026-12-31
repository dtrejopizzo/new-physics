# CLOSED · Cooling and aperture resolution do not commute

## Record check

[1026](../phase-1026-loss-reservoir-frontier/FINAL-MEMO.md) route 1026-2 reopens with a thermal replacement. Use [055 TH2](../phase-055-thermal-chart/FINAL-MEMO.md) for the chart and [1025 RAF1–2](../phase-1025-rms-aperture-frontier/FINAL-MEMO.md) for the RMS construction. [Design](DESIGN.md), [search](bibliography/), [checks](checks/thermal.py), [receipt](experiments/thermal.txt). The shift density and joint cooling scale were derived during analysis. Priority OPEN.

## TVC1 · PROVED · Thermal comparison

Keep the cold source of CSP1, ideal memory and fixed transmission 0<η<1. Only the independent replacement bath has temperature Θ. Write k=π k_B Θ T/ℏ in aperture units, 0≤k≤K for any fixed K>0. Let C_k compress the line vacancy multiplier 1/(1+exp(−πx/k)) at dimensionless energy x, with C_0 the positive half-line projection compressed to the aperture. Then

    (1−η) C_k ≤ C_mix = η C_0+(1−η)C_k ≤ (1+η) C_k.

This follows pointwise before compression since C_0≤2C_k. LRF1 uses B=nI+(1−2n)C_mix. For the constant profile define F_k(n,D) as the supremum of |∫g|² divided by n+(1−2n)⟨g,C_k g⟩ over unit modes of RAF1 bandwidth ≤D, including unrestricted D=∞. The mixed quotient lies between F_k/(1+η) and F_k/(1−η). The physical signal replacement error on square roots after dividing by b is ≤1/(8L√n) as in RAF1. This does not assume a pure added orbital on an already hot source.

## TVC2 · PROVED · The thermal spectral weight

In centered chart coordinate y of TH2 the Jacobian is

    j_k(y)=sinh k / [2k(cosh y+cosh k)].

Indeed take the log ratio of exp(2kt) minus exp(−k) to exp(k) minus exp(2kt), then translate to put t=0 at y=0. Vacuum complement C_k multiplies by c(s)=1/(1+exp(2πs)) in Fourier coordinate s, reversing orientation if necessary. The constant becomes √j_k. Its unitary Fourier transform is the cold transform √(π/2) sech(πs) times

    P_k(s)=√(sinh k/k) ∫_{−k}^k exp(−isy) dy / [π√(2(cosh k−cosh y))].

To verify this, in √j_k(x) factor the denominator via (exp x+exp k)(exp x+exp(−k)). Use 1/√(ab)=∫₀¹ dt/[π√(t(1−t))(ta+(1−t)b)] from t=sin²θ and tangent substitution. Set exp y=t exp k+(1−t)exp(−k). The integrand becomes a translate of √j₀(x)=1/(2 cosh(x/2)) with the weight above. Translation gives the formula. P₀=1 by continuity.

With u=ks and y=kv the amplitude density on (−1,1) is a smooth factor times 1/(π√(1−v²)). The factor squared is

    (sinh k/k) k²(1−v²)/(2(cosh k−cosh(kv))).

It equals one at both ends and has uniformly bounded derivatives through order two by the positive power series for the divided difference on the compact parameter range including k=0. Hence P_k is bounded, uniformly positive for |u|≤1/2 by cosine, and for u≥1

    P_k(s)=√(2/(πu)) cos(u−π/4)+O_K(1/u).

Indeed cut off near each endpoint, subtract 1/(π√(2d)) times the cutoff at distance d from that end. The remainder has integrable derivative bounded uniformly (order d^(−1/2) near zero), giving O(1/u) by parts. Extending each leading integral to infinity costs O(1/u) by parts. The half-line integral of exp(iud)/√d is √(π/u) exp(iπ/4), obtained by damping with exp(−εd), using the Gaussian integral and passing to the limit by the uniform tail bound from integration by parts.

For unrestricted access and R=log(1/n) tending to infinity,

    F_k(n,∞) = 2π ∫₀^{R/(2π)} |P_k(s)|² ds + O_K(1).

Indeed divide the cold Fourier density 2πc(1−c) by n+(1−2n)c. On negative s the ratio integrates to O(1). Up to the positive cutoff its difference from 2π is bounded by a constant times c+n/c, and above it the ratio is at most 2πc/n. These errors have bounded integrals. It follows uniformly that

    F_k(n,∞) ≍_K log(1+kR)/k,

interpreted as R at zero. For bounded kR use the positive small-u interval. For large kR the integral equals (2/k) log(kR)+O_K(1/k) since the oscillatory part of cos² integrates against 1/u with bounded primitive integral and the squared expansion error is integrable. In particular for fixed k>0 the coefficient of log R is 2/k. When kR tends to zero, P_k tends uniformly to one across the integration interval, giving F_k∼R.

## TVC3 · PROVED · Finite RMS cost

Let M=min(R,D) diverge. Then F_k(n,D) ≍_K log(1+kM)/k. For the upper bound C_k≥C_0/2 and RAF1 imply a denominator floor proportional to exp(−πD/2). Adding this scale times I costs a bounded factor. Factoring the resulting denominator into a scalar times the same form at n'=(n+exp(−πD/2))/(1+2exp(−πD/2)) gives the bound by TVC2. For D infinite use TVC2 directly.

Here is a constructive lower bound. Choose r=c_* M with a sufficiently small constant depending only on K and z=exp(−r). On the centered half-length interval (length 1/2), let Q be its compression of the thermal vacancy. Put H=⟨1,(Q+zI)⁻¹1⟩ on that interval. Dilation replaces k by k/2 and contributes a factor 1/2 to H, so H ≍_K log(1+kr)/k by TVC2 with n'=z/(1+2z). Set q=√(z/H)(Q+zI)⁻¹1. It has norm ≤1, integral √(zH) and vacancy energy ≤z by its defining form. Extend by zero and convolve with a probability box of width 1/4. The resulting q₀ retains the integral, has derivative norm ≤8 and cannot increase either norm or vacancy energy by line Fourier multiplication.

In the full thermal chart choose a unit packet p with transformed amplitude the square root of a centered Gaussian density of variance one times exp(iry), oriented toward small vacancy. Its Fourier density has mean r and variance 1/4, so its vacancy is at most exp(−2πr+π²/2)=o(z). Its derivative norm is ≤C_K(1+r): indeed 1/j_k≤C_K exp(|y|), |j'_k/j_k|≤1 and the Gaussian integrates exp(2|y|)(1+y²). It vanishes at both physical endpoints. Combine p with q₀/2, choosing phase so their integrals add in modulus. Norm lies in [1/2,3/2], so after normalization the derivative is ≤2C_K(1+r)+8≤D eventually for c_* small. Before normalization the squared integral is ≥zH/4 and the denominator form is O(z) by the vacancy triangle inequality and n≤z. This proves the lower order uniformly. For fixed admissible D, RAF1 and the first sine mode instead give bounded positive order.

## TVC4 · PROVED · Operational regimes

For one RMS-priced mode with ideal memory and known bath, LRF1–2 and the preceding bounds give

    J_D ≍_{K,η} e L log(1+kM)/k,     M=min(log(1/n),D).

The balanced paid risk is asymptotic to 4/(N J_D) if N J_D diverges. For D infinite the same leading information as the optimum single mode is available to the entire aperture by LRF2. At fixed nonzero k the gain relative to a real first sine mode grows as log M (real modes have half vacancy by reflection). The cold gain grows as M. Thus heating this loss reservoir preserves unbounded relative growth but reduces its order. Neither absolute information diverges.

For unrestricted access the ratio of mixed to cold information tends to zero at each fixed positive k as e decreases to zero. In reverse order it tends to one: at fixed e the compressed multiplier converges strongly by dominated convergence and the inverse forms converge by the resolvent identity with fixed floor n. The same argument gives one for the ratio of the single-mode optima in that order. For the full local experiment the iterated statement here concerns the leading single-mode expression, without assuming exact finite-e collective equality.

The comparison constants do not identify the sharp mixed coefficient. The next question is whether that coefficient depends on the jump at the Fermi level or only the thermal tail. A heated source, blind calibration, realistic control electronics and finite-budget advantage remain open.
