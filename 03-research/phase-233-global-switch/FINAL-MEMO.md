# CLOSED · The local onset is the global switch for the ACP2 receiver family

## Record check

[232-1](../phase-232-central-spectrum/FINAL-MEMO.md) reopens for arbitrary finite displacements. Use its exact all-sender reduction CSP1, and compare the simpler [ACP2](../phase-226-channel-polar/FINAL-MEMO.md) ellipse. [Literature](bibliography/). Priority OPEN.

## GSW1 · PROVED · Global threshold

Keep the independent uniform calibrated phase trial with ideal two signal copies, two pilots, one fixed-charge qubit transmission and the two reference pairs of FPT2. Vary all early channels and all x in [0,1] in the specific late polar settings of ACP2. Let K=k²=4b⁴, m=1/4−K, p=1/4+K. The optimal score in units of the separable benchmark is exactly one up to and including the unique b₀ in (0,1/2) solving

    (m−K)(1−m)=4K²m,

and strictly larger above it. The [rational check](checks/switch.py) gives 0.416762293353 < b₀ < 0.416762293354. This is not a converse for arbitrary late measurements.

**Proof.** Above the root CSP2 gives an achievable gain (use ACP2 directly at b=1/2). Uniqueness follows from the strictly increasing local coefficient in CSP2. At and below the root K<1/8. Put

    δ=1−x,  w=1/2−pδ,  B=1/2+mδ,  l=k√(δ(2−δ)),
    A=w²+K+l²,  R_±=A±2wk,  z=(1−√(1−t²))/2.

Here 0≤δ≤1, m≤w≤1/2, B≥1/2 and 0≤z≤1/2. By CSP1 we need √D₊+√D₋≤2B for every t∈[−1,1], where

    D_j=(R_j+m²+|R_j−m²|√(1−t²))/2 − j l m t.

At δ=0, R_j≥m², so each D_j≤R_j and the desired inequality follows. The setting δ=t=0 attains equality.

**Sign branch.** We always have R₊≥m². If R₋<m² then k<0.22. To see this, for k≥0.28 the expansion

    R₋−m²=(1/2−k)²−m²+(2pk−m)δ+m²δ²

has nonnegative coefficients since 1/2−k≥m and 2pk−m is increasing. On [0.22,0.28] minimize (m−k+px)²+K(1−x²)−m² over the whole real x line. Its minimum is (k−m)[k+m−K(k−m)/m²]>0 by p²−K=m² and the endpoint bounds in the [receipt](experiments/). Thus on the exceptional branch w<k+m and R₊=R₋+4wk<(2k+m)². Since A≥m², the sum D₊+D₋ is largest at z=0, where it equals R₊+m². This is below 1/2 since 2k+m increases to at most 0.6416 at k=0.22 and m≤1/4. Cauchy-Schwarz gives the claim strictly.

**Main branch.** Suppose R₋≥m² and δ>0. Let C=(D₊+D₋)/2=A−(A−m²)z and H=(D₊−D₋)/2=2wk(1−z)−lmt. We have C≤A≤1/4+K<2B² since A increases in x (its derivative is 2pm+2m²x). Squaring twice, the desired inequality is equivalent to

    F=B⁴−B² C+H²/4 ≥ 0.

Using |t|=2√(z(1−z)), direct expansion gives

    F ≥ δ P + Q z − 2wk l m √z,
    P=(1/2−2K)B²−K/2+K²δ,
    Q=B²(A−m²)−2w²K+l²m².

Indeed the dropped quadratic coefficient w²K−l²m² is nonnegative and the negative cross term has an extra factor (1−z)^(3/2)≤1. We have P≥1/8−K+K²δ. It suffices to show P Q ≥ w² K² m²(2−δ), by completing the square in √z.

For k≤0.22 use A−m²≥2wk, giving Q≥2wk(B²−wk)≥wk/4. Since P>0.07 and 2wk³m²≤0.22³/16<0.07/4, this suffices, strictly if k>0. For k=0 the positive δP term suffices.

For k≥0.22 we have K≥m². Then Q≥4w² Q₀, where Q₀=m(1−m)/4 is Q at δ=0. Indeed the difference is

    (B²−1/4)w² + (K−m²)(B²−w²) + l²(B²+m²).

Finally 4(1/8−K)Q₀≥2K²m² is exactly the subthreshold polynomial condition. This completes the square with strict slack for δ>0, proving the global converse.

## GSW2 · PROVED · Quadratic gain near onset

Within this same family the optimized excess is Θ((b−b₀)²) approaching from above. Here all constants refer to a fixed sufficiently small neighborhood. Indeed the large-k inequalities in the main branch continue to hold there except for the final polynomial sign. Completing the square and retaining K²δ yields

    F ≥ δ [1/8−K − 2K²m/(1−m) + K²δ].

The bracket's first three terms vanish at b₀ and have bounded derivative. Any improving setting must therefore have δ=O(b−b₀) and −F=O((b−b₀)²). To convert this to score, factor F as the product of B²−(√D₊+√D₋)²/4 and B²−(√D₊−√D₋)²/4. The second factor is at least B²−C/2, bounded away from zero there. The positive sum factor from the first difference of squares is ≥B. This proves the upper order.

For the lower order use the CSP2 path t=4K√(2δ)/(1−m). Its first-order coefficient in δ has strictly positive derivative in b at b₀, already from K/(2m). The Taylor remainder is uniformly bounded by a constant times δ² by continuity of the second derivative on a small compact neighborhood: R₋−m² and the outer radicands are strictly positive at bypass and l t is analytic in δ there. Taking δ a sufficiently small fixed positive multiple of b−b₀ proves the matching order. This prices the *mean score* only, not the optimal sample complexity of a statistical test.

## Next dependency · OPEN

All possible finite displacements in this family have now been covered. Improving the onset requires changing the receiver or other assumptions. Test an independent rotation of the second off-diagonal block of the late-pass unitary while keeping the same signal, pilot and link budget.
