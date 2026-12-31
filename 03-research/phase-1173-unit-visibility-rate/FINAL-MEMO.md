# CLOSED · Linear order of the near-unit calibration price

## Record check

Reopen [1172-1](../phase-1172-balanced-pilot-certificate/FINAL-MEMO.md) using the [1171 design identity](../phase-1171-disk-design-constant/FINAL-MEMO.md). Unlike the fixed-visibility stability argument of [1170](../phase-1170-mixed-row-nuisance-gap/FINAL-MEMO.md), the denominator can tend to zero. [Checks](checks/) and [screen](bibliography/).

## UVR1173A · PROVED · Statement and order of limits

Keep the full 1171 one-way class and vacuum model. For each fixed nondegenerate visibility interval with lower endpoint l, take the large-sample limit first. Write C*=Pt² lim N R_N, F=(11−4l+20l²)/27 near one, ε=1−l. Then

    1/6 ≤ liminf (F C*−1)/ε ≤ limsup (F C*−1)/ε ≤ 2/3.

The upper coefficient follows from 1172A since Z→1/3, R→1/6, B→3/8 and K/ε→1/4. We prove the lower coefficient. No claim of a limit or a uniform finite-shot expansion is made.

## UVR1173B · PROVED · Directional dual and singular atoms

Fix 0<d<8/9. Use radius ρ=√(d ε) at visibility l, c=9/4, A=1+3ρ²/2. In the paired-row representation of 1171 weight rows by their coincidence mass L including Alice frame weights, so these weights sum to one. Put q=b||z||²/L, take the head real by overall phase and let y=z/||z|| (arbitrary if zero). Let Q project onto the transverse plane, C=I−εQ, r=2 Re y × Im y, n the Bob unit axis. The bit mean is

    m=q n·Cr + 2√(q(1−q)) Re(x n·Cy).

With w=|y₃|² the frame averages satisfy E q=b and E qw=b/3. Write m₁,m₂,m_v for parameter derivatives evaluated at x=ρ real, and set

    J=[A²(m₁−cρ m_v)²+m₂²]/[4t²(1−m²)],    T(q)= (1−q)b/a+q a/b.

Assign zero at null denominators. The nuisance-eliminated information for the two target coordinates is bounded above in matrix order by the information on the submodel with derivatives ∂₁−cρ∂_v, ∂₂ (least squares projection). Weighted trace Cauchy–Schwarz with diag(A,1) therefore gives C*≥(A+1)²/(4 sup E J). This also holds for singular information by the variational formula in 1171B.

We claim uniformly over rows

    J ≤ T(q) + (q/b)[−2ε(1−w)+(63/16)ρ² w] + o(ε).        (1)

Take converging subsequences of all compact row variables. If |m|→1 then q→1. Affinity in x on the disk gives |m_j|≤(1−|m|)/(1−ρ), so both normalized signal derivatives vanish. Affinity in v on [−1,1] gives m_v²/(1−m²)≤1/(1−l²): simulate the bit by first drawing a sign of mean v then using the endpoint channel, and apply score contraction. Hence limsup J≤c²d/(8t²)<3=T(1). This strict margin includes pilot rows whose information diverges before weighting.

## UVR1173C · PROVED · Regular equality and second order

For a regular limit |m|<1, at ε=ρ=0 let W=Re(yy*), W r=0. The limiting J is

    q(1−q)/(ab) · nᵀWn/[1−q²(n·r)²] ≤ q(1−q)/(ab) ≤ T(q).

The first inequality uses ||r||≤1 and Tr W=1, the second has gap (q−b)²/(ab). Equality requires q=b and y a complex phase times n: at q=b<1 a nonzero n·r forces strict loss, otherwise W must have unit eigenvalue along n.

It remains to prove (1) along sequences converging to equality. Define h²=1−|n·y|², κ=Re(n·y). Then |n·r|≤h² by planar area. Also

    |n·Qr| ≤ h²+2h√(w(1−w))+o(h),

since ||r||≤2h+h² by expanding y along n, and the component of e₃ perpendicular to n has length √(1−n₃²), with n₃²−w→0. More explicitly bound |n·Qr| by |n·r|+|n₃|√(1−n₃²)||r|| using Qn decomposed along n.

The following expansions use ρ²=dε with d fixed. The unshifted squared signal numerator divided by 4t² is

    q(1−q)/(ab) · |n·Cy|²
    = T(q)−(q−b)²/(ab)−h²−2ε(1−w)+o(h²+ρ²).

Indeed n·Qy=(1−w)n·y+o(1). The inverse denominator is 1+4t²ρ²κ²+o(h²+ρ²) since m=2tρκ+o(ρ)+O(h²). Finally

    m_v=q n·Qr + 2√(q(1−q))ρ Re(n·Qy).

Inserting this into J, the weight A² adds 3ρ²κ², the second term of m_v subtracts 2cρ²κ²(1−w), and the first term contributes at most (2c/√3)ρ |κ| h√(w(1−w))+o(h²+ρ²), using b/t=1/√3. The squared shift is o(h²+ρ²). If h/ρ diverges the negative h² dominates. Otherwise complete the square against −h², at cost at most c²ρ²κ² w(1−w)/3. Thus the remaining coefficient of ρ² is bounded by

    κ² [3+3/4−2c(1−w)+c²w(1−w)/3] ≤ (63/16)w.

The bracket equals (63/16)w−(27/16)(w−2/3)². Multiplying the order-ε correction by q/b changes it by o(ε). This proves (1): any violation by a fixed positive multiple of ε would admit a subsequence in one of the excluded cases.

## UVR1173D · PROVED · Integration

By the two frame moments, sup E J ≤ 1−4ε/3+(21/16)ρ²+o(ε). The numerator (A+1)²/4 is 1+3ρ²/2+O(ρ⁴). Since F=1−4ε/3+O(ε²), the excess is at least (3/16)d ε+o(ε). Take the liminf for each fixed d, then d↑8/9. This gives 1/6. No assumption on the rate of convergence of maximizing frames was used.

## Next decision · OPEN

Can small imaginary components of tilted measurement rows attain the square-completion term, combined with a rare circular pilot selected only from the tail? Matching the coefficient requires a design uniformly across radii, not only at the test radius. Priority and hardware remain open.
