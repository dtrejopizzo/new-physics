# CLOSED · Sharp first-order price of an unknown near-perfect memory

## Record check

Reopen [1173-2](../phase-1173-unit-visibility-rate/FINAL-MEMO.md) by matching its regular tangent and singular pilot simultaneously. The [1171 design theorem](../phase-1171-disk-design-constant/FINAL-MEMO.md) justifies local designs without knowing the operating point. Use [1172A](../phase-1172-balanced-pilot-certificate/FINAL-MEMO.md) only away from the origin. [Checks](checks/) and [screen](bibliography/).

## SVC1174A · PROVED · Result

Keep the unsigned six-mode vacuum experiment of 1171, independent copies, known P=p²s>0, unencoded Bob memory, Alice-first local instruments with forward classical control and adaptation between shots. For each fixed nondegenerate [l,u] first take N→∞. Put ε=1−l, a=3/4, b=1/4, t²=ab, C*=Pt² lim N R_N and F=(11−4l+20l²)/27 near one. Then

    F C* − 1 = ε/6 + o(ε),       C* = 1 + 3ε/2 + o(ε).

Here 1/F is the normalized worst-visibility benchmark with revealed visibility. The ratio is for full-disk minimax squared error. The proof does not assign a finite-N remainder, interchange limits, or cover pre-wait encoding and inter-copy quantum operations.

## SVC1174B · PROVED · Three row orbits in the inner region

At x=ρ real, v=l, take ρ²≤16ε. Work with the mass weights and unit tail vectors y from 1173B. The following are conditional coincidence masses, not fractions of separate pilot trials. Put

    f=ε/18,    q=(b−f)/(1−f),    h=√(3/8) ρ,
    w=(2b/3−f)/[(b−f)(1−h²)],    n=(√(1−w),0,√w).

For all sufficiently small ε these are feasible uniformly since w→2/3 and q→b. Use three seeds with real head convention. The e_i are Cartesian Pauli directions.

| Mass | Tail share | Unit tail vector | Bob axis |
|---|---|---|---|
| f | 1 | (e₂+i e₃)/√2 | e₁ |
| (1−f)/2 | q | √(1−h²)n+i h e₂ | n |
| (1−f)/2 | q | i e₁ | e₁ |

For mass m and share Q the Alice row before twirling is (√(m(1−Q)/a), √(3mQ/b) y). Split its weight equally over proper signed rotations preserving the Z line, rotating Bob's axis too. This leaves the bit mean invariant. The resulting head and tail have zero cross moment, the tail has equal transverse diagonal entries and zero cross entries. Indeed the diagonal sign flips cancel all first and off-diagonal second moments and a quarter turn exchanges transverse axes. The weighted share sum equals b and the weighted share times |y₃|² sums to f/2+(b−f)(1−h²)w/2=b/3. Hence the frame is exactly complete. The controller uses the nominal design point, holding the settings fixed when differentiating.

## SVC1174C · PROVED · Uniform cancellation in the local inverse information

Write I for the three-parameter Fisher matrix divided by 4Pt². For each seed the contribution is its mass times ∇m ∇mᵀ/[4t²(1−m²)] for conditional bit mean m. Let g=2√(q(1−q)), d=√(1−h²), L=1−ε(1−w), H=2q h √(w(1−w)). In seed order the means at the design point and gradients in radial, tangential and visibility coordinates are

    l,                    (0,0,1)
    d(gρL+εH),            d(gL,0,gρ(1−w)−H)
    0,                    (0,−gl,0).

For the middle row the tail Bloch vector is 2dh n×e₂. Its scalar product with the attenuated axis is 2dh ε√(w(1−w)). The negative sign in the visibility derivative reduces confounding.

Let I₁,I₂ be the two signal diagonals, U=f/[4t²(1−l²)] the pilot information and β=[gρ(1−w)−H]/(gL). The radial contribution is rank one along (1,0,β), so the normalized target cost of this design is exactly

    (1/I₁+1/I₂+β²/U)/4.

Uniformly for ρ²≤16ε, w=2/3+O(ε), H/g=ρ/6+O(ερ), β=ρ/6+O(ερ) and U=1/27+O(ε). Also (1−f)g²/(4t²)=q/b=(1−f/b)/(1−f)=1−3f+O(f²) since (1−f)(1−q)=a. Therefore

    2I₁ = 1−3f−2ε/3+3ρ²/8+O(ε²),
    2I₂ = 1−3f−2ε+O(ε²).

The radial coefficient uses d²=1−3ρ²/8 and the inverse binary variance 1+3ρ²/4+O(ε²). All remainders follow from Taylor expansion on a compact neighborhood of (ε,ρ²)=(0,0) after factoring ρ out of H and cancelling ε in U. The inverse diagonals contribute 1+3f+4ε/3−3ρ²/16+O(ε²) to the cost. The nuisance term contributes 3ρ²/16+O(ε²).

The sum is 1+3ε/2+O(ε²) independently of the scaled radius. In an initial draft the common factor lost the denominator 1−f, giving an erroneous 4f loss. The frame identity above corrects it to 3f at first order.

## SVC1174D · PROVED · Remaining disk and match

For 16ε≤ρ²<1 use the separate pilot design of 1172A with trial fraction 2ε instead of its balanced choice. Its normalized cost is bounded by

    1/[F(1−2ε)] + ρ² [K/(2ε)−B/(1−2ε)],

where the first denominator is the product of F and (1−2ε). Since K/ε→1/4 and B→3/8 the bracket tends to −1/4. Thus the maximum of this bound is at ρ²=16ε for sufficiently small ε, and there it is 1+(4/3+2−4)ε+O(ε²) by the rational formulas of 1172. This covers radii arbitrarily close to one. At each fixed l the 1171 supremum and boundary-safe implementation apply, so C*≤1+3ε/2+O(ε²). Multiply by F=1−4ε/3+O(ε²) and apply the liminf in 1173A. This proves both expansions in A. The upper O(ε²) remainder does not establish a two-sided second-order estimate.

## Next decision · OPEN

Translate the asymptotic coefficient into a finite-shot claim or obstruction when N and 1/ε grow together. In particular the expected number of negative circular pilot outcomes at the worst visibility in the inner design is NP ε²/36, which can be far below one. The order of limits matters. Hardware tolerances and priority remain unaudited.
