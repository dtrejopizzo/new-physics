# Thermal inversion as a sharp aperture continuation problem

## Record check
[2309](../phase-2309-heralded-pair/LAW.md) bounds filtered transmission and gives the actual attempt law. [Screen](bibliography/) remains preliminary. The endpoint summation and equal-flag adversaries below refine the initial continuation design.

## TI2310A · CONDITIONAL · Variables
Retain the full 2309 instrument and source class. Specialize both rails to the same known Fermi occupation 1/(1+exp(ω/θ)), θ>0 in units ℏ/T (thus θ=k_B temperature times T/ℏ). Assume finite fixed θ. Translate the aperture to I=(−1/2,1/2). Let T₀ restrict the positive-frequency line space to I and Q=T₀⊗T₀. Write h for one-rail hole multiplication and H=h⊗h. Denote the normalized gated bare and filtered targets by τ and τ_H. Use half trace distance d. This is an inverse question about the incoming preparation parameter, not a measurement of imaginary time.

## TI2310B · PROVED · Sharp deterministic exponent
For any two admissible sources, with constants allowed to depend on θ,

    d(τ,τ') ≤ C d(τ_H,τ_H')^α,      α=arctan(θ)/π.

No larger Hölder exponent works uniformly, even for pure product inputs with identical success frequencies. This does not assert a matching statistical rate. At exactly zero temperature the filter is identity on the positive subspace and the exponent is one. The positive-temperature statement concerns arbitrarily small errors at each fixed θ.

## TI2310C · PROVED · One-rail estimate
With synthesis exp(iωt), h^−1=1+exp(−yω), y=1/θ. Hence T₀h^−1 f(t)=f(t)+f(t+iy), where the second term is the absolutely convergent Fourier integral by Cauchy-Schwarz. Let

    W(z)=(1/(π i)) ∫_I (s−z)^−1 ds.

Its real part is the Poisson integral of the indicator, between zero and one with boundary values one inside and zero outside except at endpoints. At z=t+iy it equals
    [arctan((1/2−t)/y)+arctan((1/2+t)/y)]/π.
It has minimum α at the endpoints and exceeds α by at least c_y dist(t,∂I) on I, by strict monotonicity on either side of zero and nonzero endpoint slope.

For b≥0 multiply the analytic extension by exp(bW). Its value at t+iy has modulus bounded by C_y times the L² norm of the boundary product. Indeed for smooth compact positive Fourier data the Cauchy integral formula on the upper half-plane gives this by Cauchy-Schwarz on the kernel (s−t−iy)^−1. The multiplier is bounded by exp b, small endpoint indentations vanish and integration by parts gives decay on the outer arc. Approximate general data in L², using bounded boundary multiplication and continuity of evaluation at height y. Thus

    |f(t+iy)| ≤ C_y exp(−b Re W(t+iy)) (||f|| + exp(b)||T₀f||).

This also proves injectivity of T₀ by sending b to infinity when T₀f=0 and using Fourier uniqueness on the shifted line (the estimate holds at every real t).

Put D=|T₀|, a positive injective contraction. For f_k in its spectral shell (exp(−k−1),exp(−k)] take b=k and apply the display to D^(−α) f_k. Its shifted value is bounded by C_y exp(−c_y k dist(t,∂I))||f_k||. Thus the squared L² norm of a finite shifted sum is bounded by

    C_y Σ_{k,l≥0} ||f_k|| ||f_l||/(1+k+l) ≤ C'_y Σ_k ||f_k||².

For the second inequality use weights w_k=(k+1)^−1/2. Splitting at l=k shows Σ_l w_l/(1+k+l)≤C w_k by integral comparison, then use weighted AM-GM. The unshifted T₀D^(−α) is bounded by polar decomposition. Extending from finite shells by density proves T₀h^−1=B_y D^α for a bounded B_y. Inverse powers above act only on finite shell sums.

## TI2310D · PROVED · Trace norm and normalization
Let X be the difference of HρH and Hρ'H each divided by its own gated trace. Its trace norm is uniformly bounded by 2309C. Write E=D⊗D. Polar decomposition gives ||EXE||₁=2d(τ_H,τ_H'). For 0<a<1,

    ||E^a X E^a||₁ ≤ ||X||₁^(1−a) ||EXE||₁^a.

To see this, truncate to E≥ε, test the complex powers E^z X E^z there against any contraction under trace and use the strip maximum principle. On each boundary imaginary powers are unitary, giving the two displayed endpoint bounds. Explicitly divide the scalar function by the geometric interpolant of the bounds enlarged by a positive constant, multiply by exp(δ(z²−1)), apply the rectangle maximum principle and send height to infinity, then δ and the enlargement to zero. Take trace duality and remove the truncation by strong convergence on trace-class factors. By C the bare difference before final normalization equals (B_y⊗B_y) E^α X E^α (B_y⊗B_y)*. Each resulting positive term has trace at least 1/2 by the bare transmission floor and filtered trace ≤1. Normalization costs only a constant. This proves the upper bound with a single exponent, not its square.

## TI2310E · PROVED · Equal-flag counterfamily
Use g(t)=√(a/π)/(a−it) with a=1/10 as in 2295D after centering. For integer m define

    p_m(z)=(z²−1/4)/(1−iz)^4 exp(−mW(z)),   u_m=h^−1 p_m.

The boundary function p_m has positive frequency support: close the Fourier contour for negative frequencies upwards, using bounded exponential modulus and quadratic decay. For the shifted-line Fourier identity translate the contour by iy, with the same endpoint indentations, obtaining the multiplier exp(−yω). On the boundary ||p_m||≤C and ||p_m'||≤C(1+m) since the two endpoint zeros cancel the simple poles of W' and both one-sided traces vanish there. Thus ||u_m||≤2C and ||u_m'||≤C'(1+m). Reflection t↦−t conjugates all these profiles and g, so inner products between them, also after real frequency multiplication or symmetric gating, are real.

Take first-rail inputs f± proportional to g ± i κ u_m/m and a common second g. The normalizers coincide, as do the hole expectations and therefore success probabilities. A fixed sufficiently small κ>0 ensures the source energy and transmission constraints uniformly by the strict baseline slack and the norm bounds. Schmidt sum is one. The filtered first-rail perturbation on I is O(exp(−m)/m) in norm. Its baseline is nonzero, giving that same upper bound on filtered distance.

In contrast u_m on I equals p_m(t)+p_m(t+iy). The shifted rational prefactor has modulus bounded below near either endpoint. On an endpoint interval of length 1/m the real part of W is ≤α+C_y/m, so the shifted norm is at least c_y exp(−αm)/√m. Its overlap with bounded g is O_y(exp(−αm)/m) by the distance bound in C. The unshifted part is exponentially smaller. Projecting perpendicular to the gated g therefore retains at least c'_y exp(−αm)/√m for large m. For vectors v±i w the wedge norm is 2||v|| ||w_perp||, and division by the two norms gives their pure-state distance by the two-vector Gram determinant. Consequently bare distance is at least c''_y exp(−αm)/m^(3/2). Comparing exponential orders proves sharpness in B.

## TI2310F · PROVED · What finite records imply
From the 2309 estimator one can select a feasible filtered target within n^−1 of the best trace fit from a countable dense subset of feasible images (trace class is separable, choose one preimage per element and the first adequate index). Triangle inequality, B and concavity give expected bare error O(n^(−α/10)). This is a statistical existence bound, not an efficient algorithm.

Conversely restrict to ideal gain and the product family E. Given success, the first bit probability is the blank mean plus η|⟨v,h f±⟩|²/⟨f±,h f±⟩ by 2309B, with v a gated capture row. The denominator is identical and at least half. Square roots of these probabilities differ by O(exp(−m)/m) by the Euclidean norm inequality, uniformly in settings. Complement square roots obey the same bound by the action cap. Conditional on success the product preparation factors across rails on even events, and the other rail, flags, ignored failures and blanks supply no difference. Thus per-block squared Hellinger distance (one minus affinity) is O(exp(−2m)/m²). Multiplying conditional affinity bounds recursively along common histories gives total squared Hellinger at most n times this amount even adaptively. Total variation is bounded by twice the Hellinger distance by Cauchy-Schwarz. With m=ceil((log n)/2) total variation tends to zero. Integrating the distance triangle over common records yields minimax risk at least

    c_y n^(−α/2) (log n)^(−3/2).

Hence no temperature-independent positive power is valid over all fixed positive temperatures in this model. The two statistical exponents do not match.

## TI2310G · NUMERICAL · Scope
The [control](checks/control.py) checks finite weighted row sums and exponent comparisons. It does not certify the analytic continuation constants.

## TI2310H · OPEN · Next
Determine whether direct estimation of the continuation-sensitive low-dimensional components improves the upper power, rather than applying the worst deterministic modulus to the entire noisy density. No novelty or laboratory claim.
