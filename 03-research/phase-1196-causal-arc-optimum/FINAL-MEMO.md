# CLOSED · Exact minimax reference cost under adversarial arc drift

## Record check

Reopen [1195-2](../phase-1195-paired-reference-normalization/FINAL-MEMO.md). Use its paired normalizer, now within shorter segments, and the score comparison of [1194](../phase-1194-adaptive-reference-law/FINAL-MEMO.md). The main issue is causal orientation when the next segment can move anywhere on the allowed arc. [Search](bibliography/) is preliminary. The [checks](checks/) cover examples only.

## CAO1196A · PROVED · Law

Use the ideal delayed-label disk experiment of 1195. There are B blocks of m slots each, N=Bm. In each block the exogenous unit phasors belong to an unknown arc of known length Δ, with arbitrary reset between blocks. Each slot consumes one signal or one unit reference. Choices precede fresh labels. Only classical history crosses slots. Allow independent flagged erasures with fixed survival η in (0,1], where an erased shot gives no parameter information. The retained receiver can measure either Cartesian projection in any rotated axes by storing Bob until disclosure as in 1185. Let R be minimax squared complex error including pilot costs.

For 0<Δ<π set c=cos(Δ/2), d=sin(Δ/2) and

    r₀ = min(1, 1/√(2(1−d))),
    S = √(1−c²r₀²) + 1 + r₀(1+d).

For m tending to infinity with any B≥1,

    lim (N/4) R = S²/(4η c²).

The lower bound holds for all single-copy measurements, even with early disclosure. The upper protocol uses only causal choices. At Δ=0 the no-loss limit is 1195A. For Δ≥π the raw minimax risk equals one: independent fair antipodal phases erase every signal and reference on averaging. The average risk over antipodal unit targets is then at least one, attained by reporting zero.

The lower bound follows from 1195D: use random signs about an unknown center, with unknown mean modulus v>c. Erasure multiplies each conditional score cost by η, so that the previous lower envelope is divided by η. Take v down to c. Maximizing √(1−c²r²)+1+r(1+d) gives the displayed radius by differentiation and concavity, approaching r=1 from inside when necessary. The maximum moves to the boundary at Δ=π/3. This is a change in the least favorable radius of the bound, not a discontinuity of risk.

## CAO1196B · PROVED · Causal implementation

Use L=floor(√m) segments of length l=floor(m/L) in each block, ignoring the remaining fewer than L slots. Write p_j for the complex mean phasor in segment j and w_j=|p_j|²≥c². Let x be the target and r=|x|. Choose positive fractions

    (a,b,g,f) = (√(1−c²r₀²), 1, r₀ d, r₀) / S,

where r₀ d denotes r₀ times d. Here a≤b and g≤f. In each segment use the six random groups of 1195B along unit axes u,v chosen before the segment. Their fractions are a,b,g/2,g/2,f/2,f/2 with bounded rounding and equal sizes in each pilot pair. The two signal means form Y in axes u,iu. The two radial reference means C₁,C₂ and two tangent means D₁,D₂ form

    Z=v[(C₁+C₂)/2+i(D₁+D₂)/2],
    F=Y conjugate(Z),    G=C₁C₂+D₁D₂.

Use only survivors in each group. If any group is empty set all reported statistics to zero. Conditional on positive survivor counts, surviving slots are uniformly disjoint samples of those sizes. Therefore E(F−xG | past)=0 exactly, and E(G | past)=Pr(no empty) (l w_j−1)/(l−1)=w_j+O(1/l). All expectations condition on a fixed path. The means of Y,Z approximate xp_j,p_j with mean square O(1/l), uniformly in past axes. Indeed sample means have this precision for fixed positive fractions, as detailed below.

### Orientation without a forecast

Maintain two disk predictions z for the next values t_j=xp_j and t_j=p_j respectively. Reset both to zero each block. Use their directions as u,v with arbitrary fallback at zero. After each segment update each prediction by projecting

    z − L^(−1/2) · 2 |Z|² (z−T)

onto the unit disk, with T=Y or Z respectively. Both measured vectors are bounded by √2. The displayed gradient estimate differs in expected norm from 2w_j(z−t_j) by O(l^(−1/2)) by boundedness and the mean square estimates. No independence of weight and response is required.

For each constant comparator z₀ in the disk, expand the squared distance to z₀ after the update and use nonexpansiveness of projection. Summing and using the uniform gradient bound gives an upper bound O(√L) on the sum of estimated gradients dotted with z−z₀. Replacing by true gradients costs O(L/√l) in expectation. Convexity thus bounds expected cumulative weighted squared prediction loss by the constant comparator loss plus o(L), uniformly per block. Squared projection perpendicular to the chosen direction is at most squared prediction loss, including for a zero prediction.

Choose as comparator the point of modulus c at the arc midpoint for the reference, and x times that point for signal. Since the projection of p_j onto the midpoint is at least c, the respective squared distances are at most w_j−c² and r²(w_j−c²). Hence, writing β_j and ζ_j for the tangent components of xp_j and p_j in the selected axes,

    Σ w_j E β_j² ≤ r² Σ w_j(w_j−c²)+o(L),
    Σ w_j E ζ_j² ≤     Σ w_j(w_j−c²)+o(L).

These comparators are used only in the proof.

### Sampling covariance and leading variance

Write δY=Y−xp_j and δZ=Z−p_j. At the population means, the constant part of F−xG is zero and the linear part is

    conjugate(p_j) (δY−x δZ).

Indeed the derivative of G is twice the real part of conjugate(p_j)δZ. The rest is quadratic. For each group of original size n proportional to l, the binomial survivor count k has probability exponentially small of falling below ηn/2: apply Markov to exp(−tk) for small positive t, since tη/2+log(1−η+η exp(−t)) has negative derivative at zero. Thus the inverse count on positive counts averages to (1+o(1))/(ηn) by concentration and boundedness on the good event. The fourth moment argument of 1195C applies conditionally to every such uniform subsample, giving O(l^(−2)) fourth centered moments about population means even after the exceptional events. This proves the earlier mean square claim and makes the quadratic remainder negligible at variance order 1/l.

For precision, write the linear combination δY−xδZ using vector coefficients b_i for the six scalar means. Let m_it be their respective possible bit means at slot t, with population means M_i and population covariances V_ij using divisor l. Then Σ_i b_i m_it=0 for each t because both settings encode the same phasor. Conditional on surviving sample sizes k_i>0, the variance of group i is

    (1−M_i²)/k_i − (1−1/k_i)V_ii/(l−1),

by adding bit noise and sampling variance. Covariance between distinct group means is −V_ij/(l−1) by uniform ordered distinct sampling. The terms involving the full matrix V cancel in the linear combination since the slotwise sum vanishes. Only the additional Σ ||b_i||² V_ii/[k_i(l−1)] remains, of order O(l^(−2)) in expectation. This cancellation is needed for arcs of fixed positive width.

Consequently ηl times the conditional second moment of F−xG equals, up to uniform o(1),

    w_j { (1−r²w_j)/a + 1/b + (1/a−1/b) β_j²
        + r² [(1−w_j)/g + 1/f + (1/g−1/f) ζ_j²] }.

By the prediction inequalities the expected sum per block is bounded above by

    Σ w_j [(1−c²r²)/a + 1/b + r²(d²/g + 1/f)] + o(L).

The bracket is affine in r² and equals S² at r₀. Its slope is S[(1+d)/r₀−c²/√(1−c²r₀²)], zero at an interior maximum and nonnegative at the boundary maximum. Thus it is at most S² throughout the disk.

### Aggregation

Average F and G over J=BL segments. Report the projected ratio when Ḡ>c²/2 and zero otherwise. The centered numerator increments F−xG are martingale differences, so the preceding bound gives

    E|F̄−xḠ|² ≤ [S² w̄+o(1)]/(η l J),

where w̄ is the deterministic mean of w_j over all segments. The denominator increments about their deterministic conditional means have conditional second and fourth moments O(1/l) and O(1/l²). Their sum has fourth moment O(J²/l²): in the fourth-power expansion with preceding sum H, the linear increment term vanishes, the quadratic term costs O(E H²/l), the cubic term O(E|H|/l^(3/2)) by conditional Hölder, and the last term O(1/l²). Use E H²=O(J/l) and sum. Thus for any fixed 0<ε<c²/2 the event |Ḡ−w̄|>ε has probability O_ε(N^(−2)) for sufficiently large m, including the O(1/l) mean correction. Projected loss is at most four there. Otherwise divide the numerator bound by (w̄−ε)². Since lJ/N tends to one and w̄≥c², letting ε decrease to zero proves A.

## CAO1196C · PROVED · Classical prefix comparison

For the same erasure rate on both arms, suppose the pre-disclosure common record has uniform center trace cap q<1 per surviving shot, as in [1194C](../phase-1194-adaptive-reference-law/FINAL-MEMO.md). In the lower experiment of A both signal and reference radii are ≤1. The weighted disk trace costs of the two column pairs in 1195D are therefore ≤(1+q)/2 by 1194B. The normalized classical liminf is at least 2/(1+q) times the optimum in A. In particular the strict ideal separation at three and four noisy prefix bits persists at every fixed 0<Δ<π. This uses the same hint and timing restrictions and requires block length tending to infinity.

## Limits and next decision · OPEN

The [rational examples](checks/arc.py) check the saddle at two angles and the sampling identity on 720 assignments. They do not establish the asymptotic statement. The model assumes ideal quadrature readout on successes. Determine what happens with a nonvanishing detector contrast loss and finite block lengths, where an asymptotic equality alone gives no numerical guarantee. Hardware, priority and all gates remain open.
