# Returning a detuning line to rest while retaining its phase
## Record check
[GOP2](../../02-foundations/ORBITAL-ACTION.md) reopened with command slew. [BRK1](../phase-205-braked-loading/FINAL-MEMO.md) remains the interval obstruction. [PS2662F](../phase-2662-phase-speed/LAW.md) reopened with a physical phase actuator. [GS](bibliography/). Priority open.

## DR2663A · CONDITIONAL · Interface
Keep the calibrated continuous ball of PS2662. Only real signed remote capture envelopes are programmable. During one prescribed dark gap of length T the coupling vanishes and the stored annihilator evolves by c′=−iωc. The detuning satisfies ω′=r(u−ω), with unknown fixed r among m distinct positive rates r_j. One common absolutely continuous command obeys |u|≤P_d, |u′|≤S_d, and u and every ω start and end at zero. Outside the gap detuning is zero. Units are angular frequency for u, inverse time for r, angular frequency per time for S_d. Assume coherent storage, no independent phase jump, and no irreversible dephasing during the gap. Work with T≤2P_d/S_d so the peak follows from both endpoints. The capture slew in SA2661 is separate. The integrated detuning rotates the earlier row relative to the later row by its negative, because all remaining damping factors are real.

## DR2663B · PROVED · Exact finite-rate variational law
Put v=u′/S_d. The endpoint conditions are precisely orthogonality of v on [0,T] to 1 and each exp(r_j t), by integration by parts in the convolution for ω(T). Integrating the line equation shows the same phase ∫ω=∫u=−S_d∫t v for every rate. Thus the maximum absolute phase is

    Φ_m = S_d T² dist_L¹ on the unit interval (x, span{1,exp(r_j T x) : 1≤j≤m}).

Indeed subtract any span element to bound the pairing with |v|≤1. A best approximant exists by finite dimensionality and coercivity in function norm. Its residual is analytic and not identically zero (differentiate twice and use linear independence of distinct exponentials). Its zero set has zero measure. Differentiating the absolute integral in every span direction by dominated convergence gives orthogonality of the residual sign. Either sign orientation provides a feasible derivative attaining the bound. The command is obtained by integration. Intermediate phases follow by scaling.

## DR2663C · PROVED · One pole
For τ=1/r the optimal derivative signs are +,−,+ with switches at a and a+T/2 where

    a=τ log((1+exp(T/(2τ)))/2)=T/4+τ log cosh(T/(4τ)).

They lie inside the gap. The durations cancel the constant moment, and the exponential integral vanishes since 2 exp(a/τ)(1−exp(T/(2τ)))+exp(T/τ)−1=0. Interpolate t by c+d exp(t/τ) at both switches. The coefficient d is positive, so the residual is strictly concave and has the opposite sign pattern, certifying optimality. Integrating the derivative gives

    Φ₁ = S_d T(a−T/4) = S_d T τ log cosh(T/(4τ))
       = S_d T³/(32τ) + O(S_d T⁵/τ³).

The remainder follows by bounded fourth derivative of log cosh on [−1,1]. This differs from GOP2 because the command itself must ramp and return to rest.

## DR2663D · PROVED · Price of simultaneous reset
With fixed rates and n=m+1,

    Φ_m = S_d T^(m+2) [ (∏ r_j)/(4^n n!) + O(T) ].

To see this interpolate exp(zTx) in z at 0,r₁,…,r_m by a polynomial of degree m, then take its derivative at zero divided by T. The result is in the span of B. Subtraction from x cancels all powers through degree m in the exponential series. The degree n interpolation error for z^n is z∏(z−r_j). Hence the residual divided by T^m is (−1)^m(∏ r_j)x^n/n! plus O(T) uniformly, by the uniformly bounded exponential tail at the fixed nodes.

The approximating spaces have bases converging uniformly at O(T) to 1,x,…,x^m: use order k divided differences at the first k+1 nodes multiplied by k!/T^k, by the same series cancellation. The minimum L¹ norm over unit coefficient vectors in the limiting basis is positive by compactness and independence. Thus best approximation coefficients of bounded targets remain uniformly bounded in these bases. Transferring them in both directions changes the distance by O(T).

The monic polynomial of degree n given by 4^(−n) U_n(2x−1), with U_n(cos t)=sin((n+1)t)/sin t, has L¹ norm 4^(−n) by substitution. Its leading coefficient follows by the sine recurrence. Its sign annihilates every lower degree polynomial: after substitution the test becomes a combination of sin(kt), 1≤k≤n, against sign sin((n+1)t). These integrals vanish by odd extension to a full period and translation by 2π/(n+1). This proves the monic minimum by the same sign certificate as B. The expansion is for fixed finite m, not uniform in pole uncertainty. Exact rest on a rate interval forces v=0 by analyticity of its exponential moment and polynomial density, as in BRK1.

## DR2663E · PROVED · Consequence for paid inference
Let the gap shrink around a fixed interior cut of J with a fixed open left and right subinterval outside it. Keep the uniform positive screen bounds of PS2662. The vectors W(t,s) there still span for t on the left and s on the right. A vector annihilating all such evaluations gives proportional analytic profiles on the left by fixing one s with U(s) nonzero. Thus remote probes can use the two bumps of PS2662C, one on each side, with common relative phase min(Φ_m,π/2). The cross response is proportional to its sine and same-side terms vanish. The uniform row lower bound follows by the same narrow fixed bump approximation. Conversely any allowed remote row is real up to one phase on each side, so its response is O(min(Φ_m,1)). The short-arm strategy is still available with a single remote subinterval and no detuning. PS2662D's paid affine fit and adaptive relative-entropy bound now give, in the same dimensionless time convention,

    minimax squared risk = Θ(min(b²,1/[N(h⁴+min(Φ_m²,1))])).

Here h is the independent short reference duration, not the dark gap. At one pole the remote contribution scales as T⁶. The result requires exact rest for every candidate with one fixed robust waveform per chosen setting, without first identifying the pole. It does not apply to unrestricted adaptive line identification, residual tails, independent quadratures or dissipative storage.

## DR2663F · NUMERICAL · Enclosures
[Checks](checks/), [results](experiments/control.txt). For τ=S_d=1 and T=1 the phase lies between 0.030929803620 and 0.030929803621 radians. No device constant was inferred.
