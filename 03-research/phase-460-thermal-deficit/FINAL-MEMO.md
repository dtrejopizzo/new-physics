# CLOSED · Thermal subtraction at a fixed energy cut

## Record check

[459-1](../phase-459-spectral-tightness/FINAL-MEMO.md) reopens for a thermal input. [Search](bibliography/). Priority OPEN. The hot variational check was added after deriving the response. The measurement is a signed change in expected particle number with a common energy threshold. It is not a variance or a count of all initially empty orbitals.

## THD1 · PROVED · Finite subtraction before the continuum limit

Keep the single fixed compact [ESC1](../phase-454-edge-scattering/FINAL-MEMO.md) cascade, including arbitrary finite rank, independent register covariance 0≤S≤I, and real energy line. Use thermal occupation f(x)=1/(1+exp(x/θ)), temperature θ>0 in the energy units of the code, chemical potential zero. At θ=0 take the negative half-line indicator. Let K_ν(x,y), U_ν(x) now denote the energy kernel and row, and D_ν=I−K_ν. Define Δ as the limit of the trace of the compression of

    f − D_ν f D_ν* − U_ν S U_ν*

to [−R,0] as R tends to infinity. Neither infinite background count is traced separately. Each compressed difference is trace class: the terms linear in K factor through the finite time support with Hilbert–Schmidt Fourier restrictions on both sides, and products of two Hilbert–Schmidt factors and finite-rank terms are trace class.

Using K_ν+K_ν*=K_ν K_ν*+U_ν U_ν* from row unitarity and cyclicity on the finite band, since the band projection commutes with f, yields

    Δ = ∫_{x<0} ∫ (f(x)−f(y)) |K_ν(x,y)|² dy dx
        + ∫_{x<0} U_ν(x) [f(x)I−S] U_ν(x)* dx.

Absolute integrability follows from the Hilbert–Schmidt norms. This defines the signed excess by background subtraction, with positive sign for depletion. At zero temperature it equals ESC1 holes. At positive temperature the integrands need not be positive. The formula needs only the stated input covariances and vanishing initial cross terms.

## THD2 · PROVED · Thermal spectral weight

For the intensity a of ESC2 and each fixed θ,

    lim_{ν→∞} ν² Δ = C_θ(a)
    = (1/(4π²)) ∫₀^∞ 2θ log cosh(h/(2θ)) |â(h)|² dh.

At zero temperature replace the weight by h. Convergence in absolute difference is uniform over S and even over θ≥0 for this fixed envelope.

Proof. As in ESC2 the Fourier derivative identity gives

    2πi(x−ν) K_ν(x,y) = â(x−y) + R̂(x−ν,y−ν),

where the regular derivative R is square integrable. On x<0 the scaled regular contribution in the norm weighted by |f(x)−f(y)| is bounded by the L² tail of R̂ on first frequency below −ν. For fixed h=y−x, the integral over all x of |f(x)−f(x+h)| is |h| by monotonicity and the boundary values. For uniform convergence of the diagonal factor ν²/(x−ν)² to one we must also control x far below zero. At arbitrarily high temperatures the absolute-weight estimate alone does not give this. Instead combine opposite shifts before taking the limit.

For h>0 let d_h(x)=2f(x)−f(x+h)−f(x−h). On x<0 it is nonnegative because −f′ is even and decreasing in absolute argument, so the drop to the right exceeds the drop to the left. At θ=0 this follows directly. Integrating with a lower cutoff and translating the two shifted integrals gives

    ∫_{x<0} d_h(x) dx = ∫₀^h [1−2f(s)] ds = 2θ log cosh(h/(2θ)).

The boundary terms at minus infinity cancel. Since a is real the diagonal integral pairs these two shifts with exactly the same factor at x. For 0≤θ≤M the mass below −L, L>h, is ≤h exp(−(L−h)/M) by dropping the negative shift contribution and telescoping the positive one. On [−L,0] the relative weight error is at most 2L/ν. For θ>M the entire mass is ≤h²/(4M) by tanh z≤z. These estimates give uniform convergence for each h, dominated by h|â(h)|², integrable by H¹ regularity. The mixed term vanishes by Cauchy–Schwarz with the absolute weight bound above. Finally the scaled register contribution is bounded by the Fourier derivative tail of U as in ESC1 independently of S. This proves the claim. Uniform absolute convergence does not imply relative accuracy when C_θ is small.

In particular averaging the sharp coefficient over shifted edges would give the wrong fixed-threshold answer. That operation moves both the input edge and the output threshold together.

## THD3 · PROVED · Ordered thermal limits

For nonzero a the coefficient is positive and strictly decreases with θ, by the integral of tanh(s/(2θ)). As θ decreases to zero it increases to ESC2. As θ increases to infinity,

    θ C_θ(a) → ‖a′‖²₂/(128π⁴).

Indeed θ times the weight tends to h²/4 and is bounded by it. Use Plancherel and reality. At action A on length D the derivative norm squared is at least 12A²/D³, by integration by parts against the centered coordinate and Cauchy–Schwarz. Equality in that inequality requires the parabolic intensity 6A t(D−t)/D³ on [0,D]. Its square root is not Lipschitz. This is a statement about the ordered hot coefficient, not an optimizer at an arbitrary finite θ.

The [check](checks/) verifies the fixed-cut telescoping identity for 270 discrete profiles and the polynomial fixture of ESC4. The [receipt](experiments/thermal.txt) gives hot coefficient 2/(105π⁴) for that fixture. No numerical experiment or physical temperature is assumed.

## OPEN

Determine the optimal intensity at intermediate temperature and whether resonant occupied controls can defeat uniformity over a family. The fixed-frame measurement still requires finite-carrier and detector calibration. No single-shot noise conclusion follows from this signed mean.
