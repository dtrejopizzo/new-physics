# CLOSED · Joint endpoint pricing by minimum effect trace

## Record check

[248-1](../phase-248-paired-dual/FINAL-MEMO.md) reopens with a single statistic valid at both endpoints. Keep PDI1's cut, visibility, free axis pairs, arbitrary qutrit channel and scores D,I,C,Q. [Search](bibliography/). Priority OPEN.

## JEP1 · PROVED · A trace price for the intact score

Set z equal to the smallest trace among all four memory effects. Thus 0≤z≤3/4. This differs from the operator norm of a selected omitted label in PDI1. Call the smallest-trace label −b and the remaining labels b,±a in real unit coordinates. For 0<β≤1 set

    R=(1+β)^(3/2)/(4√β), h=R/2, y=hβ/(1+β), x=(3−β)/8.

Then I≤R+λ z, where λ is the least nonnegative number with (h+λ)(y+λ)≥x².

Indeed use PDI1's translated ellipse for the shortened label −β b. Its common input majorant has trace R with central entry h, outer block LLᵀ/(16h), and the payoff of the center (1−β)b/2 added back. In its slack against the **original** −b one may drop the positive outer contribution from the a column. The remaining matrix on middle and b coordinates has diagonal h,y and cross entry x, with zero on the orthogonal coordinate. Thus the original slack has at most one negative eigenvalue of magnitude at most λ. The pulled-back effect is bounded by z times identity by unitality. Its charge against that negative part is at most λ z even when the encoder is nonunital. Summing the four slacks proves the claim. In particular

    I ≤ C + 0.11422 z,     I ≤ 0.653198 + 0.09235 z

by β=1/2 and 3/5 respectively, using the [rational check](checks/jointprice.py).

## JEP2 · PROVED · A finite reduction for the dephased score

The storage-basis diagonals of the four effects form a three-row stochastic table with each column sum at least z. At z≤1/2 the PDI1 replacement proof gives

    C−D ≥ (C−R_t) min(1,z/t),    t=2/5 or 1/2,

where R_t is PDI1's diagonal radius cost. Indeed the omitted trace is at least z regardless of which three rows win. When the row maxima sum to at most 5/8 this inequality holds directly.

At z=2/3 every feasible table is a convex combination of tables with entries in thirds. To see this introduce a fourth node on the row side with incident edges oriented **from** the four label nodes to that node carrying the surplus of each column above z. The first three rows supply one each, labels consume z each and the last node consumes 3−4z. A vertex has forest support since an undirected cycle permits opposite signed flow perturbations preserving balances. On each tree each edge flow is a signed sum of node balances by cutting that edge. This proves the thirds claim. Moreover on 1/2<z<2/3 no nonconstant cut balance vanishes: up to complement it has form i−jz with integers 0≤i≤3, 0≤j≤4. Thus each vertex extends affinely to feasible endpoint tables on this whole interval, including disconnected supports by the same balance test. Linear payoff bounds at the endpoints therefore interpolate for every encoder and label choice.

For each thirds table the effective diagonal estimates have coefficients (p₁−p₂,p₃−p₄) in the two unit directions. The [check](checks/jointprice.py) enumerates all 96 tables up to row permutation and bounds their smallest enclosing disk radius squared in coefficient space by 13/18. It uses half the longest side for right or obtuse triangles including degeneracies, and the circumradius for acute triangles (a minimal disk is fixed by a diameter or three boundary points). Mapping that disk by the two unit columns and applying PDI1 yields D≤√13/6<0.601. This persists for z≥2/3 by inclusion. Between 1/2 and 2/3 use the chord from 5/8 to 0.601.

## JEP3 · PROVED · Uniform plateau through 32 percent

At v=0.32 combine the bounds for (1−v)D+vI as follows.

* Through z=2/5 use t=2/5 and β=1/2. The slope away from C is strictly negative.
* From 2/5 to 1/2 use t=1/2 and β=3/5.
* From 1/2 to 2/3 use the table chord and β=3/5.
* Above 2/3 use D≤0.601 and I≤Q.

The rational check tests the affine endpoints and slope. All comparisons are strict except at z=0 where the bound is C. The same tests persist for a neighborhood of v, so DPH1 and FRO1 give

    0.32 < v_c ≤ (√57−3)/8.

## OPEN

The bound still permits assigning the negative slack eigenvector independently of the table. Couple its occupancy to the diagonal effects to sharpen the small-z slope. No calibrated storage duration or priority claim follows.
