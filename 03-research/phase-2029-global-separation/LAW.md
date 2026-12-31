# A uniform obstruction to direct counts
## Record check
[Design](DESIGN.md), [search](bibliography/), [FD2028A–H](../phase-2028-phase-design/LAW.md). Route 2028-7 reopens through a marginal bound restricted to equality candidates. The quantitative residual argument was added after the sign test. Priority open.

Work at reflection phase zero in FD2028, with background b in [0.028,0.054], gain g in [0.9,1], converter 0.72, the same packet and cosine gates, arbitrary passive parallel delays and two gate centers in [0,1] in half-duration units. Compare direct port counts to a coherent joint readout on the captured pair. Write V(x)=x(1−x). Information is per incident preparation in inverse squared radians.

## GS2029A · PROVED · Score geometry
Use w,z,t,d,λ=b+t of FD2028A. The correlation matrix K=bI+ww* has derivative i(zw*−wz*). The vacuum, one-particle and double blocks of ρ are (1−b)(1−λ), K−bλI and bλ. All are strictly positive since λ≤0.774. Let S solve 2ρ'=ρS+Sρ and F=Tr ρS². At t=0 the derivative vanishes. Otherwise use the bright direction w/√t and its orthogonal complement. The diagonal derivatives of K are d,0. Dividing block diagonal derivatives by their probabilities gives the four diagonal scores
    s₀=−d/(1−λ), d/λ, s₀, d/λ.
The only possible off-diagonal entry connects the single occupations. Hence S=s₀I+dΓ(H), where second quantization here puts 0,H,Tr H on the three sectors. H has zero dark diagonal and det H≤0 in every port basis.

## GS2029B · PROVED · A necessary equality test
Use the real inner product Re Tr ρXY on self-adjoint matrices. Projecting S onto diagonal reports gives each outcome derivative divided by its probability by testing against its projector. Thus F−F_D is squared distance to diagonal reports. At equality H is diagonal with coefficients l₁l₂≤0. Since S is centered it equals Σl_j(n_j−p_j), where t_j=|w_j|², p_j=b+t_j and d_j=p'_j. The count covariance is bλ−p₁p₂=−t₁t₂. Hence F≥Σl_j²V(p_j), while
    F=Σl_j d_j ≤ √F √J,    J=Σ d_j²/V(p_j).
Thus equality requires F≤J. We have not bounded arbitrary joint count information by J.

## GS2029C · PROVED · Bounding each response
Write (w_j,z_j)=u(W₀,Z₀)+v(W₁,Z₁) using the real endpoint responses of FD2028D. Then |u|+|v|≤M=1.017. Indeed [PD2024B](../phase-2024-passive-delay/LAW.md) represents the coordinates at absolute relative delay a≤1 by positive weighted averages over 0≤x<y≤1 of
    β=(cos(ax)−cos(ay))/(cos x−cos y), α=cos(ax)−β cos x.
There α≥0 and q≤β≤q+q(1−q)/5 for q=a². For f(q)=cos(x√q), h=x√q,
    f''(q)=x⁴(sin h−h cos h)/(4h³)≥5x⁴/72
by integrating t sin t≥5t²/6 from zero to h and using continuity. Subtracting the corresponding quadratic before applying the convex chord bound gives
    α+β≤1+q(1−q)(x²/10−5x⁴/144)<M
since the bracket increases up to x=1. Linear transformation to W,Z preserves these coordinates. Sum against the complex arm coefficients whose absolute sum is at most one by Cauchy–Schwarz on splitter and combiner rows. The bound passes to limits.

## GS2029D · PROVED · Marginal envelope
Put Δ=|W₀Z₁−W₁Z₀|>0 by endpoint independence. With P=|uv| and r the cosine of the relative argument,
    |d_j|=2ΔP√(1−r²),  t_j≥2P W₀W₁(1+r)≥2P g·0.209(1+r).
Zero products give zero derivative. These follow by expansion and AM–GM using the positive endpoints and squared bounds of FD2028H. Also p_j≤b+0.261M²<1/2. Since V increases here and P²/V(b+cP) increases for c≥0 in this range (derivative sign from 2b(1−b)+(1−2b)cP), substitute P≤M²/4. Twice either marginal information is at most
    Δ² M⁴(1−r²)/(2V(p)),   p=b+0.209g M²(1+r)/2.

## GS2029E · PROVED · Comparison to a feasible readout
FD2028E at balanced weights and quadrature gives F_* = Δ²/V(b+(W₀²+W₁²)/2) ≥ Δ²/V(U), U=b+0.216g. Section H certifies
    V(p)−M⁴V(U)(1−r²)/2 > 0.001.
Since V(p)≤1/4, each marginal contributes at most 0.498 F_* even for distinct r. Thus J≤0.996 F_*. Section B excludes saturation at every coherent optimum.

## GS2029F · PROVED · Quantitative stability
In the port basis let H have diagonal l and off-diagonal m. Write S=X+Y with X the centered diagonal quadratic and Y the centered off-diagonal quadratic. Before centering the latter has norm |m|, hence its weighted norm after centering is at most |m|. Since l₁l₂≤|m|²,
    Σl_j²V(p_j)=‖X‖²+2l₁l₂t₁t₂≤(√F+|m|)²+2|m|².
Pair S with X and Y separately to obtain
    F≤√J(√F+3|m|)+√F |m|.
For F≥0.998 F_* we have √J≤0.9991√F, so |m|≥0.0009√F/4. The one-particle block has least eigenvalue b(1−λ)>0.006. Every diagonal approximation leaves both off-diagonal entries intact, giving F−F_D≥0.012|m|²≥6·10^(−10)F. Below the threshold use F_D≤F<0.998 F_*.

## GS2029G · PROVED · Optimized comparison
Consequently max F_D ≤ (1−6·10^(−10)) max F_Q. FD2028B transfers both extrema to calibrated local designs via conjugate pairing and training. Conditional classical feedback cannot exceed the sum of the per-trial known-nuisance maxima. This conservative factor gives no useful shot budget. It does not price coherent storage or cover cascades, more ports or other phases. At matched clocks FD2028D gives equal restricted optima, compatible with both falling below F_*. At b=0 the rank argument fails and FD2028E's endpoint ratio tends to one.

## GS2029H · NUMERICAL · Exact rational certificate
[Code](checks/control.py) and [output](experiments/control.txt). The difference in E has degree at most two separately in b,g,r. Rescale b,g to unit intervals. For each coordinate the degree-two Bernstein coefficients are endpoint values and the middle coefficient 2f(1/2)−(f(0)+f(1))/2. Their tensor basis is nonnegative and sums to one. Recover each coefficient as a quadratic in r from −1,0,1. All nine leading coefficients are positive and completing the square gives lower bounds of at least 1017 millionths even over the real line. No floating-point grid enters the proof.
