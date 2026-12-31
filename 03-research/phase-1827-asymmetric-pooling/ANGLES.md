# Principal angles and a uniform 13/20 ceiling

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [BD–BF](BLIND-PLANE.md) by retaining both intact columns and the complementary single transitions. The affine line was chosen after exploring the envelope. Only the [rational cover](checks/angles.py) is used for the bound, with [transcript](experiments/angles.txt). Priority OPEN.

## AP1827BG · PROVED · Worst imaginary quadrature at equal mixing
Use the center, η=4/5 and local [BM1826A](../phase-1826-balanced-compressions/BALANCED-BOUND.md) relaxation of BD. Write q for the second largest eigenvalue of Q. One diameter has normalized optimum at most

    O(q)=Z/(1+Z),    Z=α/r+5/(2+r/β),
    r=q/(1−q),    α=43/25,   β=71/25.

Use O(0)=1 and O(1)=0. The estimate is attained in this local relaxation at Q equal to q times the balanced plus projection. No physical attainment is claimed.

### Principal coordinates
As in BD, decrease Q to qP on its top two eigenvectors, but retain the distinct C and ordinary prices. Take orthonormal branch bases e,f so P has basis u_i=p_i e_i+s_i f_i with nonnegative coefficients and p_i²+s_i²=1. The normalized optimum for the imaginary swap is unchanged under averaging the estimator with minus its conjugate and with simultaneous sign flips of e_i,f_i for each index i. More precisely these symmetries preserve source and cost and averaging cannot reduce the objective. Thus on intact inputs A=e₁∧e₂, B=f₁∧f₂ use columns

    T A =  i(b B + c₁ f₁∧e₂ + c₂ e₁∧f₂),
    T B = −i(b A + d₁ e₁∧f₂ + d₂ f₁∧e₂).

All variables are real. On singles T e_i=i y_i f_i and T f_i=−i y_i e_i. The vacuum vanishes. No branch exchange symmetry was assumed.

### Joint elimination
Put R=r/β. With j=3−i the normalized objective is 2b−b² minus half the sum over i of

    (1+R s_j²)c_j² + (1+R p_j²)d_j² + (1/2+R/4)y_j²
    + (r/α)[(s_i b+p_i(c_j−y_j))²+(p_i b+s_i(d_j−y_j))²].

Indeed the last two terms are opposite-branch contractions along u_i on A and B, up to unit phases and wedge signs. Same-branch contractions along u_j give s_j c_j and p_j d_j. The two single-to-vacuum contractions along u_j have squared sum y_j² with weight 1/4. The two single columns themselves cost y_j²/2 in units h. These exhaust the lowering and base costs.

For fixed b minimize each bracket. Set v=(s_i,p_i) and u=(p_i,s_i) as real columns. The minimum is b² vᵀ M_i⁻¹ v with

    M_i=(α/r)I + diag(p_i²/(1+R s_j²), s_i²/(1+R p_j²)) + uuᵀ/(1/2+R/4).

This follows by completing squares in the three independent variables, or by the identity for minimizing ||x||²+||v+Lx||². At p_i=s_i=1/√2 for both indices the vector v is an eigenvector of eigenvalue Z. We prove the mean inverse cost cannot be smaller for other angles.

### Two coupled angles
Set a=α/r, d=1/(2+R), x_i=4p_i²s_i² and k=(R/(2+R))². By Cauchy,

    vᵀ M_i⁻¹ v ≥ 1/(vᵀ M_i v),
    vᵀ M_i v = a + d x_i [4+1/(1−k(1−x_j))].

For R≤1, k≤1/9. Bound the reciprocal inside the bracket by 1+k(1−x_j)/(1−k) and use x_i≤1 on the error term. Averaging the two denominators gives at most a+5d, since k/(1−k)≤5. Convexity of inversion gives the desired lower bound 1/Z.

For R≥1, a≤5d since α(2+R)≤5βR. For positive x_j the denominator is at most a+5d x_i/x_j. For any z>0 the mean of 1/(a+5dz) and 1/(a+5d/z) is at least 1/(a+5d): after clearing positive denominators the sign is that of 5d(5d−a)(z+1/z−2). Use z=x₁/x₂ and continuity for zero coordinates. Thus the objective is at most 2b−b²(1+1/Z), proving the formula. At q=0 the unpenalized score suffices. At q=1 the constrained optimum is bounded by every finite-r estimate and is nonnegative, hence zero.

## AP1827BH · PROVED · Unrestricted passive mean
For every batch size N and arbitrary fixed passive pooling with empty extensions retaining 2N modes, followed by arbitrary collective decoding in this disk experiment,

    J ≤ 13/20.

Here J is the two-axis quantum Fisher trace divided by 2Nη². This is not an individual-axis ceiling. Recorded state-independent randomization also satisfies the inequality by averaging. The independent lower benchmark remains 5/9.

### Local comparison
Let t=Tr Q. Bound the local two-axis mean by the line

    L(t)=13/20−(11/40)(t−2).

For t≤1 use the chord 1−t/6 of BF. Otherwise use rectangles [T,U] × [l,h] for t,q. They are empty if 2l>U or T>1+3h. On a remaining rectangle any diameter is bounded by the minimum E of the following terms from [BE](BLIND-PLANE.md) and [AZ](SPECTRAL-DONORS.md):

    2/(2+0.4T),    1/(1+l/(α+0.78l)),
    2(4−T)/[2.8(4−T)+(8/α)(T−2)]   when T≥2,
    (1−5m)/(1−3m).

For the last term form a vector with first coordinate 1 and fill the next three in order to capacity h until the total is T. Take m to be the mean of w(x)=x/[α+(5−α)x] on this vector. Indeed decrease the actual eigenvalues to total T while preserving their order by removing from the end. The fill vector majorizes the result because every prefix is maximal under the caps. Concavity and monotonicity of w imply that m lower bounds the actual transformed mean. The fractional function is decreasing, so the local Jensen step of AZ applies.

The imaginary axis is additionally bounded by O(l) by monotonicity. The trace of the optimized local quadratic is invariant under site-dependent orthogonal changes of source basis as in BD. Thus it suffices to check

    [E+min(E,O(l))]/2 ≤ L(U).

The replay bisects the longer rectangle side, checks the displayed tests with exact fractions, and covers [1,4] × [0,1] with 377 terminal boxes including infeasible boxes. There is no grid extrapolation. Since the chosen missed rank is 2N, mean trace is two. Summation proves the claim.

### Boundary
The scalar truncation discards the difference between the largest and second eigenvalues, as well as both smaller eigenvectors. The comparison does not decide if pooling beats 5/9. Next retain the larger eigenvalue in the two-angle problem, accounting for its orientation inside the principal plane. The source and equal aperture hypotheses remain essential.
