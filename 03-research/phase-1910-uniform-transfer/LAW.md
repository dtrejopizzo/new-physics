# A common loss profile and a sharp boundary exponent
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RC1909A](../phase-1909-real-compression/LAW.md), [PS1908A](../phase-1908-passive-stability/LAW.md). Keep the full passive disk receiver class, including vacuum ports. Natural logarithms. No rank or spacing assumption on H.

## UT1910A · PROVED · Transfer through rank loss
For one refined network put t=μ/z−p on informative outcomes, using the notation of RC1909A. Define

    d(F)=[F(b₁)+F(b₂)]/2−Σ z F(t).
    A(u)=d(x ↦ max(u−x,0)),    u≥0.

This is a positive functional on nonnegative decreasing convex functions. Indeed t≥Σ q_i b_i for the cross eigenline probabilities, and the integrated weights Σ z q_i are bounded by 1/2 each and one in total. Apply Jensen and fill the two cheapest slots. In particular 0≤A(u)≤u. For smooth convex functions on the open half-line continuous at zero with value and derivative tending to zero at infinity,

    d(F)=∫₀^∞ A(u) F″(u) du.

Integrate the hinge representation twice from infinity (monotone convergence at zero), then integrate the two nonnegative terms separately. All functions below have finite value at zero. This profile belongs to one network, so optimizing each hinge separately is not assumed valid.

Take G(x)=c²/(p+x) and F(x)=(p+x) j(cr/(p+x)) with j(y)=1−√(1−y²)+log((1+√(1−y²))/2). Write Δ_G and Δ_F for spectral bound minus optimal Fisher trace and worst-angle entropy respectively. Each equals the infimum of its d over the same networks. Indeed refinement helps both and angular averaging upper bounds the minimum. Randomizing a common phase on the first two rails with the choice retained rotates the logical angle transitively while leaving the cross block unchanged, converting the average to a constant. This assumes the block structure of BS1906A.

Writing s=√(1−(cr/(p+x))²), differentiation gives j′(y)=y/(1+√(1−y²)) and

    F″(x)/G″(x)=r²/[2s(1+s)].

Thus with s₀=√(1−(cr/p)²)>0,

    r² Δ_G/4 ≤ Δ_F ≤ r² Δ_G/[2s₀(1+s₀)].

These bounds hold even before optimization for the angular-average deficits. They need no inverse cost. In particular Δ_F/r² tends to Δ_G/4 as r decreases to zero, uniformly in the blind block at fixed p,c since Δ_G≤p.

## UT1910B · PROVED · Singular endpoint
At c=p and r=1 the lower comparison persists. For x>0 one has s²≥x/(p+x), hence F″(x)≤1/√(px). Split the profile integral at 0<η≤p. Below η use A(u)≤u. Above it use the decreasing curvature ratio, bounded by √(p/η) since s(η)≥√(η/(2p)). Thus

    d(F) ≤ 2η^(3/2)/(3√p) + √(p/η) d(G).

Take η=√(p d(G)), using a limit for zero, and minimize. This proves

    Δ_G/4 ≤ Δ_F ≤ (5/3) p^(1/4) Δ_G^(3/4).

In particular both optimal deficits vanish together even at the singular endpoint. This comparison does not estimate the ratio to the real-compression drop of phase 1909.

## UT1910C · PROVED · No larger uniform upper exponent
Fix p=c=1/2, r=1, 0<ε≤p/4. Give H the product basis costs (0,ε,2ε,2ε) in order (24,13,14,23). Put the remaining mass 1−p−5ε/2 on vacuum. This is a normalized positive disk family. The two real balanced lines of the first pair give identical cost ε/2. Consequently Δ_G≤ε²/(4p) by G″≤2/p and midpoint Taylor expansion.

For entropy use the proof of RC1909A directly. On [0,4ε] one has −F′≥m=1/16 since −F′=−log((1+s)/2)≥(1−s)/2≥p²/[4(p+x)²]. On (0,2ε] one has F″≥h=1/(32√(pε)) by s≤2√(ε/p) and p+x≤2p. Strong convexity extends to zero by continuity. For d=d(F) the unused first slot and the determinant and variance estimates therefore give

    1/2−W₁ ≤ d/(m ε),
    Σ z(1−τ) ≤ d/(2m ε),
    Σ z q₁(1−q₁) ≤ 2d/(h ε²).

Here the last inequality uses the first eigenvalue separation ε and the full variance. The first line is a product vector with spin-flip defect one. The projection triangle inequality of PS1908A gives 1≤6(1−q₁)+6(1−τ) on each informative atom. Multiply by z q₁ and sum. Combining all three bounds yields

    1/2 ≤ [4/(m ε)+12/(h ε²)] d.

The resulting lower bound is of order ε^(3/2) at fixed p, also for the infimum. Together with B this proves that no exponent greater than 3/4 can work uniformly as b₃ vanishes. The family varies the preparation with ε. No claim concerns a fixed hardware source.

## UT1910D · NUMERICAL · Controls
[Exact checks](checks/control.py) and [output](experiments/control.txt) use ε=p/n² so that all certificate constants are rational. The midpoint Fisher design and the entropy lower certificate are bounds on separate optimizations.
