# The maximum spatial yield and the price of every lower yield

## Record check

12 December 2026. Follow [design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [D1 in the brief](../../01-context/RESEARCH-BRIEF.md), [JR17–18](../phase-012-joint-register/TRANSFER.md), [the earlier spatial yield example](../phase-013-charged-record/FRONTIERS.md), [BF1](../phase-014-background-floor/FIXED.md), [BR2](../phase-014-background-floor/RECEIVER.md), [BG1](../phase-014-background-floor/DUAL.md) and [comparison literature](bibliography/). Searches for charge-only simulation, directional cost, closed capacities, Zak, minimal scores and zonotope order found a temporal cap solution at the present calibration. The earlier spatial cap uses other pulses. Here the loss remains the probability of any report in the absence of the extra electron.

## Definitions

Use the three gates, readout axes and sea of [BR2](../phase-014-background-floor/RECEIVER.md) without adjustment. On every window one of eight binary words is read. Word 000 must fail. A charged word i has raw probability $w_i+d_i\cdot\rho$ on Bloch vector $\rho$, and $s_i$ on the separate off control. Use the same order $(w,x,z,y)$ in every effect and its dual. A stochastic decoder must reproduce the reported law for **every** state, using only the word. The resource being priced is its overall mass on the separate off control.

The normalized reported directions on the unit sphere have a probability law $\nu$ at the completely mixed state, with unnormalized success effect
$$
 t(1,v n_x,v n_z,v n_y)\,d\nu,\qquad v=133/1000.
$$
Write $X=(1,v n_x,v n_z)$ and $Y=v n_y$. For the spatial law $t=\eta q$, $\eta=4/5$, $\nu$ uniform, $0\le q\le1$. Failure has effect $(1-t)I$. The independent position–momentum code of JR17 gives the full two-coordinate label. The decoder can evaluate every formula on $n$ of that label, using the original centre measure on labels. Equivalently lift by the ideal conditional label law given n. There is no averaging over signal states or conditioning away failures. The physical preparation feeding the charged memory remains the temporal encoding of the same logical vector.

For the general calculation assume $\int n\,d\nu=0$ and invariance of $\nu$ under $n_y\mapsto-n_y$. The directional functions provide decoders also on label spaces with extra multiplicity. No such symmetry of an **unknown** decoder is imposed. Throughout, $E$ means integration against this normalized $\nu$ only. Work at $t>0$. At zero yield always fail.

Let $k_i$ be the density of a word's reported kernel relative to $t\,d\nu$ or its label lift. It exists by positivity of every charged centre weight. The load $\bar k_i=t E k_i$ must be at most one, with residual assigned to failure. The success constraint is $\sum k_i e_i=(X,Y)$ almost everywhere, $e_i=(w_i,d_i)$. In the projection onto the first three entries, use the [BF1 notation](../phase-014-background-floor/FIXED.md)

| Symbol | Projected column | Density | Off cost |
|---|---|---|---|
| F | 111 | $p_F$ | $s_F$ |
| A | 110 | a | $s_A$ |
| B | 101 plus 011 | b, mean of the two | $s_B$, sum |
| C | 100 plus 010 | $p_C$, mean of the two | $s_C$, sum |
| G | 001 | $p_G$ | $s_G$ |

Pair members have identical projected effects and off probabilities. Their y entries are opposite with positive differences $b_y,c_y$ respectively. Singletons have zero y. Let $f,c,g$ be the coordinate forms on the ordered basis $(F,C,G)$, evaluated on X unless specified. For $i=f,c,g$ use $a_i=i(A),b_i=i(B)$. The projected equations are
$$
 p_F=f-a_f a-b_f b,\quad p_C=c-a_c a-b_c b,\quad p_G=g-a_g a-b_g b.
$$
Put $\ell=s_F f+s_C c+s_G g$, $\delta_A=s_A-\ell(A)$ and $\delta_B=s_B-\ell(B)$. Then the off probability is $t\ell_0+\delta_A\bar a+\delta_B\bar b$, where subscript 0 means evaluation at $(1,0,0)$. Numerical signs and inequalities below are certified in [SC1](CERTIFICATE.md).

## SA1 · PROVED · Two pointwise constraints and their simultaneous realization

Set
$$
 r=a_f/b_f>0,\quad u=-a_g/b_g>0,\qquad
 M=f/b_f,\quad N=g/b_g,\quad h=(M-N)/(r+u),\quad z=-N/u,\quad j=M-rh=N+uh.
$$
The two forced densities $p_F,p_G$ imply
$$
 0\le b\le\min(M-ra,N+ua),\qquad
 a\ge[z]_+,\qquad b\le M-r[h]_+.
 \tag{1}
$$
The last bound follows by maximizing a decreasing and an increasing line over $a\ge0$. The maximum occurs at $a=[h]_+$. A second necessary inequality is
$$
 b-u a\le\min(M,N).
 \tag{2}
$$
These are pointwise. In particular an integrated constraint alone can overestimate the available b.

Define three allocations, filling the other projected densities by the equations above.

| Rule | a | b |
|---|---|---|
| R, suppress B | $[z]_+$ | 0 |
| S, use B with minimal A | $[z]_+$ | $\min(M,[N]_+)$ |
| T, maximize B | $[h]_+$ | $M-r[h]_+$ |

All three are nonnegative on the **whole** ball and can supply the y component. Here are the details.

* For R and S on $N<0$, b vanishes and $p_G=0$. The forms $f-a_fz,c-a_c z$ are strictly positive there. On $N\ge0$ one has $a=0$, $0\le b\le M,N$ and $p_C\ge c-b_cM>0$.
* T agrees with S on $h\le0$, since $N\ge M>0$. On $h>0$ set $a=h,b=j$. Both $p_F,p_G$ vanish. We have $j>0$ and $p_C=c-b_cM+(b_c r-a_c)h>0$ since $b_c r-a_c>0$.
* In each case $D=b_y b+c_y p_C>|Y|$. For R and S this follows from $b_y-b_c c_y>0$ and the floors on $c_y c\pm Y$ and $c_y(c-a_c z)\pm Y$. For T on $h>0$ use $b_y j+c_y(c-a_c h-b_c j)\pm Y$.

Give the B pair densities $b(1\pm Y/D)$ and C pair $p_C(1\pm Y/D)$ with plus for the positive y word. This supplies Y and preserves the projected equalities. By reflection the odd terms have zero integral, so each pair member has the prescribed mean load. For pointwise interpolations with constant mixing weights, one may mix these densities directly. This step handles both **individual** capacities in each pair.

## SA2 · PROVED · Sharp yield for a general reflected law

Define the two target averages
$$
 Z=E[z]_+,\qquad H=E[h]_+
$$
where the positive part is taken before expectation. Write
$$
 W=M_0-rH,\quad S_0=M_0-(r+u)H+uZ,\quad
 \Phi=g_0-a_g Z,\quad
 \Gamma=g_0-a_g H-b_g W=\Phi-b_g S_0 .
$$
Thus $W$ is mean b in T. $S_0$ is mean b in S by $\min(M,[N]_+)=M-[M-N]_++[-N]_+$. We have $0\le S_0\le W$ and $H-Z=(W-S_0)/u$. Also
$$
 \Phi=E[g]_+,\qquad \Gamma=E[g-b_gM]_+ .
$$
For the latter, T makes $p_G=0$ on $h\ge0$ and $p_G=g-b_g M$ elsewhere. Since $g_0-b_g M_0>0$, $\Gamma>0$.

For this calibrated receiver the **exact** interval of feasible probabilities is
$$
 \boxed{0\le t\le t_*=\min\{\eta,\ 1/\Gamma,\ (1+b_g)/\Phi\}.}
 \tag{3}
$$
Indeed $p_G\ge[g-b_gM]_+$ by (1) and $p_G+b_g b\ge[g]_+$. So $\bar p_G\le1,\bar b\le1$ imply both bounds. Conversely choose loads
$$
 B_*=\min(tW,1),\qquad
 A_*=tZ+\frac{[B_*-tS_0]_+}{u}.
 \tag{4}
$$
For $tW\le1$ take T. For $tS_0\le1\le tW$ mix S with T, giving T weight $(1-tS_0)/(tW-tS_0)$. For $1\le tS_0$ mix R with S, giving S weight $1/(tS_0)$. At coincident breakpoints use a coincident endpoint rule, avoiding any zero denominator. A rule whose unscaled load exceeds one is used only through its nonnegative **densities** in the construction. Assign the missing failure probabilities after mixing. These are not separate physical runs of invalid kernels.

The resulting G load is $\max(t\Gamma,t\Phi-b_g)$, hence feasible. Other loads are uniformly safe. To check this without assuming a sphere density, the zero first moment and linear interpolation between extreme values of h give $H\le h_{\max}/2$, since $h_0$ is the midpoint and $[h]_+$ is convex with a proper cut. Thus $W>0$. Always $t\le (1+b_g)/g_0=:T_0$. Then
$$
 A_*\le T_0 h_{\max}/2<0.553 .
$$
In rule T the F load is zero and the C load is bounded by $T_0(c_0-b_c M_0+(b_c r-a_c)h_{\max}/2)<0.761$. When $B_*=1$, F and C are bounded respectively by $T_0 f_0-b_f<0.543$ and $T_0 c_0-b_c<0.857$. These checks cover all intermediate t and all remaining capacities. The converse did not assume symmetric pair densities. This proves (3).

## SA3 · PROVED · Minimum cost and equality conditions

The exact source-off minimum at every feasible t is
$$
 \boxed{P_*(t)=t\ell_0+\delta_A A_*+\delta_B B_* .} \tag{5}
$$
In fact every decoder has $\bar b\le B_*$ by (1) and capacity. It must satisfy $\bar a\ge tZ$ and by (2) also $\bar a\ge tZ+(\bar b-tS_0)/u$. The cheapest possible expression at fixed $\bar b$ therefore decreases strictly in $\bar b$, since $\delta_A>0$ and both $\delta_B,\delta_B+\delta_A/u$ are negative. The constructed densities attain the bound. Every optimum has exactly the two loads (4). The other three projected loads are forced as well. The kernels need not be unique. On the first branch equality forces T pointwise, up to the splitting of transverse contributions. On the last branch equality forces $a=[z]_+$ almost everywhere.

For uniform $\nu$, if $L(X)$ has constant $L_0$ and vector of length $R/v$ in x,z, then $L=L_0+R U$ for a scalar uniform on $[-1,1]$. For $|L_0|<R$,
$$
 E[L]_+=(L_0+R)^2/(4R).
$$
Use zero for a nonpositive form and $L_0$ for a nonnegative one. Both h and z have proper cuts. The spatial result below follows by inserting the [enclosed averages](experiments/spatial.txt). Values displayed here are rounded, with $t=0.8q$.

| Yield factor q | Optimal off probability | An optimal allocation |
|---|---|---|
| 0 to 0.5711332244 | $0.7423994854q$ | T, no 111 |
| 0.5711332244 to 0.6279971310 | $0.7660617970q-0.0135143323$ | B full, S and T mixed |
| 0.6279971310 to 0.7525258340 | $0.7753647447q-0.0193565568$ | B full, R and S mixed |
| Above 0.7525258340 | Infeasible | 001 required beyond its budget |

The exact breaks are $1/(\eta W)$ and $1/(\eta S_0)$. The final limit $(1+b_g)/(\eta\Phi)$ is strict relative to $1/(\eta\Gamma)$ and below one. At this endpoint both 101 and 011 always report and 001 always reports. The effect is a real constraint on assigning the full joint distribution. The number 0.7525 is a fraction of the reference yield. The actual on-source report probability per copy is 0.60202067, with off probability about 0.56412544.

## SA4 · PROVED · What is invariant

For this charged parent and fixed v the mean and two positive-part integrals above predict the whole constrained optimum for every centered, y-reflected direction law. They are scalar evaluations of forms determined by the **calibrated effects and off costs**. Simultaneous changes of logical coordinates, target and forms preserve them by dual pairing. The privileged reflection and the charged constraints belong to the experiment. Rotating a readout while retaining the old calibration need not preserve any of them.

The temporal law has a different mean. Here t denotes centre report mass and failure is $I-t(I+v E[n]\cdot\sigma)$. For a y-reflected law with nonzero mean, replace each subscript 0 of a linear form by its actual mean. Equations (1), (2) and their lower cost bound still apply. The value (5) holds whenever the displayed interpolating allocation passes the other load checks. The automatic slack estimates made for zero mean do not extend by assumption. For the temporal target at full yield [BR2](../phase-014-background-floor/RECEIVER.md) certifies supply above one already on the two central blocks for S, $A_*=tZ$ and $\bar b=1$, with feasible residual rows. It therefore lies in the last cost regime, using the same pair in [the score proof](SCORES.md). At its centre mass the spatial law lies in the first regime. A common principle of comparison can give different numerical answers even at equal visibility, total centre mass and hardware.

The two averages predict a specific constrained price. They do not by themselves imply statistical equivalence of full records, unchanged estimation risk under arbitrary priors or a bound for unrestricted canonical observables.
