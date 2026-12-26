# A necessary visibility for every passive five-mode encoding

## Record check

13 December 2026. [Design and adaptive refinements](../03-research/phase-039-training-cost/DESIGN.md#shared-support-converse), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-349](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-347 with a converse that charges the same blank convention in both branches. Use exactly the [GNG channel and source](DISTRIBUTED.md) and the signed block coordinates of [GNE2](OFFSET-OPTIMUM.md). No priority or device claim.

## GNH1 · PROVED · The fifth slot costs information even in the classical branch

Fix the two deterministic blank replies by linearity. Write e for the first sign and t for the product of signs as in GNE2. In the fully dephased branch each slot gives an input effect $K^\dagger |i\rangle\langle i|K$ for a contraction K. The sum is bounded by the identity and has rank at most five. Relative to the blank, each slot earns one of $0,A,B,A+B$ or a convex mixture. A positive majorant D of all four therefore bounds raw reward by the sum of its five largest eigenvalues. Indeed the trace against the sum of effects uses diagonal weights at most one and total weight at most five.

For $t=+1$ take block prices
$$
 D_1=\tfrac12[9I+(e/3)(cZ+6X)+A_1+B_1],\quad
 D_2=(7-3e)p_0,\quad D_3=8p_0,\quad D_4=4I+(A_4+B_4)/2 .
$$
Here $c=\sqrt{45}$ and $p_0=(I+Z)/2$. The first follows by adding the signed sum to the [GNC2](MARGIN.md) four-sign majorant and halving. Equivalently subtract each payoff and test scalar against Bloch length. The middle two are diagonal. On path four the sum and difference lengths are six and eight, giving domination and eigenvalues seven and one.

* For e positive, path one has eigenvalues $6\pm2c/3$. The six positive prices total 32 with smallest one. Hence at most **31**.
* For e negative, path one has eigenvalues six and zero. The first bound alone loses nothing. Each of the four payoffs there has largest eigenvalue at most four, so replace $D_1$ by $3D_1/4+I$. Its eigenvalues become 5.5 and one. Together with ten, eight, seven and one this costs at most **31.5** in five slots.

For negative t the unrestricted early ceiling 32 suffices. These bounds allow arbitrary mixing before dephasing and do not assume a projective capture.

## GNH2 · PROVED · Tighter ideal bounds for alternate replies

For any fixed support of K the particle effects pull back to effects on that support. In the ideal branch replace them independently by positive spectral projections on it. Use the rank reduction and plane test (1)–(2) of GNE. Cases outside ranks four and three spanning five cost at most 32. Retain b=4 and the GNE prices on paths two through four, including the original $d_0$. Use these changes on path one and the plane.

| e | t | h=j | d | $Y_1$ | Ceiling |
|---|---|---|---|---|---|
| − | + | 10/3 | 2/3 | $(107,-39;-39,15)/1000$ in row order | 32.122 |
| either | − | 5/2 | 3/2 | unchanged from GNE2 | 32 |

The first matrix has determinant .000084 and positive leading entry. Both line residuals are strictly positive there. In the second row the common-line residual remains semidefinite by spectral truncation. The diagonal blocks satisfy $Y_i+dI\ge(A_i-hI)_++(B_i-jI)_+$ entrywise, and the fourth block still has $d\ge d_0$. On path one apply GNE1's quadratic test. With $L=Y_1+dI$, $M=A_1-hI$, $N=B_1-jI$, both L and L−M are positive definite and N indefinite. In row order (positive e first within the second row), the quadratic leading coefficients exceed 62, 3 and 1 respectively and $4a_2a_0-a_1^2$ exceeds 26, 31 and 8. Thus every relative angle passes. Adding the trace prices to $12+2d+h+j$ gives the table. The zero first-path price at d=2/3 failed near squared overlap .13 for the first row. The split positive-part test was too strong for positive e and negative t. Neither failed certificate rules out a receiver.

## GNH3 · PROVED · Global bracket

The fully dephased and ideal branches share blank replies. Bound their scores separately conditional on those replies, then maximize the weighted bound. With $z=c-1+4/(1+c)$ and W from GNG2,
$$
 W(V)\le R_{\rm opt}(V)\le
 \max\{32,\ 31+(z-5)V,\ 31.5+.622V\}.
$$
This is a relaxation even though the decoder receives no branch flag. At unit visibility GNE gives equality.

For $0<q\le1$ beating the early success $1/2+32/115$ requires
$$
 V>\min\{(32/q-31)/(z-5),\ (32/q-31.5)/.622\}.
$$
At q one the minimum is .80385852… and at .999 it is .84101172…, improving the [GNF](PROTECTED-PAIR.md) necessary values zero and .141028… respectively. At q=.999 the GNG witness succeeds at .9445. Higher visibility can simulate lower visibility by further phase damping in the decoder, since the factors multiply. Compactness and continuity give a critical visibility in $[.8410117,.9445)$ with strict advantage exactly above it. The wide gap permits better encodings or a tighter converse.

## GNH4 · CONDITIONAL · Waiting test

Assume calibrated uniform $V=\exp(-\tau/T_2)$, fixed additional survival .999, and all other GNG resources unchanged. Then a hold of $.05709T_2$ suffices in expectation and any hold of $.17315T_2$ or more fails for every passive encoder. With hypothetical $T_2=1$ ns these are 57.09 and 173.15 ps after capture. The first attempted sufficient rounding .05710 was too high for the .9445 witness. These are hold times, distinct from the input aperture, control bandwidth and readout time. Calibrate all ten pairs, survival and routing as in GNF5, retain all blanks and compare against the same early benchmark. A statistically resolved excess above the upper bound would falsify the joint assumptions. No tolerance for drift is included.

[Verifier](../05-meta-and-planning/verify.py) uses the GNE matrix routines, rational intervals, degree-two interpolation at three exact points, and positive exponential sums with a tail bound. The operator reduction is analytic. The pilot is excluded from the certificate.
