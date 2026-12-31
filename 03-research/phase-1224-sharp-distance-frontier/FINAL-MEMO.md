# CLOSED · Exact score versus local Gaussian distance

## Record check

[Design](DESIGN.md), [screen](bibliography/), [late encoding](../phase-1223-late-probe-encoding/FINAL-MEMO.md), [charge inequality](../phase-091-paired-mixture-witness/FINAL-MEMO.md), [cyclic spectrum](../phase-1220-pentagon-loss-audit/FINAL-MEMO.md). Keep all LP1223A timing, private averaging and ideal packet assumptions. Optimize jointly over input states and permitted deletion kernels, including perfect detection. The result is a guarantee from the single mean, without tomography or knowledge of the loss kernel. It does not identify the distance of each individual state.

## SD1224A · PROVED · Local support functions

Let D be the infimum half trace distance of the pre-setting active marginal to the convex hull of fermionic Gaussian states. Write a=(2+√2)/10, b=(4+√2)/40, h=(a+4b)/6, g=(a+b)/2 and

    c₀ = g − (a−g)²/(g−h),      y₀=(a−h)/(2a−h−c₀).

The inequalities (a+4b)/10<c₀<b<h<g<a follow by substitution (or 1.4142<√2<1.4143). In particular 0<y₀<1/2.

For c₀≤c≤h use an active-space majorant L_c with charge blocks

    h,    h I,    b I+(a−b)|Φ⟩⟨Φ|,    h I,    c.

At c>b replace b by c in the last expression for the non-target two-charge eigenvalues, keeping the target eigenvalue a. Equivalently the two-sector block is max(b,c) I+[a−max(b,c)]|Φ⟩⟨Φ|. Its spectral range together with all other blocks is [c,a].

This bounds both signs of the ideal score operator after lifting by identity on the other modes. The only sharpening required in LP1223B is the three-charge estimate. A pure three-particle state occupies the orthogonal complement of some orbital u. Its pair expectation is Tr H minus the trace of H on wedges containing u. Each of the two exceptional rays of PL1220A has occupation 1/2 on u and the identity on pair space has trace three on these wedges. Hence that subtracted trace is (a+4b)/2 and the three-charge positive contribution after division by four is at most (a+4b)/8<h. The negative contribution was already bounded by h. The four-charge bound fits below c₀.

For every convex Gaussian marginal the expectation of L_c is at most

    B(c)=h+(a−h)²/(2a−h−c).

To prove this set t=max(b,c). GW1 bounds the target fidelity by p₂/2+√(p₀p₄), and trivially also by p₂. Thus the two-sector contribution is bounded by the lesser of a p₂ and (a+t)p₂/2+(a−t)√(p₀p₄). Now B(c) is the maximum of

    h x² + 2a xy + c y²,       x+y=1, x,y≥0,

at y=(a−h)/(2a−h−c). It increases from B(c₀)=g and is at least (a+t)/2: for c≥b evaluate at x=y=1/2 and use h≥c. Put u=√p₀ and v=√p₄. If p₂≥2uv, the mass (u+v)² contributes at most B(c)(u+v)² by homogeneity, and the excess p₂−2uv has coefficient at most B(c). If p₂<2uv, the inequality at 2uv remains true upon reducing the mass to p₂ because its coefficient a exceeds B(c). Odd sectors cost at most h per unit mass. This proves the bound without assuming a charge-diagonal Gaussian decomposition.

Spectral range now gives, for raw mean S,

    |S| ≤ B(c)+(a−c)D

by comparison to the nearest convex Gaussian state. Equality of the support value B(c) itself uses the Gaussian mixture below for the clipped operator, not necessarily the measured score.

## SD1224B · PROVED · Exact envelope and extremizers

For a distance budget d≥0 the maximum |S| under D≤d equals

    g+(a−c₀)d                          0≤d≤y₀²
    h+(a−h)(2√d−d)                     y₀²≤d≤1/4
    (a+h)/2+(a−h)d                     1/4≤d≤1/2
    a                                  d≥1/2.

Indeed B'(c)=[(a−h)/(2a−h−c)]² increases from y₀² to 1/4. Minimize the affine bounds over c and include the operator ceiling a. The pieces and first derivatives agree at the two interior clipping transitions.

For attainability use the active basis in which Φ=(12+34)/√2. For y in [y₀,1/2] and x=1−y, take a product of two paired vacua each with amplitudes √x,√y on empty and full. This is Gaussian by the two canonical annihilators √x a_i−√y a_j* and √x a_j+√y a_i* on each pair. Averaging a common charge phase eliminates number coherences, yielding a convex Gaussian reference with weights x²,2xy,y² on vacuum, Φ and full. It attains B(c) at the corresponding y. Move all full weight to Φ, costing half trace distance y² to that reference. The resulting marginal has weights x² and 1−x².

Realize it by a classical mixture of joint preparations. On active vacuum use the minus signal ray and exactly two auxiliary electrons in any determinant. Its reward is +h by LP1223A since the negative auxiliary scalar reverses sign. On Φ use the plus ray and empty auxiliaries for reward a. Use perfect detection throughout. The mixture has mean h+(a−h)(2y−y²), exactly the middle curve at d=y². The upper bound forces its distance to equal y².

For the first segment mix the endpoint y₀ with the attaining Gaussian input of LP1223B (score g, distance zero). For the third segment mix the endpoint y=1/2 with the pure target preparation of score a. The latter has distance exactly 1/2: GW1 bounds Gaussian overlap by 1/2, and the equal mixture of determinants 12 and 34 attains that distance. Convexity of distance bounds each mixture's cost by the interpolated cost, while strict increase of the envelope up to 1/2 forces equality. Reversing both signal signs negates the mean, and scores within [−g,g] are attainable by mixing sign choices at zero distance. In particular no stronger lower certificate from this signed mean alone can hold in this model.

## SD1224C · PROVED · Inversion and finite records

Write s=|S| and s₀=g+(a−c₀)y₀², s₁=h+3(a−h)/4. For 0≤s≤a the least possible distance is

    0                                   s≤g
    (s−g)/(a−c₀)                       g≤s≤s₀
    (1−√((a−s)/(a−h)))²               s₀≤s≤s₁
    (s−(a+h)/2)/(a−h)                  s₁≤s≤a.

The envelope is concave as an infimum of affine functions. It therefore also bounds the absolute average conditional mean by the envelope of the average conditional distance along each history. For 100000 launches with the finite gate of LP1223C and the positive direction fixed in advance, apply the inverse at max(0,observed mean−0.0083) with at least 95 percent coverage by LP1223C. If that argument exceeds a, flag inconsistency with the assumed model at this confidence level. For a direction chosen after inspection replace 0.0083 by 0.0095 and use the absolute sample mean: two tails cost at most 2 exp(−100000·0.009²/2)<0.05 plus the deterministic 0.0005 gate allowance in the threshold. This is inference on the average conditional distance. No measured records or finite-sample optimality are asserted.

## OPEN

The exact frontier is for the cyclic report and trusted late encoders. Compare additional recorded statistics, control leakage, receiver changes and experimentally feasible couplings. Independent priority and all program gates remain open.
