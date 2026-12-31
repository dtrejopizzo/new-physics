# Uniform conditioning and tolerance law
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CT1916A–C](../phase-1916-conditioned-tradeoff/LAW.md), [LT1915A–C](../phase-1915-logarithmic-tradeoff/LAW.md). Keep their rotating disk, single classical record, reference comparison τ≤s≤κτ with τ centralizing C, and G(κ,δ) the best nonnegative normalized sign excess over the full-Fisher endpoint at Fisher deficit at most δ, optimized across models. Put b=(κ−1)/√κ and L=1+log(1/δ).

## UC1917A · PROVED · A third ceiling
For all κ≥1 and 0<δ≤1,

    G(κ,δ) ≤ const · min{(κ−1)², b√δ, 1/L}.

The last two terms follow from CT1916A and LT1915B (use V≤1 away from small δ). For the first, take any self-adjoint contraction U and write A=|C|, S=sign C, Y=UC−A. Then d=−Re τ(Y)≥0 since τ centralizes C and the positive and negative parts can be tested separately. Moreover

    τ(Y*Y) = τ((U−S)² A²) ≤ τ((U−S)² A) ≤ 2d.

Here A≤1, τ centralizes bounded spectral functions of C by normality and the final inequality expands the square with U²≤1 and S²A=A. Since 0≤s−τ≤(κ−1)τ and τ(1)≤1, Schwarz gives

    ℓ(U)−s(A)=Re s(Y) ≤ −d+(κ−1)√(2d) ≤ (κ−1)²/2.

Taking the supremum controls T−V₀ and hence all sign gains. This term is necessary when κ approaches one faster than √δ.

## UC1917B · PROVED · Remote edge at controlled cost
Let n≥2 and 10^(−6)≤q≤10^(−4). Use diagonal reference weights q^min(j,2n)/Z on sites j=0,…,2n+2, where Z normalizes them. The last three sites have equal weights. Take real zero-diagonal path H with edge (0,1) and edge (2n,2n+1) both of weight 1/√n, final edge (2n+1,2n+2) of weight 1/n, and all other edges one. Let K delete just the final edge. For 0<α≤1/4000 use C=αH as SLD. The tangent density is the anticommutator with the reference divided by two. As in LT1915C its relative norm is bounded by α(√q+1/√q)<1 by the row sums, including the flat tail. Even-site rotation supplies the second tangent. The matrix condition number is q^(−2n).

Measure αK on the two logged bisectors. The omitted edge is off-block for the spectral projections of K, so the scalar scores are the measured eigenvalues. The transverse response vanishes by reality. As in LT1915C the exact deficit and excess obey

    ε=2α² q^(2n)/(Zn²),       V−V₀=α s(|K|−|H|) ≥ α/(100n).

To prove the inequality set F(x)=1/(t+x), t>0. In the root inverse of tI+iH, eliminate sites from the far end. The tail input to the 2n unit recursions is h=t/[n(t²+1/n²)] for H and k=1/(nt) for K, accounting for the penultimate weak edge. The root entries are

    R_H=1/[t+F^(2n)(h)/n],     R_K=1/[t+F^(2n)(k)/n],

where powers denote iteration. The even iterate is increasing, so R_H≥R_K everywhere. Since F²(x)=(x+t)/(1+t(x+t)), each iteration pair increases the input by at most t and increases its reciprocal by at most t. Put u=nt. We obtain F^(2n)(h)≤2u and F^(2n)(k)≥1/(2u). For 1/8≤u≤1/4 this implies tR_H≥1/3 and tR_K≤1/9. Integrating the resolvent difference as in LT1915C yields a root diagonal gain at least 1/(18πn)>1/(72n).

For sites 1 through n the first n diagonal moments agree by closed walks. Both path norms are at most two. The polynomial estimate of LT1915C gives absolute diagonal difference ≤8/n there. The remaining unnormalized weights sum to at most 3q^(n+1)/(1−q), and the differences have modulus ≤4. Thus the normalized gain before scaling is at least

    [1/72−8q/(1−q)−12n q^(n+1)/(1−q)]/(Zn) ≥ 1/(100n),

using n q^(n+1)≤2q³ and Z≤1+3q/(1−q). The terminal edge gives a first-order signal on scale 1/n at a quadratic cost on the least occupied sites.

## UC1917C · PROVED · Matching lower order
There is an absolute c>0 with

    G(κ,δ) ≥ c min{(κ−1)², b√δ, 1/L}

throughout A. It suffices to prove this for δ≤10^(−16). For larger δ monotonicity gives the bound at that cutoff, where each of the three terms is at least a fixed positive fraction of its value at δ. At κ=1 both bounds vanish.

For 1<κ≤2 use CT1916C with the smaller of δ and its permitted threshold. At that threshold b times its square root is (κ−1)²/[√200 κ √(κ+2)(κ+1)], uniformly comparable to (κ−1)² here. For 2≤κ≤10^16 use the κ=2 construction, since b≤10^8 and the admissible classes are nested.

Otherwise put R=min(κ,1/δ), n=floor(log₁₀ R/8), q=R^(−1/(2n)). Then n≥2 and 4≤log₁₀ R/(2n)<4+4/n≤6. Apply B with

    α=min(1/4000, n√(Rδ/2)).

Its condition number is R≤κ and ε≤δ. Its gain is bounded below by an absolute constant times min(1/n,√(Rδ)). Since n≤L and √(Rδ)=min(√(κδ),1), this proves the lower bound. It already holds within finite matrices. Product extension as in CT1916C realizes the same records with type III spectators. The comparison on arbitrary type concerns positive functional order, not a trace density.

For large κ the two active scales meet at κ of order 1/(δ L²). Close to one the transition is at κ−1 of order √δ. These are comparisons up to absolute factors. Neither a unique optimizing device nor exact coefficients are asserted. The constructions vary with the tolerance.

## UC1917D · NUMERICAL · Controls
[Rational checks](checks/control.py), [output](experiments/control.txt). Test endpoint recursions, tail estimates and the squared scale choice. The very large thresholds simplify the uniform proof and are not experimental requirements.
