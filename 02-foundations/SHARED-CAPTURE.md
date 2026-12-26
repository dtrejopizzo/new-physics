# A single capture map excludes 93 percent visibility

## Record check

13 December 2026. [Design and revisions](../03-research/phase-039-training-cost/DESIGN.md#one-shared-input-budget-at-93), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-369](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-367 by retaining input directions in the ideal price and the same contraction in the diagonal price. All [GNL](SLOT-BALANCE.md) resources and signs stay fixed. Take $V=.9303$, $q=.999$, and $T=32/q$. A win requires $R=VH+(1-V)L>T$ on the raw scale. Negative product signs give at most 32 and the negative first sign with positive product costs at most $30.9+1.222V^2/(V+2(1-V)/15)<T$ by GNL2. Work on the positive row above 32. As before projective decoders suffice. Write $P=I-vv^\dagger$, $x=\|(I-Q)v\|^2$, and $K$ for the common contraction.

## GNM1 · PROVED · Retain input direction in the ideal bound

Use [GNK](PLANE-PRICE.md) with $h=3.71,j=3.06,d=.56$ and the [GNE2](OFFSET-OPTIMUM.md) first-row Y formula with these replacements. Let $E_1$ project onto path one and $E_4$ onto the positive A ray of path four, extended by zero elsewhere. Set $Z=.06E_1+.6E_4$, $\ell(x)=\max(0,.03508-.105x)$. Then
$$
 H\le U-2\ell(x)-\operatorname{tr}Y(I-K^\dagger K)-\|\sqrt Z K^\dagger v\|^2, \qquad
 U=25+\sqrt{45}+4/(1+\sqrt{45}).
$$
Indeed subtract $Z_i\otimes(I-p)$ from the GNK plane residual with zero width multiplier, where p is the plane restriction of P. This subtracts $Z_i$ from both the constant block and the coefficient M in that test. The remaining tensor price is positive for both affine choices of deduction. In the [verifier](../05-meta-and-planning/verify.py) the two diagonal paths use the split test, path one and the tilted fourth-path test use the GNK determinant polynomial and Bernstein subdivision. For the zero deduction on path four the positive A term alone leaves $(5-h)E_4\otimes(I-p)$, enough to pay .6. The fourth-path line residuals and Y are checked again. The three line charges and trace sum are unchanged because h+j is unchanged. Vectorization gives the displayed inequality, keeping the unused part of the input trace.

## GNM2 · PROVED · Joint input price and transfer to the exceptional slot

Use the GNL coordinates, in particular $A_4=3\sigma_z+4\sigma_x$, $B_4=3\sigma_z-4\sigma_x$. Here $E_4$ on path four is the matrix $(4,2;2,1)/5$ in row order. Put $b=2.08$, $o=-.30$, $c=\sqrt{45}$,
$$
 t_1=3+c+4/(b+c-3),\quad t_4=3+(4-o)^2/(b+3),\quad C=12+b+t_1+t_4 .
$$
Use GNL prices M with these top entries and floor b, adding off-diagonal o on path four. They cover the four classical payoffs by the two-by-two determinant checks. **The matrix $M-bI$ is indefinite** since the last block has determinant $-o^2$. Dropping its unused trace separately would be invalid. Instead,
$$
 VY+(1-V)(M-bI)\succeq0 .
$$
Only path four requires a joint test. There Y has diagonal $.8(10-h-j)-d,.2(10-h-j)-d$ and off-diagonal $.4(j-h)$. The weighted block has strictly positive leading entry and determinant. Thus the two unused traces can be discarded together against the same positive $I-K^\dagger K$.

For a physical row with diagonal yes probabilities p,r and ket $k_i=K^\dagger|i\rangle$, charge $b+\langle k_i,(M-bI)k_i\rangle$. With extra nonnegative credits e,f multiplying the row's squared $E_1,E_4$ components, a lower bound on saving is
$$
 g(p,r;e,f)=\min\{b,4(1-p),\lambda_{\min}(M_1-pA_1-rB_1)+e,
 \lambda_{\min}(M_4-pA_4-rB_4+f E_4)\}.
$$
This follows by the row norm argument of GNL. Write $h_0(t)=\min_{r=0,1}g(1-t,r;0,0)$. If all first yes probabilities are at least half, the savings total at least $2h_0(1/2)$. Otherwise a unique exceptional slot has $p<1/2$ and the others save at least $h_0(p)$.

**Transfer lemma.** For the exceptional basis vector i choose its phase so that $i=\sqrt{1-p}\,v+w$, $\|w\|^2=p$. Let $a_j=\gamma_j V/(1-V)$ with $\gamma_1=.06,\gamma_4=.6$. For any $l\ge0$ put
$$
 e_j=\frac{a_j l}{a_j+(1-p)l}.
$$
Weighted Cauchy gives $e_j\|E_jK^\dagger i\|^2\le a_j\|E_jK^\dagger v\|^2+l\|E_jK^\dagger w\|^2$ (zero l is immediate). The projections are orthogonal, so the sum of the last costs is at most lp. This charges the same displacement only once. Accordingly, with $s=1-Q_{ii}$,
$$
 R\le V[U-2\ell(x)]+(1-V)[C-h_0(p)-g(p,1-s;e_1,e_4)+lp].
$$

## GNM3 · PROVED · Global exclusion

Define $D=(VU+(1-V)C-T)/(1-V)$. The all-ordinary test gives $2h_0(1/2)>D$. For the exceptional slot the verifier covers $0\le p\le1/2$, $0\le s\le1$ by **38 terminal rectangles**. Freeze each credit at the left p endpoint, a lower bound. For each rectangle select a single l from zero and positive quarter steps up to five as listed in the code. At its four corners require the same one of these tests for $h_0(p)+g(p,1-s;e_1,e_4)-lp$:

* strictly above D, or
* for $s\le1/2$, strictly above $D+2V(.105 B_\lambda-.03508)/(1-V)$ with the [GNL overlap majorant](SLOT-BALANCE.md) and one common positive rational $\lambda$.

The left side is concave with the credits frozen. The right side is bilinear, so interpolation proves each test over the entire rectangle. The rational enclosures round savings down and D up. Adaptive subdivision only selects a proof partition. The pilot grid plays no role.

Thus every permitted receiver fails to beat early readout at .9303 and by monotonicity at .93 and below. At .999 extra survival the critical uniform visibility lies in **[.9303,.9445)** using [GNG3](DISTRIBUTED.md) for the other endpoint. The input prices still relax how the four companions share their directions. Neither equality nor an optimum for arbitrary noise is claimed.

## GNM4 · CONDITIONAL · Waiting prediction

With the [GNF5 calibration controls](PROTECTED-PAIR.md), constant .999 extra survival and $V=\exp(-\tau/T_2)$, any hold at or beyond $.07225 T_2$ fails. The exponential inequality is checked by a positive series. For hypothetical 1 ns coherence, 57.09 ps remains sufficient and 72.25 ps or longer is excluded. A 75 ps hold was undecided by GNL. A statistically resolved win there with all blanks and calibrated uncertainty accounted for challenges the assumptions. This is a post-capture delay, separate from the aperture and circuit response. No experiment or independent priority clearance.
