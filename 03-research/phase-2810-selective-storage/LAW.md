# Selective periodic storage
## Record check
[Screen](bibliography/), [deformed witness](../phase-2809-plane-deformation/LAW.md), [feedback](../phase-2804-lorentzian-bank/LAW.md). Reopen 2809-7 by approximating the inverse-filtered readout directly. Period, truncation, rounding and variance margins were selected during analysis.

## PS2810A · CONDITIONAL · Contract
Keep PD2809A, including its ideal terminal contraction and the full connected clock [−32,33]. Set b=3.5 as an upper bound, a=3b²/4, c=b²/2, λ=a+c, η=.8, ω=11.5. Work in the rotating representation, restoring ω in the physical Hamiltonian. Let v be any unit combination of the PD2809 columns after orthonormalization and multiplication by exp(iωt), zero outside [0,1]. Then ||v'||≤7. No additional port or drive is allowed.

## PS2810B · PROVED · Bank and feedback
Set L=36, ν_n=2πn/L, τ=tanh(aL/2) and

    μ_n=2aτ/(L(a²+ν_n²)).

Summing Fourier coefficients of the periodized exponential gives k(t)=Σ μ_n exp(−iν_n t)=τΣ exp(−a|t+jL|). Thus k(0)=1 and the weights sum to one. Keep |n|≤N=160000, diagonal drift frequencies ω+ν_n and port entries b√μ_n without renormalizing. Its norm is strictly below the cap. Write k_N for the truncated sum.

For input h in rotating coordinates the bank is freely driven by r=h−B*x/2 in the notation of LB2804B (B* denotes adjoint). Therefore h=(I+K_N)r, where K_N integrates c k_N(t−s) over past s in the clock. Its Hermitian part is positive by the finite Fourier sum. The inverse exists by the Volterra series and is contractive, also for the adjoint. Terminal free amplitudes are b√μ_n times integrals of exp(iν_n t)r(t), up to known phases. Thus a periodic test function with coefficients w_n in exp(−iν_n t) can be read against r at squared row cost Σ|w_n|²/(b²μ_n) after truncation. The same formula for every combination controls the joint terminal norm.

## PS2810C · PROVED · Terminal rows
Periodize v. Use as free test the Fourier truncation of

    w(t)=√η [v_per(t)+c∫₀^∞ exp(−as)v_per(t+s)ds].

The multiplier is √η(1+c/(a+iν_n)). Parseval bounds row cost by η(λ²+||v'||²)/(2ab²τ). The replay checks LB2804E raw slack above .001 I and raw Gram below 2I. Hence ||v'||²≤5b⁴/16−.0005. Since 1−τ≤2 exp(−aL)<10⁻¹⁰, this cost is below one. The map from the two output coefficients to rows is linear. A passive terminal contraction therefore suffices.

## PS2810D · PROVED · Free-test error
For Ω=27900 below the first omitted angular frequency, integrate v twice by parts on its support. The derivative endpoint sum is below 38 and the interior second derivative norm below 900. Indeed the [checks](checks/control.py) use the CL2792B derivative formula and curvature form on the raw columns, whose Gram exceeds I. The endpoint norms before carrier rotation are below 19 each and curvature norm below 322. Rotation leaves endpoint derivative magnitudes unchanged, and the original first derivative norm is at most 7+ω. Thus the second derivative costs at most 322+2ω(7+ω)+ω².

In one period the omitted v norm is bounded by

    38/√(3πΩ³)+900/Ω² < 4·10⁻⁶.

For the endpoint term sum both signs using Σ_{n>N} n⁻⁴≤1/(3N³) and 2πN/L>Ω. For the interior term use Parseval. On the tail √η(1+c/Ω)<1 bounds the multiplier modulus. The clock covers less than two periods, costing at most √2 in norm.

## PS2810E · PROVED · Feedback error
The periodized v itself coincides with v on the clock. In w the next future copy begins at 36, so its integrated contribution in clock norm is at most √65 c exp(−3a)/(1−exp(−aL)). For the actual v, future differences lie in [0,33]. Replacing the exponential there by k costs at most √65 c times

    1−τ + 2 exp(−3a)/(1−exp(−aL))

by ||v||₁≤1. Together these errors are below 10⁻⁹ (a>9 and exp(27)>10¹¹).

The remaining kernel tail has a periodic primitive vanishing at zero by paired frequencies. Its squared norm on one period is L Σ_{|n|>N} μ_n²/ν_n² ≤4a²/(5πΩ⁵) by integral comparison. Integrate by parts against v(t+s) on future s. The boundary terms vanish at zero and the end of the clock. For each fixed input time in [0,1], translating the primitive over earlier clock times spans at most 33 units. Minkowski and ||v'||₁≤7 therefore bound this contribution by 7c times the primitive norm, below 10⁻⁸. Applying the adjoint inverse in B to the combined discrepancy gives operator error below √2·4·10⁻⁶+1.1·10⁻⁸ < 6·10⁻⁶. This bound includes both guards for every unit output combination. It is an operator bound, not a combined Hilbert–Schmidt guard certificate.

## PS2810F · PROVED · Calibration after symmetry loss
Contraction and TR2772C give per-endpoint count total variation at most h=24·10⁻⁶ from the operator error, including rejection. The ternary mean remains affine in incident coherence with a possible common intercept, removed by the pilots. Its slope changes by at most 2h since each endpoint expectation moves by at most 2h. Increase the PD2809 upper slope by 2h, decrease the lower command slope by 2h and increase P by h. Nonzero probabilities now exceed .066 and can differ by at most 2h. The atom bound .013 persists. With X,Y as in PD2809D, |μ−ν|≤gap=2(.051+.000048)·.16+4h because of the intercept. Also μ+ν=2βL.

For the paired covariance argument replace Y temporarily by a ternary of the same mean with X's nonzero mass. This is possible since the absolute means are below .052. Total variation costs at most 2h. Center f at zero. The function (X−Y)f(X+Y) is bounded by one and |f|≤2, so the centered covariance error is at most 2h(2+4gap). The previous smoothing argument then applies. Pilot variance still uses the mean-square lower bound from μ+ν. This avoids multiplying single-shot error by the trial count.

## PS2810G · NUMERICAL · Decision
The [replay](experiments/control.txt) checks all dimension and moment estimates and propagates F through PD2809E. The 320001-slot bank has angular peak below 28000 in inverse aperture units and zero internal slew. The same 100000-shot protocol clears .002028031 and hence the exact sine obstruction. At 2 ps the peak bound corresponds to about 2228 THz in cycles per second. This is a sufficient construction, far from a hardware demonstration. OPEN — reduce the spectral cost by smoothing endpoint derivatives while preserving calibration and pricing any aperture spill.
