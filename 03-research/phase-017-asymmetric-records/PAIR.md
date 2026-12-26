# A transverse sign changes both price and yield

## Record check

12 December 2026. Read the [design](DESIGN.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [ledger](../../05-meta-and-planning/CLAIMS.md) and [routes through 016-20](../../05-meta-and-planning/ROUTES-INDEX.md). Searched the project and [brief](../../01-context/RESEARCH-BRIEF.md) for transverse response, asymmetric records, paired capacities, nonzero mean, skew and binary success. [BR2](../phase-014-background-floor/RECEIVER.md) supplies the charged word table. [SA1–SA4](../phase-015-spatial-scores/ALLOCATION.md) give exact formulas under reflection. [MT2](../phase-016-matched-encodings/SIGNATURE.md) interprets their inputs as two target decisions. The symmetry change reopens 016-7. See the [phase bibliography](bibliography/) for the comparison background. No priority claim.

**Choices after inspection.** In the two-word pairs one can split the transverse signal between the words in many ways. To test whether both individual budgets can still hold, concentrate the positive y signal where the C density is small, and the negative signal where the permissible B density is small. The planar antipodes with $|x|=3/5$ left room for compensation at the minimum-A allocation. With $|x|=4/5$ the compensation fails. Keep that rational pair. The threshold where the reflected law first permits zero A maximizes the gap below. Also test $t=1/2$ to avoid a demand that depends on calibration. Numerical values are rounded from the [interval checks](checks/calibrated.py) and [output](experiments/calibrated.txt) or obtained by substitution. The exact comparison uses the formulas.

## AP1 · PROVED · Agreement on the entire projected experiment

Write directions in order $(x,y,z)$ and raw Pauli rows in order $(w,x,z,y)$ as in SA1. Let
$$
 n_1=(-4/5,3/5,0),\qquad n_2=-n_1,\qquad
 R_y(x,y,z)=(x,-y,z).
$$
The paired law $\nu_P$ gives each $n_i$ probability $1/2$. The reflected law $\nu_R$ gives each $n_i,R_y n_i$ probability $1/4$. In both cases the requested operator measure on successes is $t(I+v n\cdot\sigma)d\nu$ with $v=133/1000$, $t=0.8q$ and $0\le q\le1$. Both direction means vanish and both failure effects are $(1-t)I$.

The projection onto $(x,z)$ has the same distribution in both laws. On all logical states in the x,z plane this gives statistical equivalence. One can keep the x sign, then supply the corresponding deterministic y sign for P or use an independent fair sign for R. Thus all decisions on that restricted state set agree, including both MT2 tests at any common report mass with the null retained. Even the separate y distributions under the center law are identical. What changes is the assignment of the y sign to the x sign. This claim does not extend to every state pair outside the plane.

Keep the same seven individual charged rows, source-off probabilities and veto of 000 throughout. All densities below multiply $t\,d\nu$. For $t>0$ put $L=2/t$ so that a density sum on the two P atoms is divided by L to obtain its actual word load. At $t=0$ both experiments always fail at zero cost. In this memo L is a budget.

Use the coordinate forms $f,c,g$ of the projected basis $(F,C,G)$ in SA1, and evaluate functions with subscript i at $X_i=(1,v n_{i,x},v n_{i,z})$. The singletons F,A,G are 111,110,001. The ordered pairs B and C are (101,011) and (100,010). In a pair use the sum of its two projected effects, the sum of its off costs and the **mean** of its two densities. Denote the differences of the raw y components by $b_y,c_y>0$. Write $a_f,a_c,a_g$ and $b_f,b_c,b_g$ for coordinates of the A and B columns, respectively. Let
$$
 r=a_f/b_f,\quad u=-a_g/b_g,\quad
 M_i=f_i/b_f,\quad N_i=g_i/b_g,\qquad
 M=M_1,\quad N=N_2,\quad J=\frac{uM_2+rN_2}{r+u}.
$$
Here $r,u>0$, $0<M<N_1$, $0<N<M_2$. In particular $J>N$. The two positive-part averages of MT2 are $H=(M_2-N)/(2(r+u))$ and $Z=0$ for both laws.

## AP2 · PROVED · Exact optimum for the paired law

Let $a_i,b_i$ be the A density and B mean density. Use $F_i,C_i,G_i$ for the three remaining densities, with $C_i$ a mean. The projected equations and the transverse equation are
$$
 F_i=f_i-a_f a_i-b_f b_i,\qquad C_i=c_i-a_c a_i-b_c b_i,\qquad
 G_i=g_i-a_g a_i-b_g b_i,
$$
$$
 b_y d_i+c_y e_i=Y_i,\qquad Y_1=Y=3v/5,\quad Y_2=-Y .
$$
The individual pair densities are $b_i\pm d_i$ and $C_i\pm e_i$ with the positive signs on 101 and 100. Every decoder requires $|d_i|\le b_i$, $|e_i|\le C_i$. Its total off cost is
$$
 P=\frac{2\ell_0+\delta_A A+\delta_B B}{L},
 \qquad A=a_1+a_2,\qquad B=b_1+b_2,
 \tag{1}
$$
using the cost coefficients of [SA3](../phase-015-spatial-scores/ALLOCATION.md). The symbols A and B in (1) are density sums. In particular $\delta_A>0$ and $\delta_B+\delta_A/u<0$.

**An extra limit on the first atom.** The 101 budget alone gives
$$
 L\ge b_1+d_1+b_2+d_2
 \ge b_1+\frac{Y-c_y C_1}{b_y}
 \ge b_1+\frac{Y-c_y(c_1-b_c b_1)}{b_y}.
$$
The second inequality uses nonnegativity on the second atom. The last one uses $a_c a_1\ge0$. It follows that
$$
 b_1\le K(L)=\kappa L+\beta,\qquad
 \kappa=\frac{b_y}{b_y+c_y b_c},\quad
 \beta=\frac{c_y c_1-Y}{b_y+c_y b_c}.
 \tag{2}
$$
In particular $0<\kappa<1$ and $\beta>0$. The 001 budget now requires
$$
 L\ge G_1+G_2\ge g_1-b_g K(L),\qquad
 L\ge L_P:=\frac{g_1-b_g\beta}{1+b_g\kappa}.
 \tag{3}
$$

**Price converse.** The projected constraints give $b_i\le\min(M_i-r a_i,N_i+u a_i)$. Thus $b_2\le J$ by intersection of the two lines. Both B budgets together give $B\le L$. Set
$$
 m=\min(M,K(L)),\qquad B_P=\min(L,m+J),\qquad
 A_P=(B_P-m-N)/u.
 \tag{4}
$$
Then $B\le B_P$ and $A\ge a_2\ge(B-m-N)/u$. Inserting the latter into (1) produces a strictly decreasing affine lower bound in B. Hence
$$
 \boxed{P_P(t)=\frac{2\ell_0+\delta_A A_P+\delta_B B_P}{L},
 \qquad 0<t\le 2/L_P.} \tag{5}
$$
It remains to show attainment. The converse used neither a symmetric split nor a prescribed way to assign a label.

**Matching decoder.** Use
$$
 \begin{aligned}
 b_1&=m,& b_2&=B_P-m,& a_1&=0,& a_2&=A_P,\\
 d_1&=(Y-c_y C_1)/b_y,& d_2&=-b_2,&
 e_1&=C_1,& e_2&=(-Y+b_y b_2)/c_y .
 \end{aligned} \tag{6}
$$
The transverse equations hold exactly. Define
$$
 L_1=(M-\beta)/\kappa,\qquad L_2=(J+\beta)/(1-\kappa).
$$
The ordering used here and below is
$$
 L_1>M+J>L_2>4>M+N>L_P>\frac{2g_0}{1+b_g}>2/0.8.
 \tag{7}
$$
The three affine price pieces in t are specified by the following density choices together with $A_P=(b_2-N)/u$.

| Budget range | $b_1$ | $b_2$ | Full B words in (6) in the interior |
|---|---:|---:|---|
| $L\ge L_1$ | $M$ | $J$ | neither |
| $L_2\le L\le L_1$ | $K(L)$ | $J$ | 101 |
| $L_P\le L\le L_2$ | $K(L)$ | $L-K(L)$ | 101 and 011 |

The rows coincide at shared endpoints. For example $L-K(L)$ has positive slope and equals J at $L_2$. Direct substitution gives $L_P-K(L_P)>N$. Both b values are nondecreasing functions of L, constant from $L_1$ onwards. In particular $a_2\ge0$. One has $G_2=0$, $F_1=b_f(M-b_1)\ge0$ and $F_2\ge0$ by $b_2\le J$. The first G density is $g_1-b_g b_1>0$ since $N_1>M$. It is largest at $L_P$, where it equals $L_P$. This proves the G budget and its saturation at the endpoint.

For the remaining checks the following loose bounds hold on the whole feasible range. It suffices to evaluate (6) at $L_P,L_1$. Each entry is monotone, by the expressions in $b_1$ or $b_2$ alone.

| Variable | Range | Variable | Range | Variable | Range |
|---|---:|---|---:|---|---:|
| $b_1$ | $(2.83,3.58)$ | $b_2$ | $(0.527,0.814)$ | $a_2$ | $(0.268,0.622)$ |
| $C_1$ | $(0.317,0.465)$ | $C_2$ | $(2.11,2.27)$ | $d_1$ | $(0.527,0.819)$ |
| $F_1$ | $[0,0.64)$ | $F_2$ | $[0,0.72)$ | $e_2$ | $(-0.465,-0.319)$ |

These bounds give nonnegative densities and the A and F budgets immediately. Each C density sum is at most $C_1+C_2+|C_1+e_2|<0.465+2.27+0.148<L_P$. For 101 the sum is
$$
 b_1+d_1=(b_1-\beta)/\kappa=\min(L,L_1).
$$
Since $B_P\le\min(L,L_1)$, the 011 sum $2B_P-(b_1+d_1)$ is bounded by the same ceiling. Dividing each sum by L and sending the unused probability to failure therefore gives stochastic kernels on all raw words. Word 000 always fails. Equations (3) and (5) now give the exact endpoint and price.

## AP3 · PROVED · What changes under reflection

For R, [SA2–SA3](../phase-015-spatial-scores/ALLOCATION.md) apply directly. Here $W=(M+J)/2$, $S_0=(M+N)/2$, $\Phi=g_0$, $\Gamma=g_0-b_g S_0$. The term $(1+b_g)/\Phi$ is smaller than $1/\Gamma$ by (7). With the same normalization of density sums,
$$
 L_R=\frac{2g_0}{1+b_g},\qquad
 B_R=\min(L,M+J),\qquad A_R=[B_R-M-N]_+/u,
$$
$$
 \boxed{P_R(t)=\frac{2\ell_0+\delta_A A_R+\delta_B B_R}{L},
 \qquad 0<t\le 2/L_R.}
$$
Use the SA2 interpolation. Take T alone on the first branch. On the middle branch mix T and S with T weight $(L-M-N)/(J-N)$. On the last mix S and the rule suppressing B with S weight $L/(M+N)$. The projected densities of S are $(a_1,a_2)=(0,0)$ and $(b_1,b_2)=(M,N)$. Those of T are $(0,(J-N)/u)$ and $(M,J)$. The rule suppressing B sets all four to zero. Fill F,C,G by the projected equations. For each such rule split a pair of mean p using $p(1\pm Y_i/(b_y b_i+c_y C_i))$, reversing $Y_i$ on its mirror. SA1 guarantees positivity. Averaging over the signs cancels the half-differences. Assign failure after mixing.

| Quantity | Paired | Reflected |
|---|---:|---:|
| t at first price transition | 0.45478462 | 0.45522141 |
| t at second price transition | 0.45634959 | 0.51421859 |
| Maximum t | 0.59545641 | 0.60971200 |
| Minimum off probability at $t=1/2$ | 0.46565667 | 0.46523834 |

In particular $t=0.6$ is feasible only for R. At $t=1/2$ both laws are feasible and
$$
 P_P-P_R=\frac{\delta_A}{4u}\big(M-K(4)\big)>0.000418.
$$
The two labels of P can be read directly at that mass from the probabilities in (6) divided by four. The calibration and all failure conventions are the same.

**Sign on the whole overlap.** The two prices agree up to and including $t=2/L_1$. For larger t on the common domain their difference is strictly positive. In fact multiply the difference by L to obtain
$$
 L(P_P-P_R)=
 \begin{cases}
 -\delta_B(M-K), & M+J\le L\le L_1,\\
 \delta_A(M+J-L)/u+\delta_B(K+J-L), & L_2\le L\le M+J,\\
 \delta_A(M-K)/u, & M+N\le L\le L_2,\\
 \delta_A(L-K-N)/u, & L_P\le L\le M+N.
 \end{cases}
$$
After division by L the first three pieces are strictly increasing in t. For the second one use $\delta_A(M+J)/u+\delta_B(\beta+J)>0.0019$. The final piece is positive by $L_P-K(L_P)>N$ and strictly decreases with t. Thus the largest gap occurs at $t=2/(M+N)$ and is approximately $0.00054988$ per source-off trial.

## AP4 · PROVED · Continuous direction laws

The price separation persists on smooth densities at $t=1/2$. Replace $n_1$ with a random direction p in a sufficiently small open spherical neighborhood of $n_1$, and $n_2$ with $-p$. Take any smooth probability density compactly supported there. For R additionally average the two y signs. Each law is centered and both projected distributions coincide.

For each such pair an optimal P decoder still uses $b_1=K(4)$, $b_2=4-b_1$, $a_2=(b_2-N)/u$ in (6), with all forms and $Y=v p_y$ evaluated on that pair. Indeed at the original pair the inequalities $K(4)<M$, $N<4-K(4)<J$ are strict. The positive A, C, F and first G densities, slack budgets and strict split inequalities persist by continuity. The zero entries $a_1,G_2,b_2+d_2,C_1-e_1$ and the two saturated B budgets are identities. R still uses the middle branch with $b_1=M$, $b_2=4-M$. These assignments are measurable in p. Integrating the conditional kernels for a fixed raw word against the chosen probability density realizes the full continuous laws.

For the converse group the P labels by the two antipodal neighborhoods, which may be taken disjoint. The two grouped effects have direction vectors $\bar p$ and $-\bar p$, the corresponding conditional means in the ball. All lower bounds through (4) hold for these vectors because they used only the projected equations, the transverse equation and nonnegativity. On this branch $K(4)$ and N are affine in p. The resulting lower bound is therefore the average of the pointwise prices, exactly attained by the mixture. For R, the same grouped lower bound follows from $b_1\le M$ and $b_2\le N+u a_2$ with $B\le4$, omitting (2). One can group by the x sign, retaining the projected means in the two groups. This gives the average of the reflected prices. Thus the gap is $\delta_A E[M-K(4)]/(4u)$, strictly above $0.0004$ after shrinking the neighborhood if needed.

The endpoints can also be read from the means. For P, (3) on the grouped effects gives $L\ge L_P(\bar p)$ where (2)–(3) use $X_1,Y$ from the mean vector. At equality, evaluate the last row of the AP2 table at this **common** L using the forms of each constituent pair. All strict slack and positivity checks except the first G budget persist by continuity. The structural equalities in (6) still hold. The G sum is $g_1(p)-b_g K_p(L)$, affine in p, so its average is exactly L. Integrate the nonnegative densities before assigning residual failure probabilities. Individual G sums need not be below L. This produces a valid decoder at the upper endpoint and all lower masses follow by thinning. For R, (7) holds locally for every constituent pair, with the same $L_R$ since $Z=0$ throughout. Mixing the feasible kernels achieves that endpoint, and $G_1+G_2\ge 2g_0-b_g L$ on the two projected means excludes any larger t. In particular $t=0.6$ remains feasible only for R.

This extension concerns abstract directional targets and their BR2 simulators. It does not presume every smooth patch law is a compressed joint spectral measure of a given pair of spatial orbitals.
