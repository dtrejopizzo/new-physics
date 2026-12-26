# Cost of the entire directional law for the fixed MIXED receiver

12 December 2026. The operating point is $q=1,v=133/1000$. The seven charged words can all contribute. The empty word always fails.

## Record check

Read [the design](DESIGN.md), [routes through 013-23](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [brief](../../01-context/RESEARCH-BRIEF.md), [last decision](../phase-013-charged-record/FINAL-MEMO.md), [JT1–JT4](../phase-012-joint-register/JOINT-TARGET.md), [MIXED](../phase-013-charged-record/MIXED.md), [CY1–CY3](../phase-013-charged-record/FRONTIERS.md), [CB3–CB4](../phase-013-charged-record/SOURCE-OFF.md), [order and postprocessing](../phase-013-charged-record/bibliography/ORDER-REVIEW.md) and [device controls](../phase-013-charged-record/bibliography/PHYSICAL-REVIEW.md). Searched project and context for row capacities, source-off penalties, angular support, full-sphere simulation, Haar, apex, convex order and excess charge. Route 013-20 left open the cost of directional allocation beyond the integrated lower bound. The general order and the design of the receiver have prior analyses. This memo derives a solution for that one calibration. Priority is unassessed.

## Protocol

Keep the [certified interval inputs](../phase-013-charged-record/experiments/mixed.txt) of the final 21-sine table MIXED. Allow arbitrary measurable stochastic decoders. Test whether a strictly necessary patch of 110 contributes a positive additional cost, whether y can be supplied with nonnegative pair coefficients everywhere and whether both 101 and 011 can exhaust their individual budgets. Numerical inspection suggested the basis 111, 100 plus 010, 001 and a sufficient allocation of 101 plus 011 using just the central two blocks. Verify inequalities on the whole ball and calculate the integral on each Haar block with a bound on the omitted sum. Use the [JT4 kernel](../phase-012-joint-register/checks/target.py) for the profile integrals, outward integer endpoints and no fitted coefficients. Any failed inequality invalidates that proposed allocation.

## BF1 · PROVED · Matching lower bound and decoder

Write the eigenstate direction of the primary reference effect as $n=(n_x,n_z,n_y)$ in the axis order of CY1. Its nonfailure measure on the qubit centre is $\mu$ with total mass $m<1$. Put $X=(1,v n_x,v n_z)$, $Y=v n_y$. The pairs $\lambda,\theta$ and the integer j label the adjacent rotor blocks of JT1. Under $\theta\mapsto-\theta$, X and the centre law are invariant and Y changes sign. This uses the real compressed columns of JT2. There is no dependence on a prior over incident states.

The normalized law requires nonnegative row densities $k_i$ with respect to $\mu$ such that
$$
 (X,Y)=\sum_{i\ne000} k_i e_i,\qquad \bar k_i:=\int k_i\,d\mu\le1 .
 \tag{1}
$$
Here $e_i$ is the raw Pauli row in order $(w,x,z,y)$. Indeed each nonfailure row of a feasible decoder is absolutely continuous with respect to $\mu$ by the centre equality and the positive centre weight of every charged word. Matching on all input states gives the row identity almost everywhere. Conversely (1) gives a decoder by assigning the missing row probability to failure and always failing on 000. Only the nonfailure rows need to be constructed. No normalized conditional histogram is used.

### Elimination with two free coefficients

Denote projection onto the first three entries by $\pi$. Use the following **projected** rows, with sums for the mirror pairs,
$$
 F=\pi e_{111},\quad A=\pi e_{110},\quad B=\pi(e_{101}+e_{011}),
 \quad C=\pi(e_{100}+e_{010}),\quad G=\pi e_{001}.
$$
The off-source probabilities $s_F,s_A,s_B,s_C,s_G$ use the same individual words and sums. By the exact symmetry in [CY2](../phase-013-charged-record/FRONTIERS.md) each pair has equal projections and equal off-source probabilities. The two last components are opposite within each pair. Set $b_y=2(e_{101})_y>0$, $c_y=2(e_{100})_y>0$. All unpaired charged words have zero last component.

Write $f,c,g$ for the coordinate forms dual to $(F,C,G)$. Evaluate these forms at X unless the argument is shown. Put
$$
 (a_f,a_c,a_g)=(f(A),c(A),g(A)),\qquad
 (b_f,b_c,b_g)=(f(B),c(B),g(B)).
$$
The free coefficients are $a=k_{110}$ and $b=(k_{101}+k_{011})/2$. Then the three forced coefficients are
$$
 p_F=k_{111}=f-a_fa-b_fb,\quad
 p_C=(k_{100}+k_{010})/2=c-a_ca-b_cb,\quad
 p_G=k_{001}=g-a_ga-b_gb . \tag{2}
$$
The last coordinate is achievable precisely when $|Y|\le H=b_y b+c_y p_C$ given nonnegative coefficients. The signed differences within each pair can then be chosen proportionally as below.

Define the linear form $\ell=s_F f+s_C c+s_G g$ and residual costs $\delta_A=s_A-\ell(A)$, $\delta_B=s_B-\ell(B)$. The [interval check](experiments/fixed.txt) verifies
$$
 a_g<0,\quad a_f,a_c,b_f,b_c,b_g>0,\qquad
 \delta_A>0,\quad \delta_B<0 .
$$
For **any** decoder, including ones depending on the entire label, the off-source rate is
$$
 P_0=\ell(\bar X)+\delta_A\bar a+\delta_B\bar b .
$$
In the relaxation keeping only the integrated law, the minimum is
$$
 P_{\rm int}=\ell(\bar X)+\delta_B .
$$
In fact $\bar a\ge0,\bar b\le1$ and the choices $0,1$ respectively are attainable in this relaxation. Take the other three integrals from (2), with equal loads for each member of a pair since $\bar Y=0$. All are strictly within their capacities by BF2. This tightens the rounded dual suggestion of CB3 without yet imposing the individual directions.

For the whole law, $p_G\ge0$ and $b\ge0$ imply
$$
 a\ \ge\ a_*(X)=\frac{[-g(X)]_+}{-a_g},\qquad
 P_0\ \ge\ P_{\rm int}+\delta_A\int a_*\,d\mu . \tag{3}
$$
The cap $g(X)<0$ has positive centre measure. Indeed $g_0>0$ and $v^2(g_x^2+g_z^2)>g_0^2$ by BF2, and every open patch of the unit sphere occurs by JT2. Word 110 therefore costs strictly more than its integrated optimum of zero.

### Allocation attaining both inequalities

Set $a=a_*$ and
$$
 M=f/b_f,\qquad N=g/b_g,\qquad
 b_*=\min(M,[N]_+),\qquad
 S=\int_{j\in\{-1,0\}} b_*\,d\mu,\qquad
 b=\frac{{\bf1}_{\{j=-1,0\}}}{S}\,b_* .
$$
The two central blocks give $S>1$. Thus $0\le b\le b_*$ and $\bar b=1$. The following inequalities are the sufficient tests used here. For any linear form $h$ in $(1,v n)$ check positivity throughout the ball by $h_0-v\|\vec h\|>0$.

* On $g<0$, $b=0$ and $p_G=0$. Here $p_F=f-a_f g/a_g$ and $p_C=c-a_c g/a_g$. Both have strictly positive global minima and $c_y p_C\pm Y$ do too with these formulas.
* On $g\ge0$, $a=0$ and the bounds $b\le M,N$ ensure $p_F,p_G\ge0$. Also $p_C\ge c-b_c M>0$. The margin $H-|Y|$ is positive since $H=c_y c+(b_y-c_y b_c)b$, $b_y-c_y b_c>0$ and $c_y c\pm Y>0$. An exploratory stronger requirement $c-b_c N>0$ on the entire ball fails. The bound using M suffices, including where N is larger.

Use the individual densities
$$
 (k_{101},k_{011})=b(1+Y/H,1-Y/H),\qquad
 (k_{100},k_{010})=p_C(1+Y/H,1-Y/H).
$$
The positive margin makes these assignments nonnegative everywhere. Their y component is exactly Y. The terms odd in Y integrate to zero by the angular reflection, so each member of the first pair has load one and each member of the second has load $\bar p_C$. This verifies the two separate constraints in each pair. For the remaining loads substitute $\bar a=\int a_*\,d\mu$, $\bar b=1$ in (2). BF2 checks them strictly below one. Thus the minimum for this receiver is exactly
$$
 \boxed{ P_{\rm MIXED}=\ell(\bar X)+\delta_B+\delta_A\int a_*\,d\mu . } \tag{4}
$$
Strict residual signs imply that every optimizer must use $a=a_*$ almost everywhere and exhaust the individual 101 and 011 budgets. The allocation of those two words across labels need not be unique. The construction prescribes a single state-independent probability kernel for the exact experiment. In particular 110, although strongly suppressed, cannot simply be dropped.

### Evaluating the integral without gridding angles

Let $r_j$ be the two real compressed columns of JT2 indexed individually, and write $W_j=[r_j,r_{j+1}]$. The unit spinor $z=(\sqrt{1-\lambda},e^{i\theta}\sqrt\lambda)^t$ has uniform ray distribution, since its azimuth and its third Bloch coordinate $1-2\lambda$ are independent uniform coordinates on the sphere. At a given j the ideal centre density relative to this distribution is $\eta\|W_j z\|^2/2$, with $\eta=4/5$. For a three-coordinate linear form h define
$$
 T_j(h)=W_j^*\big(h_0 I+v h_x\sigma_x+v h_z\sigma_z\big)W_j .
$$
Multiplication by the centre density cancels the normalization in the Bloch direction. In particular the integral of $[h(X)]_+$ on this block equals $\eta/2$ times the uniform ray mean of $[z^*T_j(h)z]_+$. Block $-1-j$ has the same mean because its columns are exchanged. If $\lambda_+>0>\lambda_-$ are the eigenvalues of $T_j(h)$, the squared projection onto its first eigenvector is uniform on $[0,1]$ by rotational invariance. Hence the sum over these **two** blocks is
$$
 I_j(h)=\frac{\eta\lambda_+^2}{2(\lambda_+-\lambda_-)} .
 \tag{5}
$$
Without the positive part the corresponding paired integral is $\eta\operatorname{tr}T_j(h)/2$. These expressions use the physical centre weight and the unnormalized nonfailure law. Applying $b_*=M-[M-N]_++[-N]_+$ gives
$$
 S=\eta\operatorname{tr}T_0(M)/2-I_0(M-N)+I_0(-N),\qquad
 \bar a_*=\frac1{-a_g}\sum_{j\ge0} I_j(-g).
$$
All required positive parts use indefinite matrices by BF2 and the invertibility of the blocks. This calculation avoids assuming a uniform law on the **compressed** directions.

### Remainder after j equal to 17

For $j\ge1$ use the paired integral representation of [JT2](../phase-012-joint-register/JOINT-TARGET.md) and write $r_j=(-1)^{j+1}u_j(1,t_j)^t$ with $u_j>0$. The ratios $t_j$ increase strictly to $-27/25$. To see the limit, multiply the JT2 integrals by $j^2$ and pass to the limit by domination for $j\ge2$. The first and second limiting components before the signs are
$$
 \frac2\pi\int_0^1 x\sin(\pi x)\cos(k\pi x/2)\,dx
 =
 \begin{cases}32/(9\pi^3),& k=1,\\ -96/(25\pi^3),&k=3.\end{cases}
$$
In particular each individual column has negative x and z Bloch components. Since $g_x,g_z<0$ and $g_0>2$,
$$
 -\operatorname{tr} T_j(-g)\ge 2D_j,\qquad
 D_j=\|r_j\|^2+\|r_{j+1}\|^2 .
$$
Put $d_j=|\det W_j|$. By BF2,
$0<-\det T_j(-g)=[v^2(g_x^2+g_z^2)-g_0^2]d_j^2<d_j^2$.
Thus $\lambda_+\le d_j^2/(2D_j)$ and the eigenvalue gap is at least $2D_j$.

For $j\ge2$, JT2 and the weight-ratio estimate in JT4 give
$$
 u_j\le\frac1{j^2-1},\qquad
 |t_{j+1}-t_j|\le\frac{4(2j+1)}{(j^2-1)(j+1)^2}\le\frac{12}{j^3}.
$$
Now $d_j=u_j u_{j+1}|t_{j+1}-t_j|$, $D_j\ge2u_j u_{j+1}$ and $u_j u_{j+1}\le2/j^4$. In (5) use $\eta/[2(-a_g)]<5$. The omitted contribution to $\bar a_*$ is bounded by
$$
 \sum_{j\ge18}\frac{5d_j^4}{8D_j^3}
 \le \frac{5\cdot 2\cdot12^4}{8\cdot8\cdot15\cdot17^{15}}<10^{-15}.
$$

## BF2 · NUMERICAL · Outward certificate

Run [fixed.py](checks/fixed.py) from this directory. The [retained output](experiments/fixed.txt) uses deterministic Python 3.9.6 with no runtime inputs.

    python3 -I -S -B -W error checks/fixed.py

The calibration constants are the lower endpoints in units of $10^{-19}$ from the final word table of [mixed.txt](../phase-013-charged-record/experiments/mixed.txt), with one grid unit added at the upper end. The exact y zeros, pair conjugations and off-source symmetries are from the [waveforms](../phase-013-charged-record/MIXED.md). The code uses $10^{-120}$ outward arithmetic. For a grid numerator n the lower square root numerator is $\lfloor\sqrt{10^{120}n}\rfloor$ and the upper uses one more. Cross products divided by the scalar triple product give the dual forms. For $\bar X$ and $r_0,\ldots,r_{18}$ the reviewed JT4 Taylor and monomial routines are reused with the same $10^{-41}$ padding per entry. Specifically, for the restriction Gram J in rail order 1, 3, use $\bar X=\eta((J_{11}+J_{33})/2,vJ_{13},v(J_{11}-J_{33})/2)$. The block routine uses $\lambda_\pm=(\operatorname{tr}T\pm\sqrt{(\operatorname{tr}T)^2-4\det T})/2$ and checks the determinant sign on every evaluated pair.

| Test | Enclosed result or strict bound |
|---|---:|
| $a_g,b_g$ | $-0.087157<a_g<-0.087156$, $0.230182<b_g<0.230183$ |
| $\delta_A,\delta_B$ | $0.0005173<\delta_A<0.0005174$, $-0.0028184<\delta_B<-0.0028183$ |
| Minimum of $f$, $f-a_f g/a_g$, $c-b_c M$ | Above 0.02989, 1.4767 and 0.36296 respectively |
| Minimum transverse margin outside and inside the cap | Above 0.01104 and 0.18129 respectively |
| Central supply S | [1.2159000871154441, 1.2159000871154446] |
| Mandatory 110 load | [0.0004204209507506, 0.0004204209507507] |
| 111, each of 100 and 010, 001 loads | Between 0.83204 and 0.83205, 0.51432 and 0.51433, 0.69609 and 0.69610 respectively |
| Integrated minimum | [0.3781433069067565, 0.3781433069067566] |
| Directional correction | [0.0000002175089310, 0.0000002175089311] |
| **Full-law minimum** | **[0.3781435244156875, 0.3781435244156876]** |

The first reviewed interval execution passed. Keeping only the central pair in the 110 integral gives about 0.00042042092874, useful for screening but short of the full value. The additional contribution from the next pair alone exceeds $2.2\cdot10^{-11}$. The optimal decoder improves the original off rate of about 0.38138642 without changing a gate, the fixed source-on law, the pole or the RMS ceiling. This benchmark permits a strict comparison with a replacement receiver. The result supplies no optimality claim over different pulse triples or for a perturbed calibration.
