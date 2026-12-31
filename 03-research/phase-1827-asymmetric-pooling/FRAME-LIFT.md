# Pricing coherent leakage by its orbital frame

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [CL–CM](LIFT-GAP.md) using the actual routed donor list and the occupancy of its tensor supports. The cyclic and split examples have different intersection projections. The weights, interval splits and convenient tolerances were selected after exploration. [Exact arithmetic](checks/frame_lift.py), [output](experiments/frame_lift.txt).

## AP1827CN · PROVED · A dimension-free frame estimate

Use the disk center and η=4/5. Of N sites take n active and wholly miss the rest. On the active sites choose u_i as in CK, a missed rank p=3n−2N projection P on their triples, and missed vectors u_i+w_i. Write W for the matrix of the active orbital columns w_i, δ=||W||² in operator norm, T_i for the local trace of P and G=Σ T_i(3−T_i). Use L=10 and ρ=18/25, or L=4 and ρ=1 if all first modes are balanced. With g=4/15 put

    V = η²(5N/9−G/720),   U = (η√n + √(30gp/ρ))².

Then

    η√(NJ) ≤ √V + √(60δ L² U).

If sites are partitioned into two groups, P preserves the groups and every w_i lies in the opposite group from i, the stronger bound is

    η² NJ ≤ V + 60δ L² U.

If w_i is supported on a single site π(i) for a permutation π, replace 60 by 15 in the first bound and by 10 in the second. Orthogonal choices are unnecessary for the general frame bound. The group condition concerns the auxiliary intersection and the witnesses, not separate physical decoders.

### Proof

Use the full-column tests of [CI](UNIFORM-LIFT.md) with the frozen CD rows and the descent of CL, only on active sites. The projected part has mean squared norm at most V because 3n−p=2N. The raw functional before projection is the full score less the tests on P. Its squared norm is bounded by U as follows.

The three lowering donors at a site have Gram bounded by (g/ρ)I. At balance the partner row contraction is a scaled unitary of norm at most one, giving Gram at most gI. The flag row changes a different occupation and costs (2/3)²g²/(8/9)≤g. Freezing and changing weights costs at most 1/ρ by CL. Distinct sites are orthogonal by charge. On expanding the recipient vectors Pj in the physical basis the squared norm sum of the contracted donors is thus at most gp/ρ by Tr P²=p.

An initial additive estimate assumed a favorable cross term without proof. We instead use the triangle inequality. For local and external tests together, the derivative list on the three remaining orbitals has squared operator norm at most 30 on columns with at most two centered sites. Each orbital derivative has squared norm at most five by [AQ](GRADED.md) and kills the identity on its own site. The adjoint sum on the donor list lies in this degree range because each donor starts on one site. Thus the squared test norm is at most 30gp/ρ.
### Frame repair

Take the minimum norm corrections from CI for each local functional and unordered edge. Write B_i for the sum of corrections to the u_i constraint. Their total squared norm is at most L²U by CK. Indeed at fixed i a local correction is odd at i and each edge correction is odd at its other endpoint and even at i by parity covariance. Thus the lists add orthogonally. The corresponding original functionals are orthogonal by site charges and centering.

On retained columns the corrections can use −w_i in place of u_i. Their unrestricted graded adjoint sum lies in centered tensor degree at most three. For a column X of degree at most three,

    Σ_i ||∂_{w_i} X||² ≤ δ Σ_k ||∂_{e_k} X||² ≤ 60δ ||X||²,

where e_k lists all four physical orbitals per site. The first inequality is the frame bound applied componentwise, also for conjugate-linear coordinates. For the second, each derivative sees only the projection onto columns centered at its own site, and the sum of the corresponding projection norms squared counts degree. This proves the first estimate by duality, then the two-axis triangle inequality.

For permutation routing each adjoint result has π(i) centered because its derivative kills identity there. At most three i occur at a fixed centered support. Cauchy and AQ give 15δ. In the split case each correction before repair is odd on the original group and identity on the other. Each repaired term is odd on both groups and is orthogonal to the projected part, which is even on both. In permutation routing the singleton foreign group site identifies π(i) for each choice of original group, hence multiplicity at most two. This proves the two improvements.

## AP1827CO · PROVED · Two routing classes at the fractional obstruction

Use n=20, N=27 with seven whole omissions as in CM. In fact any multiple of these sizes works. Use a single unit v_i per triple and an orthogonal unit d_i there. On the v modes take any rank 3n/10 projection P with constant diagonal T=3/10. Complete the missed space on active sites with

    √(1−ε) u_i + √ε d_{π(i)}

for any permutation, so δ=ε/(1−ε). These vectors are orthonormal and orthogonal to P. This includes the original cyclic Fourier example. For the split version divide the active sites equally, use three Fourier frequencies per ten sites within each group, and permute across groups. The price improves because of group parity. All comparisons below are strict exclusions of J>5/9 and in fact give J<5/9 at the listed endpoints.

### Improved ideal budget

Use CD with a=11/20 for the diagonal partner component and b=4/5 for the off-diagonal component, both scaled by s as in CD. The local partner block has rank at most one, so w=t² and f=T−t. In the CD polynomial use 2bt−b²B for the off-diagonal saving, (b−a)² in the physical diagonal cost and multiply the outgoing excess by b² by contraction. Keep the old incoming excess. The replay bounds both alternatives below by 1/50 using degree (4,2) Bernstein coefficients on t in [0,.3] and absolute imbalance in [0,.01],[.01,.1],[.1,1]. It solves the exact tensor interpolation systems on equidistant nodes. Thus V can be replaced by

    V = n[(3−T)η²·5/18 − g/50].

### Actual donor price

Write D₀=gb²/ρ. This bounds the donor Gram as in CN, including the flag. All ordered terms from site i to site j combine into one donor along v_i and one derivative along v_j times the scalar projection entry, since P acts only on these lines. Therefore the local raw norm is at most η+T√(5D₀)≤η+1.1T. Each exterior term has squared norm at most 5D₀ times the squared entry. On each unordered edge allow twice the sum of the two squares by Cauchy. The total ordered exterior mass per site is T−T². Thus use

    U = n[(η+1.1T)²+10D₀(T−T²)].

In the general permutation case the root gap per square root of active count is at least (g/50)/(2η) by rationalization. In the split case use the squared gap g/50 directly. Substituting in CN and solving for ε gives these sufficient positive values, with the exact strict thresholds in the transcript.

| Branch weights | Arbitrary permutation and P | Cross-group permutation and group-preserving P |
|---|---:|---:|
| Independent CK range | 4 × 10⁻⁹ | 3 × 10⁻⁶ |
| Balanced | 2 × 10⁻⁸ | 2 × 10⁻⁵ |

The split estimate cannot be transferred to the original unsplit Fourier example by changing the labels. No necessity, device tolerance or general passive optimum follows. The outstanding cost is the overlap of the repaired rows with the ideal part when routing does not respect a cut.
