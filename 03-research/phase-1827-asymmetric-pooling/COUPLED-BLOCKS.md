# Coupled blocks near the singular paired boundary

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AP1827I](PAIR-TRACES.md) by comparing whole planes across independent blocks. Use [AP1827D](FLAGS.md) before rotation. The explicit angular radius is conservative and selected after the error estimate.

## AP1827J · PROVED · Transporting a physical information gap
For the N-copy experiment of TRACE let I(K) be unnormalized directional symmetric logarithmic derivative information on a fixed retained plane K. If a one-body unitary with eigenangles bounded in absolute value by θ maps K onto K', then

    |I(K')−I(K)| ≤ 8 N^(5/2) θ.

This needs no lower bound on the nonzero eigenvalues of the reduced state. For the proof, denote the full center by ρ, its tangent by D and the full score by S. Each local tangent is a phased swap times the equal pair weight, so −Nρ≤D≤Nρ by tensoring and addition. The order persists on restriction. For reduced center σ and tangent d, the optimal Hermitian score on support is

    T = 2 ∫₀^∞ exp(−sσ) d exp(−sσ) ds.

Indeed d vanishes on the kernel by domination, integration of the derivative solves σT+Tσ=2d, and applying the same positive integral to ±Nσ bounds T between ±N on support. Extend by zero. This optimizer is even by parity invariance. Completing the square gives I(full)−I(K)=min ||S−T||² in the real state norm, with the even plane estimators lifted to the full algebra.

Second quantization U of the rotation has ||U−1||≤2Nθ on sectors of at most 2N particles by adding eigenangles. The optimizer preserves particle number by gauge invariance, and the input has support only in these sectors. Thus transporting an optimizer between planes changes it by at most 4N²θ in state norm, by expanding UTU*−T. Either optimal residual norm is at most ||S||=η√N≤√N. Triangle comparison in both directions bounds the difference of these norms by 4N²θ. Multiplication by their sum proves the assertion.

## AP1827K · PROVED · Fully delocalized exclusions not certified by paired weights
Let n≥3 be odd and N=3n−1. Use two disjoint blocks each of N/2 copies. In each block use n active copies losing one balanced u each, and also lose the normalized common sum of their b modes. Discard the remaining (n−1)/2 copies completely. Each block retains N modes and misses N modes. Rotate the first retained space towards the second missed space by an arbitrary unitary identification and a common angle θ, and similarly the second retained space towards the first missed space. These are orthogonal two-plane rotations in matched bases. For

    0 < θ ≤ 1/(400 N³)

the following hold simultaneously.

* Neither global plane contains a nonzero vector supported on a single copy.
* The paired-weight test AP1827I alone does not certify J≤5/9.
* Every direction has I ≤ η²(5N/9−10/117) + 1/50 < η² 5N/9.

### Physical comparison
Before rotation the [corrected diagonal case of AP1827Z](CONCENTRATION.md) gives at most 2η²(5n/6−25/78) by additivity of the product scores, equal to η²(5N/9−10/117). AP1827J adds at most 1/(50√N). This proves the last assertion for η=4/5. It grants collective decoding. Repeated independent blocks of any one fixed rotated example preserve its normalized gap by additivity.

### Why the previous test misses this family
Write δ=sin²θ and v=1/n. Each missed copy compression becomes δI+(1−2δ)Q₀ from its original Q₀ because cross terms connect disjoint blocks. Its spectrum lies in [δ,1−δ], proving the first assertion for both planes. On active sites Q₀ projects on u with an additional v times the b projection. The cross singular value is simple and nonzero, fixing the two paired planes. Their traces become 1 and w=v+2δ(1−v). The first has z₁=(1−2δ)²/2 and b₁=2δ(1−δ). The second has z₂=0 and b₂=(1−2δ)²v(1−v)+2δ(1−δ).

Here δ≤v/1000≤1/3000 by the angular bound. Consequently the two terms in D of AP1827I satisfy

    D₁=1/[5/2−(164/25)δ(1−δ)] ≤ 2/5+2δ,
    D₂≤(501/500)² (1500/1499)² · 25v/[43(1−v)]
       ≤ (101/100) · 25v/[43(1−v)].

The first estimate follows by multiplying by the positive denominator. The second uses w≤(501/500)v. The required D at trace 1+w is 2/5+12w/[5(3−w)]. Our bound falls strictly short since

    [1/500 + (101/100)·25/(43(1−v))] · 5(3−v)/12 < 1.

Indeed bound the first contribution by 1/400 and the second by its value at v=1/3 using monotonicity of (3−v)/(1−v), giving 1/400+101/100·125/129<1. On formerly discarded sites Q=(1−δ)I. Both pair costs have zero cross term and give D=4(1−δ)/[(43/25)δ]. The required value is (36−40δ)/(20δ). Here the paired test can supply some excess loss. To compare totals, each such site's excess is bounded by 10δ/9 since the certified loss is at most one and the required loss is (5t−2)/18.

On each active site the ratio estimate above is below 99/100. Thus required D minus certified D exceeds (1/100)·(4/5)v. Both values are below one since w≤501/1500. The derivative of D/(2+D) is at least 2/9 there. Total normalized loss shortfall over 2n active copies therefore exceeds 4·(4/5)/900. The n−1 other copies can contribute at most 1/900 by δ≤v/1000. This proves strict failure of the summed paired test.

## Boundary
This transports a strict gap and does not resolve perturbations of equality planes. The guaranteed angle shrinks with batch size. Next analyze rotations directly at an independent equality plane, where continuity alone cannot determine the sign.
