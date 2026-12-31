# CLOSED · What can be separated under joint drift?

## Record check

[426-1](../phase-426-internal-reference/FINAL-MEMO.md) reopens for varying registrations. [Search](bibliography/). Priority OPEN. The conditional-mean inversion, deterministic source counterexample and statistical lower bound are separate from the fixed-state finite-budget certificate. [Checks](checks/) test algebra only.

## DRI1 · PROVED · Recovering the joint drift law from the continuum record

Consider independent EXI2 pairs at d=9/4 and β=4/9. For each attempt draw a latent triple (t,r,ρ) from the same arbitrary probability law with |t|≤1, |r|≤1/8 and ρ any three-band density. Prepare the two slots in the wedge image of ρ⊗ρ conditional on this draw. Report u+t and e+βr on split events. Unknown constant positive efficiencies cancel by conditioning on a split detection over the full line. Assume ideal continuous readout without other errors. The variable t is a clock offset, not a chronological index. We infer a population law, not the offset of a specific shot.

For any bounded energy test b in the reported band k take the time Fourier transform of the weighted probability density, with the convention of XSC1. Write f=h+v for integer h between −2 and 2 and |v|<β. Set

    C(f)=1+exp(−2πidf),   Z(v)=exp(−2πidv)−1,
    b₀(r)=β⁻¹ ∫_{band k} b(e+βr) de.

The transform has two branches at v=0. For s=sign(v) it equals

    Y_s(v)=(1−s v/β) C(f) A(v) + s Z(v) B(v),
    A(v)=E[exp(−2πift) b₀(r) p_k P_h]/2,

where P_h is the coefficient of exp(2πihu) in EXI2's P. Both A and B are entire functions of v, identical on the two branches. To verify this, the direct envelope transform is the triangle, translated by integer harmonics with no overlap. For the exchange envelope conjugate(F(u))F(u−d), integrate exp(2πide)/β on the overlap of the first band with its shift by −v. For v>0 this runs from e₀ to e₀+β−v and for v<0 from e₀−v to e₀+β. The result is s Z(v) exp(2πide₀)/(2πi). The conjugate envelope has the same factor with exp(−2πide₀), by conjugating at −v. Multiplying by the energy integrals, harmonic coefficients, the EXI2 normalization and the clock exponential leaves B entire because t is bounded. The normalization here conditions on probability 1/2 of a split before uniform losses.

Analytically continue each branch from its own open interval. Their sum is 2C(f)A(v), so A is uniquely determined even across isolated zeros. Its values determine the finite measure of t weighted by b₀(r)p_k P_h: equality of transforms implies equality of all moments by derivatives at zero frequency and polynomial approximation on the compact interval. For h=0 sum over the correctly labelled bands using b(e')=exp(2πiξ(e'−e₀−k)/β). The averaged test is exp(2πiξr) times the known transform of the unit interval, nonzero near ξ=0. Since P₀=1 and Σ p_k=1, this recovers the joint characteristic function of (t,r) near zero, hence the law by the same compact moment argument in two variables. No independence of the source was needed.

## DRI2 · PROVED · Conditional source means

Assume now that r and ρ are conditionally independent given t. In particular ρ may be any deterministic measurable function of t. Use b=1 on band k in DRI1 to recover E[p_k P_h | t] for almost every t by taking densities of the recovered weighted measures with respect to the recovered t law. This gives populations and direct harmonics.

Use instead b(e')=exp(2πide') on band k. The constant and opposite energy harmonics vanish on integration over a width β. By EXI2 the transform is

    −s Z(v) exp(2πide₀)/(4πi) · E[exp(−2πift) exp(2πir) [H_k]_h].

Divide on an open subinterval and repeat the compact measure argument. The known conditional mean of exp(2πir) has real part at least cos(π/4), so conditional independence permits division to obtain E[[H_k]_h | t]. The non-normalized combinations in EXI4 recover conditional means of A_k=ρ_k1 conjugate(ρ_k0) and B_k=ρ_k2 conjugate(ρ_k1). With x=ρ₀₁,y=ρ₁₂,w=ρ₀₂, use the pointwise identities

    x = A₀ + A₁ + p₂ P₁ − B₂,
    y = P₁ − x,     w=P₂.

They follow from A₀=p₀x, A₁=p₁x, B₂=p₂y. Taking conditional expectations recovers the complete conditional mean including singular and zero-population states. It does not identify arbitrary higher source moments. Without conditional independence the exchange argument returns weighted moments and no division is justified.

## DRI3 · NO-GO · Fixed finite binning can hide changes in the unconditional mean

Take t uniform on [−1,1], r=0 and

    ρ(a)=I/3 + a (|0⟩⟨1|+|1⟩⟨0|),   c=1/6.

Use any fixed finite set of bounded time bins and energy decisions with a single residual null, including IRG2's finite record. Given t the probability of each ordinary letter is quadratic in a by the two-copy preparation. Its derivative f_j(t) at c is real analytic and tends to zero as |t|→∞. Indeed the shifted sinc products and finite exponentials have entire extensions (extend conjugates by reflection), integrated over bounded coordinate sets, and decay on the real line. Null derivatives follow by normalization. Thus the constant one is outside the finite real span of these functions in L² of the uniform law: equality almost everywhere would extend analytically and contradict decay.

Subtract the orthogonal projection onto this span from one, obtaining g. Then E g=E g²>0. Normalize by its finite positive supremum on [−1,1] to get h. For the two analytic paths a=c±h/12, all eigenvalues are positive. By exact quadratic subtraction the integrated probability difference is E[h f_j]/6=0 for every letter. All iid transcripts agree, even with infinitely many repetitions. The mean matrices differ in coherence magnitude and therefore in spectrum, which no ramp can change. This failure does not apply to the fixed-state IRG2 problem. It also does not preclude approximate identification to a useful tolerance.

## DRI4 · NO-GO · Exact continuum identification has no uniform trajectory rate

Even granting the full continuum law as the sampling model, consider estimating t↦ρ(t) with integrated expected squared orbit distance from M independent observations without t labels. Take the preceding two paths with h(t)=sin(mπt) for integer m. Their integrated squared orbit separation is 4/144 since at each t the positive coherences align at zero ramp and the squared difference is 8 h(t)²/144. For any fixed observation the density difference is the integral of the derivative density at c against h/6 and tends to zero by oscillatory cancellation (approximate an integrable function on the interval by steps). It is dominated in absolute value by the integral of the absolute derivative density divided by six, integrable over observations by finite-dimensional quadratic interpolation using the two physical endpoint densities. Hence single-pair TV tends to zero by dominated convergence. Product TV is at most M times this by telescoping.

For any fixed M integrate the average of the two losses against the common part of the observation laws. By the triangle inequality and the sum of squares this is at least one quarter of the integrated separation times one minus product TV. Taking m arbitrarily large yields minimax risk ≥1/144 for every M, even over analytic paths without a common derivative bound. This is a limit on trajectory estimation, not on estimating the unconditional mean.

## OPEN

Find a stable route to the unconditional mean with bounded drift complexity, or show how randomized registration settings bypass the fixed-bin obstruction. Quantify any regularity or extra settings as resources.
