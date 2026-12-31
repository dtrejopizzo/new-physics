# A single-model tradeoff between the record gap and smoothed classification
## Record check
[Design](DESIGN.md), [screen](bibliography/), [allocation](../phase-1856-star-allocation/ALLOCATION.md), [graph variation](../phase-1863-modular-defect/DEFECT.md), [relative law](../phase-1873-relative-score/LAW.md), [fixed-width argument](../phase-1883-fixed-resolution/LAW.md).

## SM1884A · PROVED · Statement and reduction
Consider one faithful normal d-edge star with unrestricted quadratic reports. Use d=n+1≥2, m=M−L>0, 0<L<nm, r=√(L/(nm)), M<T<m[2+(n−1)r]. Write U=T−M, s=1+nr, H=ms²−M, k=T/(T+H), z=ks, β=zs−(1+nr²), b=mβ=(1−k)U, q=(1−r)², g=β+q. Define

    ε=√(kH−C),    δ=m−m(w),    h=r/s,
    D₁=(2√T/h + k² M/(h²√T))/z²,     D₂=(1+d m/M)D₁,
    D₃=(D₂+√(M/h)+√U)/b,
    u=(1−z)r/g,    v=(1−z)(1−r+q/β)/g,
    C₀=d/β+(u+2v)(gd+q)/β,    C₁=(1+d(u+v))D₃.

Here C is loss in summed local Fisher gain from one shared classical record. The optimal bottom classification mass after Gaussian modular smoothing of variance 2w is m(w). For w>0 let R₀=exp(1/(16w)), N=ceil(4d² R₀²), B₀=R₀² N (1+R₀²)^(N−1). Then

    v/(2d B₀) ≤ C₀ √[2(δ+d D₂ ε)/(m(1−r))] + C₁ ε.             (1)

No limit, trace on the input, dimension cap or optimality of a particular smoothed decision is assumed.

Use the graph formulation of MD1863A for each edge. To allow a nonprojective optimal classifier, take d+1 copies of the standard Hilbert space with the matrix amplification of the algebra and the componentwise relative square roots Z_j. Put each score vector a_j in the first slot. The common flow acts entrywise. The graph infimum remains C: compress allocations and trial vectors to the first slot. The bottom terms combine to an inverse quadratic, linear score and constant. Compression cannot increase the inverse quadratic by its supremum formula using only first-slot tests. The graph norm term drops other nonnegative squares. Conversely extend allocations uniformly on the other slots and pad trials by zero.

A classifier p_j lifts to a projective partition with first corner p_j. Indeed use the isometry V with entries √p_j into the last d slots and the self-adjoint unitary with blocks (0,V*;V,I−VV*), conjugating the coordinate partition with the unused first slot assigned arbitrarily. All classifier successes compress exactly. Lifting arbitrary effects diagonally also commutes with smoothing. Thus one can use a sharp optimizer e_j for the raw classifier without restricting the smoothed optimization. The score functionals ω_j and ν_j are the vector functionals of a_j and Z_j a_j in this representation.

## SM1884B · PROVED · Two estimates at finite defect
Set B_j=rI+(1−r)e_j, E_j=B_j/s and Y_j=B_j⁻¹ ω_j B_j⁻¹ in density notation. The graph trial k a_j with E costs kH exactly by the classifier masses. For opposite perturbations of two allocations by t times a self-adjoint contraction, 0<t≤h/2, the inverse remainder is bounded by 2t²/h³ in norm by the resolvent identity. Testing both signs gives

    z² t ||Y_i−Y_j|| ≤ ε²+2k² M t²/h³.

Use t=h ε/(2√T), allowed since ε≤√T, or take t to zero at zero defect. Thus ||Y_i−Y_j||≤D₁ ε. Let Y be their average rescaled to mass m. Before rescaling, the estimated score masses differ in sum from M by at most d D₁ ε. Since Σ B_j²=(M/m)I, rescaling costs at most d m D₁ ε/M in predual norm. Consequently ||Y_j−Y||≤D₂ ε.

Set F_j=(zI−B_j)Y B_j/b, ψ_j=ν_j/U, ρ=Σψ_j and R=Σ F_j. For entire X,

    |F_j*(X)−ψ_j(α_{−i/2} X)| ≤ D₃ ε max(||X||,||α_{−i/2} X||).       (2)

Indeed vary the trial on one edge by a complex multiple of X a_j. Completing the quadratic bounds the linear coefficient in absolute value by ε times the square root of ⟨X a_j,E_j⁻¹ X a_j⟩+||Z_j X a_j||². The half-strip graph identity of MD1863A gives Z_j X a_j=α_{−i/2}(X)Z_j a_j. With the inner product linear on the right, pairing the trial residual against X a_j gives the difference between b F_j*(X) computed with Y_j and (1−k)ν_j(α_{−i/2}X). Replacement by Y costs at most D₂ ε ||X|| since both outside factors are contractions. This proves (2). R=(gY−qJ)/b is Hermitian for J=Σ e_i Y e_i, so summing (2) gives the same estimate for R and ρ with factor d. Neither positivity of R nor invariance of ρ is used.

## SM1884C · PROVED · Resolution and spectral price
Take any width-w smoothed POVM p_j of success m−δ' in the actual classifier. Its success against the surrogate B_j Y B_j differs by at most d D₂ ε. The latter ensemble has optimal mass m. Apply the pinching and column estimate FR1883B to that ensemble, with

    D=√[2(δ'+d D₂ ε)/(m(1−r))].

Thus |(F_j*+uR)(p_j x)+vR(p_j x p_j)|≤C₀ D ||x||. Choose j with Re ρ(E)≥1/d for E=α_{−i/2}(p_j), possible because the shifted effects sum to identity. Use the polynomial y of FR1883C and x=α_{i/2}(y). Then ||x||≤B₀, 0≤Ey≤I, ||EyE||≤R₀≤B₀ and ||E−EyE||≤1/(2d). Equation (2) applied to the two products therefore gives

    v/(2d) ≤ Re [(ψ_j+uρ)(Ey)+vρ(EyE)] ≤ B₀(C₀ D + C₁ ε).

Taking δ' down to δ proves (1). Equivalently, with [t]₊=max(t,0),

    δ ≥ [ m(1−r)/(2 C₀²) · [v/(2d B₀)−C₁ ε]₊² − d D₂ ε ]₊ =: G.

At zero defect this gives the limiting constant of FR1883C. In particular the guarantee is positive on a nonempty interval of defect values next to zero, without asserting realizability of that interval.

Let μ be the relative bottom log score law of RS1873A summed over d edges. Smoothing a raw optimal classifier and bounding the change by the summed orbit modulus gives

    G ≤ δ ≤ 2M √[2∫ (1−exp(−wλ²)) dμ(λ)].

Indeed integrate the vector Schwarz bound there and apply scalar Schwarz to the Gaussian probability measure. Thus the integral is at least G²/(8M²). This observable is unchanged by independent faithful spectators. The estimate is conservative and may vanish away from near saturation. The width w refers to modular flow and has no automatic calibration in seconds.

## SM1884D · NUMERICAL · Scale audit
At M=5, L=1, T=6, d=2 and w=1/(16 log 2), the zero-defect lower bound is between 10^(-98) and 10^(-97) in bottom mass units. [Exact rational check](checks/scale.py), [output](experiments/scale.txt). This indicates severe slack, not an estimate of the actual loss.
