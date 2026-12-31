# CLOSED · Exact full-area activation
## Record check
[Coverage](bibliography/). DERIVED. Revisit the open endpoint in 1488 C with a joint constraint on four gradients at one output. The determinant complement bound below was found after design. Keep [1480](../phase-1480-global-readout/FINAL-MEMO.md) conventions for the disk and the refined measurement class of 1482 A. The probability vector p of endpoint flips is fixed, known and independent across copies. No sign side channel. Both endpoints lie inside the four collected orbitals.

## SP1489A · PROVED · Directional hull
In the real structure J of 1481 (signed conjugate complementation), fix any real unit direction ξ and simple unit output w. Write w=(X+iY)/√2 with real orthonormal X,Y since w is orthogonal to Jw. Split ξ by even and odd endpoint occupation E,F with squared norms e,g summing to one. The controlled sign sends ξ to i√e u + √g v for real units u in E and v in F since complementary even patterns have opposite gate signs. Choose arbitrary units for absent components.

A single endpoint flip Z anticommutes with J. Thus −iZ is real orthogonal, squares to −I and sends u,v to perpendicular partners u',v'. The double flip is +I on E and −I on F. Let a,b,c,d be the two real coordinates against X,Y of u,u',v,v' respectively. Define

    x=e|a|²+g|c|²,   y=e|b|²+g|d|²,
    z=2√(eg) det(a,c),   t=2√(eg) det(b,d).

Up to exchanging labels within each pair, the four squared overlaps of w against the gated and flipped ξ are

    r=((x+z)/2,(x−z)/2,(y+t)/2,(y−t)/2).

Indeed the single flip interchanges the two real frames up to a common phase. Nonnegativity gives |z|≤x, |t|≤y. Crucially the four rows form a contraction by orthonormality. With rows viewed as columns in outer products,

    aaᵀ+ccᵀ ≤ I−bbᵀ−ddᵀ.

Taking determinants (monotone by ordered eigenvalues) gives det(a,c)² ≤ (1−|b|²)(1−|d|²)−(b·d)². Weighted AM–GM gives |z|≤1−y and likewise |t|≤1−x.

Hence r lies in the convex hull of zero, the four coordinate units and H=(1/2,...,1/2). For S=x+y≤1 use weights r and 1−S at zero. For S≥1 put S−1 at H and r_i−(S−1)/2 at the units, nonnegative by the complement bounds. This is a uniform enclosure. No assumption that vertices are independently selectable at each output is needed.

## SP1489B · PROVED · Exact activation and bounded gain
Set κ=25/199, f(q)=q(q−1/2)/(1−κ+2κq), D=Σ_i f(p_i). Its second derivative is 2(1−κ)/(1−κ+2κq)^3. Convexity and f(0)=f(1/2)=0 give

    f(p·r) ≤ Σ_i r_i f(p_i) − (S−1)_+ D/2.

For D≤0 replace each coefficient f(p_i) by f(p_i)−D/4 before interpolating (a majorant exact at H and zero). For D>0 retain the display.

For every refined output choose ξ successively as the two real eigenvectors of the noisy effect restricted in real quadratic form to the rotated signal plane. The resulting p·r are its eigenvalues l,h. Integrate over both directions and all outcomes with refinement weights. Each r_i integrates to 2 by completeness at fixed label and basis independence of the plane trace. Thus ∫[f(l)+f(h)] over outcomes alone is at most 2 max(D,0). By 1482 C the central trace in units of 4/199 satisfies

    R = ∫ (l−h)²/[1−κ+2κ(l+h)]
      ≤ ∫ Σ_{q=l,h} q²/(1−κ+2κq)
      ≤ 1+2(1−κ) max(D,0).

Here q²/(1−κ+2κq)=q/2+(1−κ)f(q). Passive occupation readout after rotating the desired disk axis into counts ignores the diagonal gate. The graph setting of 1480 D attains 1/2+Σ p_i²/(1−κ+2κp_i)=1+(1−κ)D. Therefore strict leading gain is possible iff D>0. For D≤0 the leading squared disk minimax constant is exactly 199 by 1482 C (uniform conditional bound and shrinking prior). For D>0 the same argument bounds the liminf of n times risk below by 199/[1+2(1−κ)D], and the randomized graph estimator bounds the limsup above by 199/[1+(1−κ)D].

For symmetric errors, p=(u,(1−u)/3,...), u=(1+3s)/4, strict convexity gives a unique crossing for 0≤s≤1. By [exact checks](experiments/) it is between .600122 and .600124. This resolves the full-area threshold left by 1488 C.

## Open magnitude and failed sharpening
The original question remains open for D>0. A tempting improvement needs integrated H weight at least two over both eigenvectors. Completeness alone gives ∫S=8 against mass 12 so Jensen only gives zero. The abstract hull even permits mass two at each unit and four at zero without H. This defeats that relaxation, without establishing a physical counterexample. Next test the coupled eigenvalue constraints for D>0. No inference about partial bypass, hardware or a universal principle.

## SP1489C · PROVED · Two graph directions attain the upper branch for sparse errors
Post-design test of the two eigenvalues together. Identify the four labels with the bit group G of order four under XOR. With a,b each ±1 the graph words
    w_ab=(13+b14+a23−ab24)/2
are orthonormal, with self-wedge ab times the positive volume and mixed wedges zero (the mixed coefficient is (a+a')(b+b')/4). Multiply each negative-square word by i so all squares are positive. Flips permute the corresponding rays by translation. Choose the word at zero and the word at any nonzero shift δ as g,h after these phase adjustments. Exactly as in 1480 C, the simple complementary pair (g±ih)/√2 can be prepared as the two encoded basis words by one passive input rotation. Indeed the two self-wedges vanish and their mutual wedge has modulus one. The detector is the same local X readout after the gate. For each label the pulled-back effect is diagonal in the graph rays, so its off-diagonal matrix element between g and h vanishes. At logical output j the two weights are p_j and p_{j+δ}. The two double outputs have both weights zero.

Thus, with a₀=1−κ and b₀=2κ, the attained ratio is
    Rδ=Σ_j (p_j−p_{j+δ})²/[a₀+b₀(p_j+p_{j+δ})].
The uniform risk guarantee of 1480 D applies for Rδ>0 with u replaced by the sum in the intercept and εu by the difference in the slope. Explicitly for a uniform disk axis n and fair independent polarity σ the outcome probability is B_j+σ c_j n·θ with c_j=H(p_j−p_{j+δ}), B_j bounded above by the worst central B*_j=Q+(P−Q)(p_j+p_{j+δ}). Here H=1/25 denotes the coherence scale. With J=Σ c_j²/B*_j=4Rδ/199 report 2σ n c_j/(JB*_j), zero off the four outcomes. Polarity and axis averaging give mean θ and second moment ≤4/J, hence risk ≤199/(N Rδ) for N independent shots.

For support size at most two choose δ outside the support difference set (size at most two). The translated supports are disjoint. Then
    Rδ=2Σ_j p_j²/(a₀+b₀p_j)=1+2(1−κ)D.
Here D≥0 by convexity on the two occupied slots with minimum at equal weights. This saturates B over the full refined class and gives exact leading constant 199/Rδ. It refutes global optimality of the single-graph setting whenever these weights are unequal. For deterministic signs Rδ=199/112 versus the single-graph 311/224. The resulting risk guarantee at 100000 shots is .00112. This prices neither control bandwidth nor calibration.

## SP1489D · PROVED · Strict correction for full support
Let D>0 and m=min p_i. For the two directions write S₁,S₂ as in A, W=Σ_j(S_j−1)_+ and T_j=min(S_j,1). The interpolation in B costs (1−κ)DW/2 per output relative to the uncorrected linear majorant. Furthermore the scalar separation step in B loses at least
    2lh/[a₀+b₀(l+h)] ≥ 2m² T₁ T₂/(1+κ)
since l+h≤1 by unit trace and l≥m S₁, h≥m S₂. As T₁ T₂≥T₁+T₂−1, integrating yields ∫(W+T₁ T₂)≥8−6=2. Therefore
    R ≤ 1+2(1−κ)D − min((1−κ)D,4m²/(1+κ)).
This strictly separates every full-support activating law from the sparse upper formula, even for a supremum. It does not identify the exact optimum there. Example s=.9 gives Rδ=2s²/(1+κs) above the single-graph setting even with all four labels present. Thus the sparse improvement persists with imperfect signs. The next issue is the achievable joint overlap cost under continuous physical controls. No macroscopic hardware conclusion follows.

Closed by the prespecified counterexample criterion. Next price the control accuracy needed for the two-direction advantage before further abstract optimization.
