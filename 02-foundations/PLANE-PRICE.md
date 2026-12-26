# What the other three modes leave for the decision plane

## Record check

13 December 2026. [Design and revisions](../03-research/phase-039-training-cost/DESIGN.md#price-the-plane-and-the-three-other-slots-together), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-361](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-358 with a joint width and score certificate, then 039-360 by retaining the plane angle. Use [GNJ](TWO-RAYS.md) and [GNE2](OFFSET-OPTIMUM.md) throughout. One shared decoder, arbitrary passive contraction K, no branch flag, uniform partial dephasing, raw score before extra survival q. No priority or empirical claim.

In the positive e,t row above 32 the two physical projections restrict to rank-one projections p,r on the common plane E. Their squared overlap is $x=\operatorname{tr}(pr)=\|(I-Q)v\|^2$. The other three modes can be chosen as commuting lines earning A or A+B each because P is identity there. Denote the ideal and dephased scores by H,L and the maximum ideal score obtained by changing just the plane rays by m. Let W be the sum of the two spectral widths on E, in GNE raw units.

## GNK1 · PROVED · The width has a score cost

$$
 H\le m\le U-.04(W-20),\qquad U=25+\sqrt{45}+4/(1+\sqrt{45}).
$$

Use the first GNE2 row, with $h=3.9,j=2.87,d=.56$, and the same positive block matrix Y. Each of the three commuting lines costs four plus its Y expectation on the corresponding input row. The following test applies to the other two modes for any weight t (here t denotes the width multiplier only) and deduction $\ell(x)$:
$$
 L_i=Y_i+[d+10t-\ell(x)]I+t(A_i+B_i),\quad
 M_i=(1+2t)A_i-hI,\quad N_i=(1+2t)B_i-jI .
$$
Require
$$ L_i\otimes I-M_i\otimes p-N_i\otimes r\succeq0. \tag{1} $$
In plane coordinates both projections can be made real. Apply (1) to the vectorized restriction of $K^\dagger$ to E, summed over paths. The output price is
$[d+10t-\ell(x)]I+hp+jr$, positive for the tests below. Its expectation against the plane compression of $KK^\dagger$ is bounded by its trace. The five rows together charge at most $\operatorname{tr}Y$ since $K^\dagger K\le I$. Thus the total price is at most
$\operatorname{tr}Y+12+2d+h+j+20t-2\ell(x)=U+20t-2\ell(x)$.
This step allows partial capture.

Choose the two ideal maximizing rays and $t=.04,\ell=0$. The extra payoff is t times the sum over the two compressions of twice their maximal eigenvalue minus their trace, precisely tW. This proves the bound once (1) is checked. At ideal saturation W is at most 20 and GNE3 attains 20 by retaining the fourth path. More generally $W\le20+25(U-H)$, complementary to the unconditional 24 of GNJ1.

## GNK2 · PROVED · Keep the physical angle

For the actual rays set t=0. Two further valid tests give
$$ H\le U-2\max\{0,.0231-.067x,.0282-.082x\}. $$
The zero term is GNE2. The tests are independent upper bounds and may be combined pointwise.

**Verification of (1).** Paths two and three are diagonal. At each entry check $L_i\ge\max(M_i,0)+\max(N_i,0)$ at the largest deduction. For the width test on path four the two shifted positive parts at zero weight already sum to $Y_4+dI$. At weight t the increase of their sum is $10t(p_4+q_4)=t(10I+A_4+B_4)$ in GNE notation. This uses the eigenvalues ±5.

For the remaining tests omit the block index. L and $R=L-M$ are positive definite at x zero and increase by a nonnegative scalar times identity. N is indefinite. The [GNE1](OFFSET-OPTIMUM.md) inverse test, multiplied by $\det L\det R$, is
$$
 \det L\det R-\operatorname{tr}([x\det L\,\operatorname{adj} R+
 (1-x)\det R\,\operatorname{adj} L]N)
 +\det(L-(1-x)M)\det N\ge0 .
$$
The last determinant follows by multiplying $xR^{-1}+(1-x)L^{-1}$ on the left by R and right by L. This polynomial has degree at most four. [verify.py](../05-meta-and-planning/verify.py) uses enclosing rational arithmetic, interpolates at the five quarter-grid points, converts to Bernstein coefficients and recursively bisects until every coefficient is strictly positive. The grid reconstructs the polynomial and positivity covers entire intervals. The proposed weight .05 with the same prices fails on path one at x=.345. This falsifies that certificate only.

## GNK3 · PROVED · Necessary visibility

Use $a=b+2.87,\ b=6-2\sqrt5,\ C=27+16/(3+b)$ and the GNJ2 inequality $L\le C-f_{a,b}(x)$. For either affine deduction $c-gx$ at the tested V set $s=2gV/(1-V)$ and $y_0=(a+b-ab/s)/2$. With $y=f_{a,b}(x)$ one has $x=y(a+b-y)/(ab)$. Completing the square gives
$$ VH+(1-V)L\le V(U-2c)+(1-V)[C+s y_0^2/(ab)] .$$
The other signs cost at most $\max(32,30.9+1.222V)$ by GNI3. At the following points neither bound exceeds $32/q$. Monotonicity of the optimized score follows by additional dephasing. The sufficient settings are [GNG3](DISTRIBUTED.md).

| q | c | g | Excluded V and below | Sufficient V |
|---|---|---|---|---|
| 1 | .0282 | .082 | .8924572 | .9352 |
| .999 | .0231 | .067 | .9077231 | .9445 |

The angle test alone supplies these exclusions. The separate width inequality constrains possible encoders inside the gap.

## GNK4 · PROVED · A narrow necessary decision geometry

Fix q=.999 and V=.908 after inspecting the exclusion. Any successful projective decoder beating the early score must have positive e,t and
$$
 .319<x<.35,\qquad .466<\|[P,Q]\|<.477,\qquad 15.8<W<20.102 .
$$
For arbitrary effects this is a necessary existence statement for a successful projective replacement. It does not constrain every nonprojective implementation.

Indeed define $G(x)=U-[32/q-(1-V)(C-f_{a,b}(x))]/V$. Success forces $U-H<G(x)$. G decreases and $G(.35)<0$. At .319 it lies below $2(.0282-.082x)$, and the difference from that line is increasing up to .319 by $f'=ab/(a+b-2f)$. GNK2 excludes the lower interval. The commutator norm is $\sqrt{x(1-x)}$ by the two-dimensional projection matrices. GNK1 gives the upper width from $G(.319)$. For the lower one, GNJ1's rotation inequality gives
$$
 (\sqrt{U-C}-\sqrt{G(.319)})^2
 \le f_{\delta_A,\delta_B}(x)\le W(1-\sqrt{1-.35})/2 ,
$$
using the maximum product at equal widths. These are rejection criteria. At this stage success at .908 remained open. [GNL2](SLOT-BALANCE.md) subsequently excluded it.

## GNK5 · CONDITIONAL · Hold test

At constant .999 extra survival and calibrated uniform $V=\exp(-\tau/T_2)$, holds at or beyond $.09682T_2$ fail. With hypothetical $T_2=1$ ns the switch from sufficient to excluded lies between 57.09 ps and 96.82 ps. In particular 100 ps after capture is excluded, where GNJ4 alone was inconclusive. The input aperture could also last 100 ps but is a separate quantity. Use the [GNF5](PROTECTED-PAIR.md) phase, loss and bias controls and include blanks. A resolved excess over the early ceiling at this excluded hold challenges the joint model. No measured coherence time is assumed.

The GNK verifier checks both affine certificates, the width test and failed trial, exclusions, geometry inequalities and exponential comparison. The vectorization and projection reductions are analytic.
