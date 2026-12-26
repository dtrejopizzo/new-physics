# Accounting for the four companion slots

## Record check

13 December 2026. [Design and revisions](../03-research/phase-039-training-cost/DESIGN.md#exceptional-slot-and-ordinary-slots), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-366](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-365 by using the entire diagonal deficit of one physical projection. Keep [GNG](DISTRIBUTED.md) unchanged. One passive contraction K into five slots, no branch flag, uniform visibility V, fair delayed questions, initial transmission .8 and independent extra survival q. The early ceiling is $1/2+32/115$ and the mixed raw score $R=VH+(1-V)L$ must exceed $32/q$ to beat it. H and L use the same two physical decision projections P,Q, respectively before and after complete dephasing. Optimizing over projections suffices by linearity for each question.

## GNL1 · PROVED · A simultaneous bound for five rows

Use positive e,t in [GNE2](OFFSET-OPTIMUM.md) and consider $R>32$. By [GNI2](COMMON-DECODER.md), $P=I-vv^\dagger$ and $0<x=\|(I-Q)v\|^2<1$. Set
$$
 c=\sqrt{45},\quad b=1.9,\quad d_1=3+c+4/(b+c-3),\quad
 d_4=3+16/(b+3),\quad C'=12+b+d_1+d_4.
$$
Then
$$
 L\le C'-\min(1.04,2.92x-.008). \tag{1}
$$

**Row price.** Replace the four positive-sign GNI1 prices M by diagonal pairs $(d_1,b),(4,b),(8,b),(d_4,b)$ in the same coordinates, with $A_4=3Z+4X$ and $B_4=3Z-4X$. On path one subtraction of A or A+B has determinant zero and positive diagonals, and subtraction of B has determinant $bd_1-16>0$. On path four the two individual subtractions have zero determinant and the sum is covered since $d_4>6$. The other paths are diagonal. Each row ket $k_i=K^\dagger|i\rangle$ is charged $b+\langle k_i,(M-bI)k_i\rangle$. The total charge is at most $5b+\operatorname{tr}(M-bI)=C'$.

For diagonal yes probabilities $p=P_{ii}, r=Q_{ii}$, the saving on that row is at least
$$
 g(p,r)=\min\{b,4(1-p),
 \lambda_{\min}(M_1-pA_1-rB_1),
 \lambda_{\min}(M_4-pA_4-rB_4)\}.
$$
Indeed unused squared norm saves b. Path two has upper residual $4(1-p)$ and path three has $8-4(p+r)\ge4(1-p)$. Both lower residuals are at least b. This gives a nonnegative concave function on the square by the variational formula for the minimum eigenvalue.

**Allocation.** Put $h(t)=\min\{g(1-t,0),g(1-t,1)\}$. It is concave with $h(0)=0$. Each row saves at least $h(1-P_{ii})$. All deficits $1-P_{ii}=|v_i|^2$ sum to one. If each is at most one half the total saving is at least $2h(1/2)>1.04$ by the chord from zero. Otherwise precisely one exceptional row has $p<1/2$. The four other deficits sum to p and their savings total at least $h(p)$ by the chord on $[0,p]$, also true at zero. With $s=1-Q_{ii}$ on the exceptional row the total saving is at least
$$G(p,s)=h(p)+g(p,1-s).$$
This uses one projection across all slots. Treating the other four as free loses the $h(p)$ term.

**Overlap.** For $u=(I-Q)v/\sqrt{x}$, $|u_i|^2\le s$ and $|\langle u,v\rangle|^2=x$. Split the inner product at the exceptional row and apply Cauchy on its complement. When $p,s\le1/2$ the resulting upper bound increases with $|u_i|^2$ up to $1-p\ge s$. Thus for every $\lambda>0$,
$$
 x\le(\sqrt{(1-p)s}+\sqrt{p(1-s)})^2
 \le (1+\lambda)p(1-s)+(1+1/\lambda)s(1-p)=B_\lambda .
$$
No such substitution is required for larger s.

**Finite certificate.** [verify.py](../05-meta-and-planning/verify.py) checks $G>1.04$ on $[0,1/2]\times[1/2,1]$ by its four corners. On the lower square each rectangle passes if its four corners all satisfy either the same constant test or $G+.008>2.92B_\lambda$ for a common positive rational $\lambda$. The latter is the lower rational square-root enclosure of $s_m(1-p_m)/(p_m(1-s_m))$ at the midpoint. G is concave and the right side is bilinear, so the inequality follows everywhere by bilinear interpolation of corner values. Failed rectangles split into four equal children. The run certifies 146 terminal rectangles including the upper rectangle. It uses the lower eigenvalue formula with rational outward square-root bounds. The finite partition covers the continuum and proves (1).

## GNL2 · PROVED · Global exclusion, including the alternate replies

For positive e,t the [GNK2](PLANE-PRICE.md) all-angle test also passes for the pairs $(d,j)$ below. With $U=25+c+4/(1+c)$,
$$
 R\le V[U-2\max(0,d-jx)]+(1-V)[C'-\min(1.04,2.92x-.008)]
$$
whenever $R>32$. The verifier checks the GNK residual quartics on the full unit interval, then this piecewise linear expression at $0,d/j,1.048/2.92,1$.

For negative e and positive t the ideal and classical ceilings are $U_-=32.122$ and $C_-=30.9$ by [GNH2](VISIBILITY-CONVERSE.md) and GNI1. Above 32 the same rank argument gives P of rank four. The GNI2 zero-reply proof with price two yields $C_--L\ge2(1-\sqrt{1-x})$. Both plane widths sum to at most 30 by the separate operator norms ten and five. Use [GNJ1](TWO-RAYS.md) with equal weights 15,15 maximizing the product at total 30. Then
$$
 (\sqrt{U_--C_-}-\sqrt{U_--H})^2\le15(1-\sqrt{1-x}).
$$
Completing the square as in GNI3 bounds this branch by $C_-+(U_--C_-)V^2/[V+2(1-V)/15]$. Negative t costs at most 32 by GNH2 and the unrestricted early bound.

| Extra survival q | d | j | Excluded visibility and below | Sufficient visibility |
|---|---|---|---|---|
| 1 | .044 | .132 | .9099 | .9352 |
| .999 | .0402 | .12 | .92525 | .9445 |

Every branch at the excluded point costs at most $32/q$. The optimized score is nondecreasing since the reader can simulate further phase damping. Hence **no allowed architecture beats early readout at .908 visibility and .999 survival**. The earlier necessary geometry in GNK4 has an empty feasible success set. The sufficient points still use the GNG3 construction. The remaining gap includes a relaxation in assigning the worst input direction independently to each row. No exact critical visibility or priority claim follows.

## GNL3 · CONDITIONAL · A discriminating hold

Assume the [GNF5 calibration controls](PROTECTED-PAIR.md), constant extra survival .999 and uniform $V=\exp(-\tau/T_2)$. The exponential comparison in the verifier gives exclusion for $\tau\ge .07770T_2$. For hypothetical $T_2=1$ ns the sufficient 57.09 ps hold stands, and 77.70 ps or longer fails. At 80 ps the GNK interval was inconclusive. A resolved advantage there, with blanks included and uncertainties in all ten complex pair visibilities and survival accounted for, challenges these joint assumptions. No detector lifetime, control bandwidth or aperture duration was measured.
