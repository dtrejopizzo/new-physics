# CLOSED · A central correlation lowers the achievable onset

## Record check

[226-2](../phase-226-channel-polar/FINAL-MEMO.md) reopens by freeing the middle signal sector. Unlike [231](../phase-231-uniform-rigidity/FINAL-MEMO.md), this is an achievable-side optimization for fixed decoder settings. [Search](bibliography/). Priority OPEN.

## CSP1 · PROVED · One real parameter suffices for the sender

Keep the full ACP1 model, notation and normalization. Fix the ACP2 late polar unitaries at receiver setting x in [0,1]. Here x denotes a setting throughout. Write k=2b², p=1/4+k², m=1/2−p and

    W=[0 B; C 0],    B=wI+i l Z,    C=mI+kX,
    w=m+p x,    l=k√(1−x²).

The best normalized score for these fixed polar pairings over every early channel is the maximum over −1≤t≤1 of

    J(x,t) = p+mx + (√D₊ + √D₋)/2,
    R_j = (w+jk)²+l²,
    D_j = (R_j+m²+|R_j−m²|√(1−t²))/2 − j l m t,    j=±1.

**Proof.** In ACP1 the center isometry is equivalent to a state ρ on message Q and ideal reference R with R marginal I/2. Indeed purify it on E and take the two R slices multiplied by √2. The outer columns remain free as in ACP1. The optimized center objective is concave in ρ: purify a convex mixture by orthogonally flagged purifications and stack the corresponding outer isometries with the same square-root weights. All required column inner products survive and the objective averages. Enlarging E here does not help since the six columns together use at most twelve environment vectors after slicing Q. Different purifications are equivalent by environment isometries by Schmidt decomposition.

Conjugating ρ by Z on Q negates W and preserves the optimized objective by negating the outer columns. Thus dephase Q by averaging. Write the resulting diagonal blocks as (I±T)/4 with T Hermitian of norm ≤1. Two more symmetries apply:

* Complex conjugation followed by X on R leaves W invariant under the same antiunitary operation. It maps T to X conjugate(T) X. The real pairing is unchanged by conjugating the columns and rotating their R indices.
* Simultaneous X on Q and R takes W to W* (adjoint), interchanging the outer columns in the real pairing. It maps T to −X T X.

These commuting actions on T allow averaging to retain only T=tY. Here X,Y,Z are Pauli matrices. No free random key is needed: the mixture is realized by the local isometry just constructed. This correlation is in the *ideal-pair representation* of the score. No extra entanglement across the link is supplied.

For clarity let P=(I+tY)/2 and Q₁=(I−tY)/2. The central columns have zero overlap with either transformed slice group because the central density is message diagonal and W off diagonal. The ACP1 projection therefore changes nothing. Writing superscript T for ordinary transpose and * for adjoint, the Gram blocks for the ordered groups W* h, W h are

    G11=(B* P B + C Q₁ C)^T,
    G22=(C P C + B Q₁ B*)^T,
    G12=(C P B + B Q₁ C)^T,    G21=G12*.

Indeed entry (s,r) contracts the conjugated first slice at s against the second at r, hence the transpose after the partial contraction. A preliminary formula with the wrong ordering produced a negative eigenvalue at a pure endpoint and was rejected. At t=0 the two orderings agree for these blocks.

To verify the spectrum, let τ denote Pauli matrices on the two groups. With g=(w²+l²+m²+k²)/2 and a=(w²−l²−m²+k²)/2, expansion gives

    G = g I + (mk−wlt) I⊗X − at τ_z⊗Y
        + (wm−lkt) τ_x⊗I + (wk−lmt) τ_x⊗X − (ml+wkt) τ_y⊗Z.

It commutes with τ_x⊗X. In sector j the scalar is g+j(wk−lmt) and the two anticommuting traceless coefficients are mk−wlt+j(wm−lkt) and −at−j(ml+wkt), since (τ_z⊗Y)(τ_y⊗Z)=τ_x⊗X. Subtracting their squares from the scalar square gives determinant (R_j−m²)²(1−t²)/4. Each sector contributes the square root of its trace plus twice its determinant square root, all under the outer radical, to tr √G. Dividing by 2√2 and adding the unchanged failed-sector contribution p+mx proves the formula. At t=0 it reduces exactly to ACP2.

## CSP2 · PROVED · An improved achievable boundary

For fixed 0<b<1/2 put x=1−δ, t=s√(2δ). At δ=0 one has √R_j=1/2+jk>m. Thus in a sufficiently small right neighborhood the absolute values can be removed with positive sign. The expansion is

    J=1+δ [−1/2 + k²/(2m) + k² s − (1−m)s²/8] + O(δ²).

Indeed D_j has linear coefficient −2p(1/2+jk)+2k²−2jkm s−[(1/2+jk)²−m²]s²/2. Use (1/2+k)(1/2−k)=m. For each fixed b,s the products l t and l² are analytic in δ on a neighborhood of zero, with positive radicands there in the simplified expression. The remainder is bounded by half the maximum absolute second derivative on a sufficiently small closed interval times δ². No uniform limit at m=0 is used.

Choose s=4k²/(1−m). Strict gain follows whenever

    −1/2 + k²/(2m) + 2k⁴/(1−m) > 0.

The left side increases strictly in k² since m=1/4−k² and the last quotient also increases. Its unique zero in b lies in (0.416762293353,0.416762293354). At b=1/2 use ACP2 directly. This is a sufficient onset, not a converse even for all x,t. At b=0.418 take x=195/197 and t=7/100. The [rational certificate](checks/spectrum.py) proves J≥1.000054321991 while every mixed-center ACP2 setting is at or below one. It also independently constructs the complex Gram blocks and checks both sector invariants in 80 cases, including endpoints. [Receipt](experiments/spectrum.txt). These checks supplement the proof. The example is too small a gain to establish finite-shot feasibility.

## Next dependency · OPEN

Decide if a finite displacement beats the local onset. In particular, compare the superlevel set of the two radicals with the tangent at bypass, treating the sign change in R₋−m² separately. The unrestricted receiver and hardware audit remain open.
