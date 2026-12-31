# Deterministic control of coherent overlap by local flag parity

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [CP–CR](OVERLAP.md) without random phases, common frames or a zero moment. Keep the minimum-norm correction. The first trial bonus 1/10 failed the chosen Bernstein test. The [rational replay](checks/local_parity.py) checks the final [bounds](experiments/local_parity.txt). The argument controls an upper certificate and does not identify an attained Fisher information.

## AP1827CS · PROVED · Local parity accounting

Use [CN](FRAME-LIFT.md) with the ratios of [CK](LIFT-GAP.md). Let Z_i flip both flag orbitals a_i,c_i only at site i. Assume w_i has no component along either of these two local orbitals. It can contain flags at other sites. Let F denote the full raw functional as a Riesz column before kernel projection, Y the projected part, B_i the combined minimum-norm correction at i and E_i its signed repair. Use the direct sum norm averaged over axes. Set

    R_i = ||odd_i F||²,   R = Σ R_i,   V₀ = ||Y||²,   ||F||²≤U.

Here odd and even refer to Z_i, different from parity of the entire site. Then for arbitrary W with δ=||W||²,

    |Σ ⟨Y,E_i⟩|² ≤ δ L² R (5U+55V₀).

For single-site permutation routing the last factor can be replaced by 5(U+V₀).

### Proof

The center and the score preserve each local flag number. The kernel projections commute with Z_i. In the correction list the i derivative changes sign under Z_i, while other derivatives commute. Uniqueness of the minimum-norm solutions and the inverse bound L imply

    ||odd_i Y||² + ||even_i B_i||²/L² ≤ R_i,
    Σ ||B_i||²/L² ≤ U−V₀.

Indeed decompose the raw functional into orthogonal local and unordered edge sectors as in CN. The discarded component in each sector pays for the entire correction list there. At a fixed i these lists add orthogonally by whole-site parity at the other endpoint. The same decompositions remain orthogonal after splitting by Z_i, which preserves site charges.

The repair preserves Z_i parity since w_i is unchanged by Z_i. The odd part therefore pairs only with odd_i Y. Its total absolute pairing is at most

    √(Σ ||odd_i Y||²) √(5δ L²(U−V₀))

by AQ and the column length bound. For the even parts CN's degree-three frame estimate gives total absolute value of the summed pairing at most

    √(Σ ||even_i B_i||²/L²) √(60δ L²V₀).

For permutation routing replace 60 by 10 by CP's multiplicity argument, unchanged because Z_i preserves centered supports and whole-site parities. Cauchy on the two terms proves both inequalities.

In particular, if the residual plane uses only partners at i, the raw rows preserve Z_i, so the i cross term vanishes even with flag leakage at other sites. For pure partner routing on all sites and a permutation without fixed points this removes all overlap, regardless of d at the destination. If also there are no two-cycles, the errors are mutually orthogonal. Indeed splitting d into partner and flag parts gives odd flag sets {i} and {i,π(i)} respectively, distinct between sources. Thus 10 in the squared error price drops to 5 in that case.

## AP1827CT · PROVED · Arbitrary residual rank

Keep CS and CN's general CD donor choice. Write d=g/ρ, A=η²·5N/9, b=η²/720 and G=Σ T_i(3−T_i). Then

    η² NJ ≤ A − bG/2 + δ L² [60U + 40d(5U+55A)/b],

where U=(η√n+√(30dp))². In particular the allowance above the benchmark scales at most linearly in squared orbital leakage uniformly in batch size, since n≤N and p≤N. This requires no rank-one local compression, spectral homogeneity or small-trace cap. The local flag restriction on w_i still applies.

To see this let f_i be the diagonal of P at the remaining flag z_i. Only rows with exactly one index equal to z_i contribute to odd_i F. Indeed partner donors preserve the local flag number and flag donors lower it. On a local block these are at most four ordered entries and on each incident edge at most six. Each coefficient has functional norm at most √(5d) before multiplication by the projection entry. By Cauchy within the orthogonal sectors,

    R_i ≤ 30d · 2f_i(1−f_i) ≤ 20d T_i(3−T_i).

The first mass follows by idempotence. For the second use f_i(1−f_i) bounded by the sum of the three diagonal Bernoulli variances, itself at most T_i(3−T_i)/3. Thus R≤20dG. Apply CS, the ideal bound V₀≤A−bG and the squared repair estimate 60δ L²U. Absorb twice the overlap by bG/2 plus the displayed remaining price via the scalar square inequality. No sign assumption is needed.

## AP1827CU · PROVED · Optimized phases in the fractional family

Use CO's line projection with T=3/10 and CP's a,m,u,D₀. Allow arbitrary CK frames and phases. Write q_i for the squared flag component of the unit vector v_i. With β=2g/25 and r=5T(1.46)²D₀,

    V₀ ≤ n(a−m) − β Σ q_i,    R ≤ r Σ q_i.

For the first inequality the replay repeats CO's polynomial certificate with f=Tq_i, subtracting an additional 2q_i/25 in g units. The two extreme mean weights still give strictly positive margins over 1/50 on all three strips. For the second, the flag donor has norm at most .46√D₀ since its squared norm is at most (4/9)g²/((8/9)ρ). On an edge the odd terms use either the flag derivative at i with the other donor or the flag donor at i with the other derivative. The sum of their norms is at most √(5D₀q_i)·1.46 times the scalar entry modulus. The same bound holds locally since the other leg is then the partner component. Squaring and summing the incident sectors uses Σ_j |P_ij|²=T in line coordinates.

For permutations with no fixed points, CS and completion of the square in √(Σ q_i) give

    η² NJ/n ≤ a−m + δ L² [10u + 5r(u+a)/β].

Fixed points are allowed if their leakage lies in the partner plane. For arbitrary dense W satisfying CS in the same line geometry, replace the bracket by 60u+r(5u+55a)/β. Here δ is the operator norm squared, without a per-site interpretation for general W. In both versions the projection and witness hypotheses of CN are required.

In the permutation family δ=ε/(1−ε). Since na=η²N·5/9, strict exclusion holds below the following exact ε thresholds, even for adversarial phases selected with knowledge of all frames.

| Branch geometry | Strict upper endpoint |
|---|---:|
| Independent CK ratios | 144/1129282453 |
| Balanced | 1250/1075844033 |

This includes the original cyclic Fourier projection with arbitrary leakage signs and nonzero trace moment. The result bounds the worst phase choice without claiming its identity or that the cross term vanishes. Large leakage and unrestricted local flag errors remain open.
