# CLOSED · Two holes distinguish full and marginal Fisher scores
## Record check
[Screen](bibliography/). Reopen [1733 C](../phase-1733-folded-signs/FINAL-MEMO.md) by keeping both detailed arms. Frequencies selected for the comparison after deriving the moment formula. Priority OPEN.

## FH1734A · PROVED · Two-row replacement
Use g≥3 pairs, common disk input at y=0, x near zero, ideal capture and the Fourier bank of [1730 A](../phase-1730-aligned-bank/FINAL-MEMO.md). Rotate axes so X is computational Z and Y is real Pauli X. In each arm occupy all positive-spin frequencies except zero, adding a negative-spin output at k in plus and h in minus. Let k,h be nonzero modulo g. Denote the resulting full word by W(k,h). Use Fourier phases z_j=exp(2πikj/g), w_j=exp(2πihj/g).

Use the local ordered symmetric input basis 00,(01+10)/√2,11 and an orthogonal normalized singlet. After restricting output bras to one electron in each original input, the four split bras (++), (−+), (+−), (−−) are, up to a common sign,
    r=(√2,1,0), p=(0,1,√2), q=(√2,−1,0), l=(0,1,−√2)
in units 1/(2√2). Indeed the splitter gives minus the symmetrized product of the two analyzer bras. The double bras in either arm are singlets of magnitude √2 in these units, by taking the determinant on the two orthogonal spin rows. For probabilities equip these vectors with the inner product weighted by (1+x)²,1−x²,(1−x)² and the singlet by 1−x². This includes the input density after extracting a further factor 1/4 per pair, hence total probability scale 32^(−g).

With tensor factors not displayed filled by r, the all-split part of the word bra, ignoring a common phase, is
    g^(−2) [Σ_i z_i w_i l_i + Σ_{i≠j} z_i w_j p_i q_j].
For each unordered pair i,j there is also a two-singlet term with coefficient of magnitude
    2 g^(−2) |z_i w_j+z_j w_i|.
To see this, expand each set of g−1 unchanged Fourier rows in localized positive rows. The cofactor for missing site i is the conjugate zero-frequency entry times the full Fourier determinant, with the sign of inserting the replacement at i. Expand the replacement row itself in localized negative rows. Each arm gives two factors 1/√g. With holes at i,j the two replacements must land at those sites as a multiset because every site has exactly two incoming electrons. Filling each arm's own hole gives the split terms. Filling the other arm's hole transposes the two inserted rows in the site-ordered determinant, a common minus for both assignments. The local double bras occur once in each arm, so their product has the same sign in either assignment. Distinct singlet sets are orthogonal at every x since the identical two-spin density preserves exchange symmetry.

## FH1734B · PROVED · Probability and score
Write R=⟨r,r⟩=3+4x+O(x²). Use the weighted inner product divided by R from here on. Set μ_p=⟨r,p⟩, likewise for q,l, and P=p−μ_p r, Q=q−μ_q r. Define
    v=‖P‖², w=‖Q‖², c=⟨P,Q⟩,
    L₀=‖(1+μ_q)P+(1+μ_p)Q‖².
Because the two phase sums vanish and l=r−p−q, expansion by the number of factors orthogonal to r gives the squared norm, after removing (R/32)^g/g⁴,
    g(g−1)[vw+4(1−x²)²/R²]
    + (g² 1_{k=h}−g)[c²+4(1−x²)²/R²]
    + g L₀ + g² 1_{k+h=0}(μ_l−μ_p μ_q)².
Indeed the two-site direct terms have g(g−1) identical diagonal contributions and the reversed assignments have phase sum |Σ z_i conjugate(w_i)|²−g. The two-singlet terms give the same two combinatorial coefficients. The one-site component is the centered part of l−μ_q p−μ_p q. The all-r amplitude contains Σ z_i w_i.

For transparent differentiation put b=1/R and retain only constant and linear terms (all omitted terms are analytic O(x²) at fixed g). Then μ_p=μ_l=b, μ_q=1−2b, v=6b−1−b², w=4b−4b² and c=−2b+2b². Multiplying the four bracket coefficients by R⁴ gives respectively value and derivative pairs (100,224),(52,160),(128,384),(4,0). Thus, writing E=1_{k=h}, O=1_{k+h=0},
    C=100g(g−1)+52(g²E−g)+128g+4g²O,
    H=224g(g−1)+160(g²E−g)+384g,
    Pr₀ W=(3/16)^g C/(81g⁴),   score_x W=4(g−4)/3+H/C.
These are exact central values. The local expansions use polynomial inner products and denominators bounded away from zero near zero.

## FH1734C · PROVED · Strict information beyond one resolved arm
Fix h=1 and compare k=1 with k=g−1. The minus word and both plus totals coincide. The score difference is
    384g/(152g−24) − 224g/(104g−24)
    = g(5888g−3840)/[(152g−24)(104g−24)] > 0.
Denote the two probabilities by p₁,p₂. For every common coarse score the squared residual on these two outcomes is at least p₁p₂/(p₁+p₂) times the squared difference, by minimizing over its value. By conditional score projection this bounds the full x Fisher increment over the 1733 x marginal. The exchanged construction applies to y by arm symmetry. In particular the full trace exceeds the sum of those axis-specific projections for every g≥3.

The displayed two-word certificate scales as Θ((3/16)^g/g²), since both C/g² have positive limits and the score difference tends to a nonzero constant. Even summing this family over polynomially many frequency choices cannot give an extensive contribution: the total probability is exponentially small and the input score is bounded by 2g. Strict improvement over the marginal does not imply crossing its upper bound. OPEN — control typical words with many replacements and establish whether their joint increment is extensive. All pillars remain open.

## FH1734D · NUMERICAL · Independent determinant check
[Replay](experiments/local.txt) enumerates all input spin words at g=3,4 and computes the amplitudes by a subset recurrence adding one row and its inversion signs. The integer pairs represent third or fourth roots via ζ²=−1−ζ or ζ²=−1. Squared norms divide by (4g)^(2g) 2^g for the input probabilities, splitter, Fourier and minus spin normalization. Differentiation weights each word by its computational magnetization. All five probability ratios to B are one and both score columns coincide. An initial bit_count call was unsupported by the local interpreter and was replaced with binary digit counting.
