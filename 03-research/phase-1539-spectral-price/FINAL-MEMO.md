# CLOSED · The spectral cost of a protected switch
## Record check
[Screen](bibliography/). DERIVED. Reopen 1538-5 with positive allowed tail. The clipped equation, example and comparison beyond the sign boundary are post-design. Keep [1538](../phase-1538-switch-cap/FINAL-MEMO.md) including arbitrary public preset, drift-free pair, idle endpoints and linear score cost eight. Charge the maximum over settings of the protected vector-drive tail

    Q(u) = ∫_{|ω|>B} |∫₀ᵀ u(t) exp(−iωt) dt|² dω/(2π).

Here B is angular frequency, u is zero outside [0,T]. Q has units inverse time. Conversion to joules requires a transducer law. This is neither a spectrum of the electron state nor a bound on the full pulse train.

## SP1539A · PROVED · Reduction against arbitrary rotation axes
Write a=arccos(−1/4)/2, E(t)=min(St,Ω,S(T−t)), A=∫E. If A<a the target is impossible by 1538 C. Otherwise, for 0≤BT≤π the exact minimum worst-setting tail equals

    q(a)=min ⟨f,(I−K)f⟩,   0≤f≤E, ∫f=a,
    K(t,s)=sin(B(t−s))/(π(t−s)),    K(t,t)=B/π.

By Plancherel and integration over the band Q is this quadratic form componentwise. K is compact positive and its norm is less than one. Otherwise compactness gives a nonzero eigenfunction at one with zero tail, impossible by the analytic continuation argument of 1538 E. In the stated range the kernel is pointwise nonnegative. Replacing u by |u| therefore cannot increase Q by the dot product inequality. Any optimal-cost design requires the supremum of angular displacements at least 2a by 1538 C, hence pulse area ∫|u| at least a in the supremum. Scaling down to a gives the lower bound for an attained maximum. For approaching maxima use compactness of bounded Lipschitz norms on [0,T] and continuity of the form, then scale the limiting norm. Conversely any minimizer obeying the slew bound can be applied about a fixed geodesic axis to each rim point of 1538 C with the pole left idle. This meets the bound. The missing derivative constraint in the displayed minimum is justified next.

## SP1539B · PROVED · Exact pulse equation
For A=a necessarily f=E. Otherwise there is a λ>0 with

    f(t)=min(E(t), λ+(Kf)(t)),   ∫f=a.

Indeed for each λ≥0 the clipped map on the closed nonnegative box is an L² contraction of factor ||K||. Iteration from zero stays nonnegative. Its fixed point depends continuously on λ by the contraction estimate, is zero at zero and equals E at λ≥max E. Hence some λ attains the area. For every competitor h in the box of equal area,

    ⟨(I−K)f,h−f⟩ = ⟨(I−K)f−λ,h−f⟩ ≥ 0,

since the integrand vanishes off the upper contact set and both factors are nonpositive there. Strict positivity of I−K proves uniqueness. Differentiating the cosine integral for K gives |(Kf)'|≤B²a/(2π)≤πS/8 since a≤ST²/4. Thus the clipped solution is S-Lipschitz and feasible. A computable contraction factor for BT<π is BT/π by the uniform kernel bound. At equality use the maximum row integral, strictly below one by continuity and strict sinc loss away from the diagonal (Cauchy–Schwarz against the positive kernel bounds the operator norm by that maximum). The equation retains the full continuum.

## SP1539C · PROVED · What survives a sign change
At A=a the envelope price Q(E) is exact for every finite B. Indeed a pulse attaining displacement 2a must traverse a shortest spherical arc since its length cannot exceed 2A. The endpoints are non-antipodal, so the path follows the unique great-circle segment monotonically. Its angular velocity has no component parallel to the instantaneous pulled-back direction because the speed bound is saturated. More explicitly, for propagator U the pulled-back projector is U* P U, and the body-frame generator U* (u·σ) U has vector perpendicular to that direction and parallel to the fixed normal of the arc almost everywhere at positive speed. Thus U solves a right-generator equation with a single fixed axis, so the lab generator has that same axis and magnitude E. Compactness of vector controls and continuous dependence of U (integrate the difference in the interaction frame) handle limiting maxima. Conversely the rim design attains this price.

For BT>π with slack, monotonicity in B gives the upper price at π/T. The general lower bound (1−||K||)a²/T follows by Cauchy–Schwarz. The norm replacement proof itself fails. Choose two disjoint narrow smooth positive bumps at separation in (π/B,min(T,2π/B)), scaling to obey both caps. Opposite signs give strictly lower Q than equal signs because the cross kernel is negative. Their terminal actions can differ, so this does not decide fixed-target optimality.

## SP1539D · PROVED · A slack-time certificate
Use x=t/T and f(t)=a h(x)/T. Set BT=2, ΩT=2a, ST²=16a/3. In these normalized variables take h=min(4/3,16x/3,16(1−x)/3). This unit-area trapezoid is the convolution of uniform densities of widths 1/4 and 3/4 starting at zero. Let K now denote the normalized kernel with cutoff 2. Against every feasible unit-area p, the inner product of h−4/3 with p−h is nonnegative by ramp contact. Subtract the constant (Kh)(1/2) from Kh using equal areas. By symmetry and |(Kh)''|≤8/(3π), the residual is bounded pointwise by 4(x−1/2)²/(3π). Its squared norm is ≤(4/(3π))²/80. Expanding the quadratic form and minimizing the resulting scalar quadratic in ||p−h|| yields

    Q(h) − (4/(3π))²/[80(1−2/π)] ≤ T q(a)/a² ≤ Q(h),

with Q(h) evaluated on the unit interval at cutoff 2.

## SP1539E · NUMERICAL · Certified enclosures
[Output](experiments/local.txt) in outward millionths gives the trial price, the optimal normalized price and the optimal T q(a), respectively. Thus 0.485708 ≤ T q(a) ≤ 0.490967. The calculation integrates the sinc series against the exact difference moments of two independent trapezoid draws. Adjacent truncations bound it since the argument modulus is ≤2. The π bounds use the alternating arctangent series and π/4=4 atan(1/5)−atan(1/239) (double tangent twice to obtain 120/119, then subtract to obtain tangent one in the first quadrant). The action interval is from 1538 D. All supplied caps are illustrative.

## Decision
Resolve the sign-changing slack regime by a genuine fixed-endpoint comparison. Also separate per-pulse leakage from interference in a repeated schedule. No hardware, priority or all-pillar closure.
