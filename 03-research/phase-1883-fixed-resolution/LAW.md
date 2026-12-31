# Quantitative loss at any fixed Gaussian resolution
## Record check
[Design](DESIGN.md), [screen](bibliography/), [classifier dual](../phase-1869-active-classifier/LAW.md), [limit equations](../phase-1874-modular-test/LAW.md), [column identity](../phase-1877-shifted-range/LAW.md), [qualitative result](../phase-1882-flow-transport/LAW.md).

## FR1883A · PROVED · Raw classifier and regular tests
Use arbitrary faithful normal d-edge stars, d=n+1≥2, unrestricted quadratic reports and fixed interior budgets m=M−L>0, 0<L<nm, r=√(L/(nm)), M<T<m[2+(n−1)r]. Put s=1+nr, H=ms²−M, k=T/(T+H), z=ks, β=zs−(1+nr²)>0, b=mβ=(1−k)(T−M), q=(1−r)², g=β+q. Suppose C tends to kH. Take any free ultralimit.

Use the full C* product of the input algebras, not just its uniformly continuous subalgebra. On its bidual the optimal bottom mass equals m: component optimal classifiers are available and no bidual classifier improves it by the column approximation of MR1874A. The same trial and opposite variations there give a projection partition e_j and a positive functional Y of mass m with

    B_j=rI+(1−r)e_j,   ω_j=B_j Y B_j,   F_j=(zI−B_j)Y B_j/b.

Indeed only the allocation requires bounded product representatives, not analytic ones. For a uniformly entire test x (component orbits uniformly bounded on each bounded imaginary strip), the graph variation in MR1874A gives F_j(x)=ψ_j(α_{i/2}x), where ψ_j is the common score functional ν_j divided by T−M. The approximation net of allocations has a fixed inverse bound. The only shifted element in that variation is x, so the proof still applies in the full product. These steps also apply for d=2.

Put J=Σ e_j Y e_j, J₀=J/m and R=Σ F_j=(gY−qJ)/b. On the full product bidual R is Hermitian, possibly signed. On uniformly entire tests R agrees with the invariant state ρ=Σψ_j: the two shifts of ρ agree by Hermiticity, and the translates give an entire periodic function bounded on a period strip. In particular R(x)=ρ(α_{−i/2}x) there. We never apply the flow to the raw e_j.

## FR1883B · PROVED · Stable column replacement
Let p_j be any uniformly entire POVM, δ=m−Σω_j(p_j). The pinching dual Γ=rY+(1−r)J dominates ω_j since their difference is (1−r)(I−e_j)(rY+J)(I−e_j). As in AC1869B this gives

    Σ J₀((p_j−e_j)²) ≤ 2δ/[m(1−r)] = D²,

using p_j²≤p_j and the block diagonal J. For e=e_j, p=p_j the algebraic column relation of SR1877B holds on the full bidual with R in place of ρ:

    F_j* e = −u R e − v e R e,
    u=(1−z)r/g,     v=(1−z)(1−r+q/β)/g.

Consequently for ||x|| arbitrary,

    |(F_j*+uR)(p x)+v R(p x p)| ≤ C₀ D ||x||,
    C₀=d/β+(u+2v)(gd+q)/β.

Indeed Y≤dJ by pinching. Each error R((p−e)x) or its right counterpart costs at most (gd+q)D||x||/β by Schwarz on Y and J separately. For F_j*((p−e)x) use Y((zI−B_j)(p−e)x B_j)/b. Both outside factors are contractions and commute with the density J in functional notation, so the cost is at most dD||x||/β. Expand the quadratic error one factor at a time.

Write E=α_{−i/2}(p). For uniformly entire y take x=α_{i/2}(y). The preceding estimate becomes

    |(ψ_j+uρ)(E y)+v ρ(E y E)| ≤ C₀ D ||α_{i/2}(y)||.          (1)

Unlike the exact range argument, E need not be idempotent.

## FR1883C · PROVED · Explicit deficit
Let m_i(w) be the optimal success mass after averaging each classifier effect along the common modular flow by a Gaussian of variance 2w, w>0. Define

    R₀=exp(1/(16w)),    N=ceil(4d² R₀²),
    B₀=R₀² N (1+R₀²)^(N−1),
    G(w)=m(1−r)/2 · [v/(2d C₀ B₀)]².

Then liminf_i [m−m_i(w)] ≥ G(w)>0, independently of dimension, algebra type and approaching sequence.

To prove it, take near-optimizers with component errors tending to zero and write p_j for their smoothed effects. Gaussian translation gives ||α_{it}p_j||≤exp(t²/(4w)). Choose j with ρ(p_j)≥1/d. Then ||E||≤R₀ and ρ(E)=ρ(p_j). In (1) use

    y = E* R₀^(−2) Σ_{l=0}^{N−1} (I−EE*/R₀²)^l.

Now Ey=I−(I−EE*/R₀²)^N is a positive contraction. Moreover ||(I−Ey)E||≤R₀/√(2N+1)≤1/(2d), by maximizing √t (1−t)^N on [0,1]. Thus the real part of the left expression inside the modulus is at least v/(2d). The shift sends E to p and E* to α_i(p) of norm at most R₀⁴, so the shifted polynomial has norm at most B₀. This proves the bound for the ultralimit deficit, hence the liminf by taking a subsequence realizing it.

The same proof preserves the bound under independent faithful spectators since smoothing commutes with slicing and lifting. It also gives a bound for any entire classifier with the two indicated strip norms. At fixed budgets G(w) tends to zero as w decreases to zero. It is intentionally conservative. It gives neither a common positive constant for all widths nor an explicit finite-stage convergence rate. It prices loss of classifier success, not detector bandwidth or the Fisher deficit itself. No existence of approaching sequences for d≥3 is presumed.
