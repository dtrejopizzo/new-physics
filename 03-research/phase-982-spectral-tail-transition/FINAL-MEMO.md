# CLOSED · When a decaying occupation supports polynomial recovery

## Record check

[981](../phase-981-finite-sea-rate/) excludes subpower depths in log N. [980](../phase-980-one-line-sea-reference/) uses two mirror probes. Here just one row needs a high-order difference. [Design](DESIGN.md), [sources](bibliography/). The total-degree converse was added after obtaining the upper bound. No novelty assertion.

## STT1 · PROVED · Exponent criterion

Use FSR1 with full CAR and occupation h(x) at frequency −x for x≥0, zero elsewhere outside the unknown injected band. The background is a known gauge-invariant quasifree state independent of the excitation. Keep [1,3], ordered target pulses a,b, arbitrary gauge-invariant injection on that band, real two-output capture with vacuum completion, calibrated positive efficiency and no drift. Signed drive, fixed first-order response and positive amplitude and slew budgets are allowed. Only the occupied spectrum is changed. Write E_N=−log R_N/log N for minimax expected absolute error on Im H_ab as in FSR1.

For sharp depth W_N suppose γ=lim log(2+W_N)/log log N exists, allowing infinity. Then

    min(γ,1)/2 ≤ liminf E_N ≤ limsup E_N ≤ min(γ,1/2).

In particular the exponent is zero at γ=0 and exactly 1/2 for γ≥1. Even without a limit, a uniform positive polynomial rate exists precisely when the lower limit of the depth ratio is positive.

For fixed h(x)=exp(−c x^p), c,p>0, the same bounds hold with γ=1/p. Thus exponential and slower stretched-exponential occupations achieve exponent 1/2. Faster stretched powers still give a positive exponent, not generally determined here. For h(x)=exp(−exp(x)) the exponent is zero despite unbounded support. The rates refer to N raised to an exponent up to o(1), not constant-factor parametric precision.

## STT2 · PROVED · Read one imaginary coefficient using one dark probe

Write A for the aperture background covariance and H for the excess. For real rows x,y let J(x,y) be the signal minus blank normally ordered coincidence after removing known gain. This is defined for nonorthogonal input rows because the actual output modes are orthogonal after vacuum completion. Set

    P(x,y)=−[J(x,y)−A_xx H_yy−A_yy H_xx+2 Re A_xy Re H_xy]/2
          = Im A_xy Im H_xy − U(x,y)/2.

Here U is the excitation-only normally ordered four-field moment. The expansion follows as in RCE1 by multilinearity, with no assumption on the excitation fourth moment. Singles and real polarization give all required real H entries. Known A includes its real part, which need not be scalar now.

Let u be a real probe with band-projection norm δ, and v another real row. All rows have uniformly bounded norm. Define

    Q(y)=P(a+u,y)−P(a,y)−P(u,y)
        = L(y) Z(y)+O(δ),
    L(y)=Im A_uy,    Z(y)=Im H_ay.

The other cross term has H_uy and each remaining excitation-only monomial contains u, hence the uniform error by CAR. Every displayed P evaluation costs a fixed number of settings and blanks, each estimating bounded means with expected error O(N^(−1/2)) under balanced allocation and fixed row scaling. To divide without assuming L(b) small, if |L(b)|≥|L(v)| use Q(b)/L(b). Otherwise use

    [Q(b+v)−Q(b)−Q(v)−L(b) Q(v)/L(v)] / L(v).

This yields error O((δ+N^(−1/2))/|L(v)|) for Z(b). The choice depends only on known background and controls.

## STT3 · PROVED · Sign-definite response

Fix a real smooth nonnegative unit-integral bump φ supported in (−1/8,1/8). For even n use g(t)=φ(nt), v=g'/n and u the centered nth finite difference of g with spacing 1/(2n), divided by 2^n and with overall sign chosen to give Fourier multiplier sin^n(ω/(4n)). Supports lie strictly inside I. The difference coefficients have absolute sum one, so the first two derivatives of all rows are bounded by O(n²) and their values by O(1). The injection band norm δ of u is ≤C(3/(4n))^n. With the unitary Fourier transform,

    |L(v)| = ∫₀^∞ h(x) (x/n) sin^n(x/(4n)) |ĝ(−x)|² dx.

The derivative contributes a pure imaginary multiplier with constant sign on the occupied half-line. Even n prevents cancellations at all depths. For x≤n the bump transform has magnitude ≥c₀/n by its positive real part. For 0<B≤n integration on [B/2,B] gives

    |L(v)| ≥ c₁ inf_[B/2,B] h · B² n^(−3) (B/(16n))^n.

The previous fixed-gain argument needs a polynomial adjustment for these rows. Scale all requested row columns by κ/n² for small fixed κ. In [DR1](../phase-005-detector-response/CAPTURE.md) notation the two-row column R then has value and first two weak derivatives bounded by O(κ), and I−∫ RR* ≥ I/2. The real terminal ODE there applies without equal norms or orthogonality: differentiation gives WW*=I−∫ RR*, so W inverse stays bounded and the solution extends over the aperture. Differentiating the ODE once bounds W' and W'' by O(κ²). Thus coupling W inverse times R and its first two derivatives are O(κ), meeting both drive and slew caps after the fixed first-order response inversion. All endpoint values and slopes vanish. Dividing measured coincidences by the fourth power of row scaling costs O(n^8) in sampling error, already sufficient. This permits small fast oscillations, not a fixed spectral cutoff on the drive.

Take n an even integer within two of log N/(2 log log N). Then δ≤N^(−1/2+o(1)). For sharp depth with positive γ take B=min(W_N,n), so log B/log log N tends to min(γ,1). For stretched powers take B=min(n,n^(1/p)), paying exp(−O(n)) for occupation. Substitution proves the lower bounds on E_N. For oscillating depths the same estimates apply on subsequences with positive lower ratio. A bounded constant estimator suffices for the trivial zero lower exponent.

## STT4 · PROVED · Total-degree converse

The universal upper exponent 1/2 follows from OSR4 by granting source labels. For the sharper converse suppose along a subsequence the occupied covariance on I is generated by h on [0,W] plus a tail of trace norm O(N^(−2)), and log(2+W)/log log N tends to γ<1/2. The following refinement avoids paying for two independent degrees n in FSR3.

Let g_j(ξ) be the weighted moment representative in FSR3 of order j for evaluation at −ξ, g_(−1)=0. Put d_j=g_j−g_(j−1), with ξ suppressed, and R now the band restriction operator. For D=C(2+W), increasing the absolute C as needed,

    ||d_j|| ≤ D^(j+1),     ||R d_j|| ≤ D^(j+1)/j!.

The latter follows by cancellation through j−1 and Taylor remainder on the fixed positive band, absorbing constant powers in D. The sum of R d_j converges to the plane wave at −ξ by the FSR3 error at each fixed W. Use the signed Hermitian source matrix

    S = ∫₀^W h(ξ) Σ_(j+k≤n) |d_j(ξ)〉〈d_k(ξ)| dξ.

It has trace norm ≤W(n+1)(n+2)D^(n+2). The local approximation error in trace norm is bounded by

    O(N^(−2)) + W D² Σ_(l>n) (2D)^l/l!,

by summing the omitted products. In particular, for n within one of log N/log log N the series is bounded by twice its first term eventually since D=o(n). Set B_n=(2+W)^n, a scalar in this section. Then ||S||₁≤B_n exp(O(n)) and the error is at most O(N^(−2))+B_n exp(O(n))/n!.

Use the same signed C_n with local kernel H_n as in FSR3, of trace cost exp(O(n)) and real single-count error exp(O(n))/n!. Repeat FSR4 with signed pair block −L_S(C_n), compensating its one-body reduction and trace. Positivity of S itself is unnecessary. The trace cost of the entire perturbation is at most B_n exp(O(n)). Divide its positive and negative parts by a common B_n exp(C₂ n) with C₂ sufficiently large, padding both by the same vacuum mass. The local pair cancellation then leaves each real pair outcome difference bounded by O(N^(−2))+exp(−n)/n!, choosing C₂ to dominate all fixed exponential factors.

For transcript variation to vanish choose more precisely n=ceil((1+3 log log log N/log log N) log N/log log N) instead of the preliminary scale above. All bounds still apply since n is asymptotically equivalent and D=o(n). Now log(n!)≥n(log n−1)>log N eventually. The adaptive coupling argument gives vanishing total variation and target separation at least const/(B_n exp(C₂ n))=N^(−γ+o(1)). This proves the converse on the subsequence. In particular a lower depth ratio of zero rules out every uniform positive exponent.

For stretched powers choose W=(4 log N/c)^(1/p). The tail trace is its integrated occupation divided by 2π and is O(N^(−2)) by splitting the exponent in half and integrating the remaining fixed density. For the double exponential take W=log(4 log N) by the same argument. These cutoffs are proof devices and do not modify the field algebra.

## Limits

The background profile and transfer are known. The supplied real probe design does not show good constants at any fixed laboratory budget. The missing factor of two in the intermediate exponents may involve rare outcomes, since the converse couples raw probabilities and the construction uses absolute sampling error. No lower statement here applies to extra simultaneous counters, an independent reference, or unrestricted complex control. The gradual occupation is not a thermal equilibrium assumption. Independent proof and priority review remain open.
