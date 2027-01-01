# Sea occupation of amplitude-preserving aperture memories

## Record check
[2296 F–H](../phase-2296-sea-contrast/LAW.md) priced cosine rank. [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex) Appendix A gives the interval multiplier. [Screen](bibliography/) is preliminary. The converse below concerns one fixed projection, not arbitrary adaptive estimators.

## MM2297A · PROVED · Memory law
Let T restrict positive-frequency line functions to I=(0,1) in the synthesis convention exp(iωt). Let A be the negative-frequency projection compressed to I, so TT*=1−A. Use ||f||_H²=||f||²+||f'||² on positive H¹. For finite-rank orthogonal aperture projections P put

    e(P)=||(1−P)T|| from H to L²(I),    L(P)=Tr PA P.

As ε decreases to zero, the infimum of L(P) subject to e(P)≤ε is bounded above and below by positive absolute constants times log²(1/ε). This counts expected blank electrons per rail before detector loss, not the rank of P.

## MM2297B · PROVED · Construction
Write aperture Fourier modes exp(2πikt). Retain k=0,...,M−1, M a power of two. For k≥1 its negative-frequency mass is at most (2/π)∫₀^∞(ω+2πk)^−2 dω=1/(π²k) by integrating the exponential. Thus their total cost is O(1+log M). The squared Fourier tail for |k|≥M is at most C||f||_H²/M by integration by parts, since |f(0)| and |f(1)| are each bounded by ||f||₂+||f'||₂ on I by averaging the fundamental theorem.

For negative indices −m with a≤m<2a, a dyadic below M, retain the span of the first r powers (degrees 0 through r−1) of m−3a/2 on this block of coefficients. The kernel from positive angular frequencies to coefficient −m is

    (exp(iω)−1)/(i√(2π)(ω+2πm)).

Expanding the inverse denominator about m=3a/2 has geometric ratio of absolute value ≤1/3. Its r-term error is at most 3^−r times the exact absolute kernel. Summing squared kernel integrals as above gives squared Hilbert-Schmidt residual ≤C 3^(−2r)(1+log M). The orthogonal projection is at least as accurate. These extra directions cost at most r log₂ M since A≤1. Taking M the next power of two above C₁ ε^−2 and r=ceil(2 log₂(1/ε))+C₂ with sufficiently large fixed integers proves the upper bound. This finite memory may still require large rank.

## MM2297C · CITED · Interval transform
Use [Paper 02 Appendix A](../../04-papers/02-optimal-capture-modes/main.tex), eq:lambda, with y=2t−1. In x=log(t/(1−t)) write U h=√(dt/dx) h(t). With Fourier analysis exp(−isx) the present negative sea has multiplier (1+exp(2πs))^−1 because the line synthesis sign is reversed relative to that paper (complex conjugation reflects s). Hence the inverse of TT* on its range multiplies by 1+exp(−2πs), with domain those L² profiles for which this product is square integrable.

## MM2297D · PROVED · Many costly directions
Let h=h_{q,p} have U-profile π^(−1/4) exp(−(x−q)²/2+ipx). For p≤0 at least half its Fourier mass lies at s≤0, so ⟨h,Ah⟩≥1/4. Put v=(TT*)^−1 h. By C its U-profile is the original Gaussian plus its evaluation at x+2πi (immediate by the absolutely convergent Gaussian Fourier integral). The shifted term has modulus the unshifted modulus times exp(2π²−2πp). Thus

    ||v||_{H¹(I)} ≤ C (1+|p|) exp(|q|+2π|p|).

Indeed with w=dt/dx, the derivative norm is the L²(dx) norm of w^−1[(Uv)'−(log w)' Uv/2], where w^−1≤4 exp(|x|) and |(log w)'|≤1. Translate the Gaussian by q and integrate the remaining polynomial times exponential against Gaussian decay. Both endpoint traces vanish. Zero extension therefore preserves this Sobolev norm. Projecting the extension onto positive frequencies gives f=T*v with ||f||_H bounded by the same expression by Plancherel, and Tf=h exactly.

Set R=log(1/ε)/20. For |q|≤R and −R≤p≤0 the projection error on h is ≤C ε(1+R)exp((1+2π)R)≤1/4 for sufficiently small ε. Hence ||√A P h||≥1/4. The h family integrates to identity with measure dq dp/(2π): for any test vector integrate the squared inner product first in p by Plancherel then in q by Gaussian normalization. Summing this identity for the finite-rank operator √A P yields

    L(P) = ∫ ||√A P h||² dq dp/(2π) ≥ R²/(16π).

This proves A. The large preimage norm is explicitly paid via ε, not assumed bounded uniformly in the rectangle.

## MM2297E · PROVED · Fixed physical class
The same order holds for uniform absolute amplitude error on normalized positive inputs with squared frequency moment ≤200 and aperture mass ≥1/2. The upper bound follows by scaling ε by 1/√201. Conversely take the normalized baseline g of 2295D, of derivative norm √50 and aperture norm >0.9. For any H-unit f, g±f/20 have norms between .95 and 1.05. Upon normalization the derivative norms are ≤(√50+.05)/.95 and aperture norms ≥.85/1.05. Subtract the two unnormalized projection errors to get e(P)≤21ε. The constant factor leaves the order unchanged.

## MM2297F · PROVED · Full sea risk upper bound
Apply B independently in both rails before the 2296 analyzer. For the gated unnormalized pair R₀ of 2295 and its projected version R₁, ||R₀−R₁||₁≤4ε√(1+B). For a pure source telescope the two restriction maps, using the H bound on each rail with the other as spectator (expand in an orthonormal basis), and use the rank-one difference bound for vectors of norm ≤1. Average by Cauchy-Schwarz for mixtures.

Take N=nη²≥2 and ε=c/N for a sufficiently small absolute c. The 2296B coefficient statistic still estimates each cosine entry of R₁ by linearity, even though P need not commute with cosine shells. Its root mean square error is ≤C log²(eN)/√N by 2296C. For B≤N the deterministic entry bias against R₀ is ≤4ε√(1+B)≤C/√N. Use the 2294C block proof on R₀ with this combined error, then normalize as in 2296D. The expected half trace risk is at most

    C min(1, B^(3/5) log^(4/5)(eN) N^(−1/5)).

For B>N use the trivial bound. This improves the previous sufficient power for the full sea and includes all matched blanks. It neither matches constants nor proves the logarithmic penalty necessary. The clean lower bound for a specific unprojected analyzer cannot automatically be applied after changing its measurement.

## MM2297G · NUMERICAL · Arithmetic control
The [script](checks/control.py) verifies the geometric remainder on a rational grid and frame rectangle scaling inequalities. It does not certify asymptotic constants.

## MM2297H · OPEN · Remaining gap
Determine whether separate low-occupation and high-occupation readouts can remove the logarithmic statistical overhead. A forces occupation only for simultaneous amplitude preservation in one projection. It does not bound information per electron.
