# The actual aperture law and two alternatives at the same total effect

## Record check

12 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [goal](../../05-meta-and-planning/05-GOAL.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [routes through 016-20](../../05-meta-and-planning/ROUTES-INDEX.md), [last decision](../phase-016-matched-encodings/FINAL-MEMO.md) and [design](DESIGN.md). Searched the project and [brief D3](../../01-context/RESEARCH-BRIEF.md) for temporal compression, two orbitals, Naimark dilation, aperture, transverse signs, reflection, charged capacities and biased decisions. [JT1–JT4](../phase-012-joint-register/JOINT-TARGET.md) give the physical target, [BF1](../phase-014-background-floor/FIXED.md) the paired integrals, [BR2](../phase-014-background-floor/RECEIVER.md) the pulse and [SA1–SA4](../phase-015-spatial-scores/ALLOCATION.md) the projected constraints. Changing the label law while fixing its temporal mean reopens route 016-7 and the limitation in SA4.

**CITED.** A supplemental web search used arXiv, Nature and journal queries on temporal electron tomography, finite qubit POVM simulation, rank-one decomposition and the Hughston–Jozsa–Wootters classification. The [1993 journal abstract](https://www.sciencedirect.com/science/article/pii/0375960193908809) describes the general finite ensemble decomposition result. The two-dimensional aperture construction below follows by conjugation. See the [device review](../phase-012-joint-register/bibliography/DEVICE-REVIEW.md) for physical limitations and the [phase review](bibliography/) for search scope. There is no priority or experimental claim.

## AT1 · PROVED · Fixing the temporal effect and the two tests

Keep the [BR2 calibration](../phase-014-background-floor/experiments/certificate.txt) throughout. Use the JT1 normalized full-line electron orbitals with aperture restriction J, Gram matrix $G_J=J^*J$, efficiency $\eta=4/5$, and visibility $v=0.133$. Write
$$
 \eta G_J=m(I+\mu\cdot\sigma),\qquad
 m=\tfrac{\eta}{2}(G_{11}+G_{33}),\qquad
 \mu=\frac{\eta}{m}\big(G_{13},0,(G_{11}-G_{33})/2\big)
$$
with the rail indices 1,3. The off-diagonal entry is real. The [JT4 enclosures](../phase-012-joint-register/experiments/target.txt) give $m=0.447814484785663\ldots$, $-0.08172<\mu_x<-0.08171$ and $0.73302<\mu_z<0.73304$. Throughout this memo $0\le q\le1$ scales the original temporal law, $t=qm$ is the centre report mass and $\nu$ is a probability law on directions n with $E n=\mu$. Allow $|n|\le1$. Its successful effect density is $t(I+v n\cdot\sigma)d\nu$ and its failure effect is $I-t(I+v\mu\cdot\sigma)$. The physical state with Bloch vector r reports with probability $t(1+v\mu\cdot r)$. These probabilities include every incident trial.

**Which aperture targets are allowed?** Before visibility dilution and thinning, every such law is the compression of a POVM on the transmitted two-dimensional subspace. Indeed let $V=JG_J^{-1/2}$ and $E(dn)=m(I+n\cdot\sigma)d\nu$. On the range of V take
$$
 D(dn)=\eta^{-1}V G_J^{-1/2}E(dn)G_J^{-1/2}V^* .
$$
It is positive, integrates to $VV^*$ and satisfies $\eta J^*D(dn)J=E(dn)$. Assign the orthogonal complement to a residual outcome that never occurs on the restricted rails. A law on two unit directions uses two rank-one effects summing to the identity there, hence an orthonormal projective measurement. The logical dilution is equivalent to replacing the logical input by $v\rho+(1-v)I/2$ before the ideal compression. This changes the failure effect as well. Thinning accepts a successful label with independent probability q. These descriptions specify target POVMs. The actual BR2 simulator sees the original input and only processes the observed word. An alternative aperture POVM changes the analyzer defining the target. It need not be a postprocessing of the adjacent rotor, or a direct physical analyzer with a separately demonstrated price.

Use the two [MT2](../phase-016-matched-encodings/SIGNATURE.md) forms $L=h,z$ from SA1. Write $L(X)=L_0+v d_L\cdot n$ with $X=(1,v n_x,v n_z)$ and $d_L$ in x,y,z order with zero y entry. Define $H=E[h(X)]_+$ and $Z=E[z(X)]_+$, taking positive parts **inside** the expectations. For opposite inputs along $d_L/\|d_L\|$ the prior probability of the positive pole is $\pi_L=(1+L_0/\|d_L\|)/2$. With unequal success probabilities the signed difference on failure is
$$
 \frac{L_0-t E L}{\|d_L\|}.
$$
Thus in general the best correct probability equals
$$
 1-\pi_L+\frac{t E[L]_+ +[L_0-t E L]_+}{\|d_L\|}.
 \tag{1}
$$
Integrate the positive part of the weighted likelihood difference, starting from always choosing the negative pole. For the temporal mean the [form enclosures](../phase-015-spatial-scores/experiments/spatial.txt) give $0.471<Eh<0.473$ and $-4.241<Ez<-4.238$. Both failure terms vanish even at the worst endpoint of the physical interval. The negative pole is chosen on failure. Thus H and Z are recovered at any positive t, including for asymmetric alternatives. At zero t the optimal price is zero, and the tests there contain no directional information.

## AT2 · PROVED · Feasibility throughout the original temporal interval

Use [SA1](../phase-015-spatial-scores/ALLOCATION.md) coordinates $F,A,B,C,G$ for 111, 110, the mean of 101 and 011, the mean of 100 and 010, and 001 respectively. The raw B and C columns are sums of the pair projections. With densities relative to $t\,d\nu$ write $a,b$ for the A and mean B densities. The other three are $p_i=i(X)-a_i a-b_i b$ for $i=f,c,g$ dual to $F,C,G$. Use $b_y,c_y$ for the positive y differences within pairs. Take
$$
 r_c=a_f/b_f,\quad u=-a_g/b_g,\quad M=f/b_f,\quad N=g/b_g,\quad
 h=(M-N)/(r_c+u),\quad z=-N/u,\quad j=M-r_c h.
$$
For any affine form a bar on the form denotes its mean under $\nu$. Put
$$
 W=\bar M-r_c H,\qquad S=\bar M-(r_c+u)H+u Z .
$$
These are the respective average B densities of T and S in SA1. The inequalities of SA1 give integrated loads
$$
 B\le B_*=\min(tW,1),\qquad A\ge tZ+[B-tS]_+/u .
$$
Write $\ell=s_F f+s_C c+s_G g$ and $\delta_A,\delta_B$ for the calibrated residual prices as in SA3. The cost $t\bar\ell+\delta_A A+\delta_B B$ has projected lower bound
$$
 P_{\rm proj}(t)=t\bar\ell+\delta_A\big(tZ+[B_*-tS]_+/u\big)+\delta_B B_* .
 \tag{2}
$$
This follows since $\delta_A>0$ and $\delta_B+\delta_A/u<0$. The lower bound uses no symmetry.

**A balanced T rule for every law of this mean.** In T set $a=[h]_+$, $b=\min(M,j)$ and $C=p_C$. Then $C\ge C_0=c-b_cM$ since $b_c r_c-a_c>0$. Put $Y=v n_y$. The B half-difference D must satisfy
$$
 L(n)=\max\{-b,(Y-c_y C)/b_y\}\le D(n)\le -L(n_x,-n_y,n_z).
$$
The interval is nonempty by the pointwise checks in SA1. At the temporal mean there is an affine upper bound
$$
 L(n)\le U(n)=2(\mu_z-n_z)+1.5n_y .
$$
Indeed the minima over the closed ball of $M+U$, $j+U$ and $U+(c_y C_0-Y)/b_y$ exceed 2.22, 0.50 and 0.075 respectively. Subtract the gradient norm from the intercept using the [calibration](../phase-015-spatial-scores/experiments/spatial.txt), $b_y=0.05508644916\ldots$, $c_y=0.10935707643\ldots$ and the displayed bounds on $\mu_z$. Since $E U=0$ and its reflected mean is also zero, the means of the two interval endpoints straddle zero. A constant convex interpolation gives a measurable D with $E D=0$, including the case of coincident means. The C half-difference $(Y-b_yD)/c_y$ then has zero mean too. This balances both pairs without requiring reflection of the input law. Rule R of SA1 also balances, simply taking $b=D=0$ and C half-difference $Y/c_y$.

**Capacities.** The Gram and form data imply
$$
 4.55<\bar M<4.57,\quad
 m\bar f<1.743,\quad m\bar c<0.743,\quad m\bar g<0.870 .
$$
By Cauchy–Schwarz,
$$
 H\le\frac{\bar h+\sqrt{\bar h^2+v^2\|d_h\|^2(1-|\mu|^2)}}{2}<1.15 .
$$
This uses $[h]_+=(h+|h|)/2$ and $E|n-\mu|^2\le1-|\mu|^2$. Hence $mW>1.22$. At $t=m$ use a constant mixture of the balanced T and R **densities**, with weight $1/(mW)$ on T. Then $B=1$ and $A\le mH<0.516$ since $Z\le H$ by SA1. The F load is below $1.743-b_f<0.890$, C below 0.743 and G below $0.870-a_g(0.516)-b_g<0.543$. All seven individual capacities hold. Add complementary failure, always failing on 000. Thinning proves feasibility for every $0\le t\le m$.

When $tW\le1$, T alone attains (2). Indeed its F load vanishes, C is below 0.743 and its G load scales linearly in t up to $1/W<m$, where the preceding G bound applies. This includes $t\le0.26$ uniformly since $W\le\bar M-r_c\bar h<3.84$. For y-reflected laws (2) holds with equality on the whole physical interval by the S,T and R mixtures in SA2. Once $B_*=1$, the other capacity checks above still hold since $A\le tH$ and reflection balances the pairs. For arbitrary laws with the temporal mean the other range needs a separate cost test.

## AT3 · PROVED · Two moments of the actual rotor

The original JT1 law is y-reflected, since the two compressed columns of each adjacent block are real and angle reversal conjugates the logical ray. Thus (2) prices the actual record on the entire interval. For clarity, with dimensionless time $s\in(-1/2,1/2)$ and the 100 ps aperture let $r_j=J^*u_j$, where $u_j(s)=e^{-2\pi i(j+21/20)s}$. Then $r_{-j}=r_j$ and $\sum_{j\in\mathbb Z}r_jr_j^*=G_J$. These are full-aperture Fourier columns of the incident orbitals. They have no relation to the three terminal storage axes.

For $L=h,z$ form $Q_L=L_0 I+v d_L\cdot\sigma$ and $D_j=[r_j,r_{j+1}]$. Let $T_j=D_j^* Q_L D_j$, $\tau_j=\operatorname{tr}T_j$ and $\Delta_j=\sqrt{\tau_j^2-4\det T_j}$. The exact unnormalized moment is
$$
 m E[L]_+=\sum_{j\ge0}\frac{\eta(\tau_j+\Delta_j)^2}{8\Delta_j}.
 \tag{3}
$$
Both forms are indefinite and the column pairs are invertible by JT2. Indeed the central measure on the two reflected blocks cancels the normalization of the Bloch direction against $\|D_j a\|^2$, with a uniform unit ray a in dimension two. The projected squared length on the positive eigenvector is uniform on $[0,1]$. Integrating the positive affine expectation gives (3), as in BF1. The terms correspond to pairs $j,-1-j$.

For z the [BR2 receipt](../phase-014-background-floor/experiments/certificate.txt) already encloses $mZ$ as its mandatory A load. For h a short independent bound uses just the central pair and residual Gram. Put $e=r_1/\|r_1\|$, $P=I-ee^*$ and $\kappa=\det Q_h/(e^*Q_he)$. The denominator is negative. Then $Q_h\preceq\kappa P$ by completing the square on the component along e. The jth term of (3) is bounded by $\eta\kappa(\|Pr_j\|^2+\|Pr_{j+1}\|^2)/2$ by averaging this positive quadratic majorant. Since $Pr_1=0$, the entire sum from $j=1$ is bounded by
$$
 \frac{\eta\kappa}{2}\operatorname{tr}\big[P(G_J-r_0r_0^*-2r_1r_1^*)\big].
$$

**NUMERICAL AT3a.** The [interval calculation](checks/calibrated.py) uses the JT4 Gram and central columns, the BR2 raw rows and the enclosed mandatory A load. In the [output](experiments/calibrated.txt), the line labelled “rotor H” gives the central term and its upper bound after adding the residual. Here $1.97304<\kappa<1.97305$ and the residual trace is below 0.000083142. With the central term above 0.37980945 this gives
$$
 0.37980945<mH<0.37987508,\qquad
 0.0114633409995250<mZ<0.0114633409995371 .
$$
Dividing these bounds directly by m gives $0.8481<H<0.8484$ and $0.02559<Z<0.02560$. The later “rotor summary” line recomputes H from the two-atom construction below and has a wider interval. Both switch points $q=1/(mW)$ and $q=1/(mS)$ lie below one, near 0.6906 and 0.8702. At $q=1$ the optimum is $0.369511723502\ldots$ as in BR2. The proof at intermediate q allows reallocation after changing q. Simply thinning the full-yield decoder need not minimize the price.

## AT4 · PROVED · A transverse constraint and its exact price on two-point laws

Consider two unit directions $n_1,n_2$ with positive centre masses $p,s$ at $q=1$ such that $p+s=m$ and $p n_1+s n_2=m\mu$. At general q use $qp,qs$. Define $Y=pv n_{1y}=-sv n_{2y}>0$ here, with $Y_1=qY,Y_2=-qY$. Attach a subscript i to a form for evaluation at $X_i=(1,vn_{ix},vn_{iz})$. In the two examples below $h_1<0$, $g_2<0$, giving $g_1>0$ and $h_2>0$ by SA1. Write
$$
 M_1=p M(X_1),\quad J_2=s j(X_2),\quad A_0=s z(X_2),\quad
 k=\frac{b_y+c_y p c_1-Y}{b_y+c_y b_c},\quad
 d=\frac{b_y}{b_y+c_y b_c},\qquad K(q)=d(1-q)+qk .
$$
Here $c_i=c(X_i)$ is the form dual to the C column. $M_1$ includes p. In particular $mH=s h_2$, $mZ=A_0$, $mW=M_1+J_2$ and $mS=M_1$. The same statements hold for the law obtained by averaging the two atoms with their y reflections. For this mirror law AT2 proves optimality of (2).

**Converse for the asymmetric law.** Use integrated row probabilities on atom i, denoted $F_i,A_i,B_i,C_i,G_i$, with the paired rows specified individually by $B_i\pm D_i$ and $C_i\pm E_i$. In this paragraph $G_i$ denotes a load, not the form $g_i$. The equations are
$$
 (F_i,C_i,G_i)=q p_i(f_i,c_i,g_i)-A_i(a_f,a_c,a_g)-B_i(b_f,b_c,b_g),
 \quad Y_i=b_yD_i+c_y E_i,\quad (p_1,p_2)=(p,s).
$$
Every individual probability lies in $[0,1]$. In particular $D_1\le1-B_1$ and $E_1\le C_1$. The first atom therefore forces
$$
 qY\le b_y(1-B_1)+c_y(qp c_1-b_c B_1-a_c A_1),
 \qquad B_1\le K(q).
 \tag{4}
$$
This bound is absent from the projection. Also $B_1\le qM_1$ and $B_2\le u(A_2-qA_0)$ by the F and G equations. Put
$$
 B_*=\min\{q(M_1+J_2),1\},\quad B_{1*}=\min\{qM_1,K(q)\},\qquad
 B_{2*}=B_*-B_{1*}.
$$
For total B one needs $A\ge qA_0+[B-B_{1*}]_+/u$. Substitution and the same decreasing slopes as in AT2 imply that the optimum is at least
$$
 P_{\rm skew}=qm\bar\ell+\delta_A(qA_0+B_{2*}/u)+\delta_B B_* .
 \tag{5}
$$
Here the numerical checks below give $B_{1*}\le B_*$.

**Matching decoder.** We use the following inequalities, verified in AT5 for both examples. They are sufficient for the construction.
$$
 0<d<k<1<M_1,\quad J_2>0,\quad
 q_1=\frac1{M_1+J_2}<q_D=\frac d{M_1-k+d}<q_2=\frac1{M_1}<1 ,
$$
$$
 p c_1>Y/c_y,\qquad s c_2-a_c A_0-(a_c/u+b_c)J_2>Y/c_y .
$$
Take $B_i=B_{i*}$ and $A_1=0$, $A_2=qA_0+B_2/u$. For $q\le q_D$, $B_1=qM_1$ and $0\le B_2\le qJ_2$. Above $q_D$, $B_1=K(q)$, $B_*=1$ and $B_2$ decreases, so the same bounds hold. On atom 1 the projected allocation interpolates between R and T, since $N_1>M(X_1)>0$. On atom 2 it also interpolates between R and T, now with $N_2<0$. In particular $G_2=0$. All projected entries are nonnegative. Their sums obey the AT2 bounds when B equals one and are the T loads before that.

Choose the signed pair splits
$$
 D_1=[qY-c_y C_1]_+/b_y,\qquad
 D_2=-\min(D_1,B_2),\qquad E_i=(Y_i-b_yD_i)/c_y .
$$
We have $D_1\le B_1$ since $p c_1>Y/c_y$ and $c_y b_c<b_y$. The cap $B_1\le K(q)$ gives $D_1\le1-B_1$. Thus $0\le D_1+D_2\le1-B_*$ and both B loads fit. On C one has $0\le E_1\le C_1$ and $|E_2|\le qY/c_y\le C_2$ by the displayed inequalities. The larger integrated C load is at most
$$
 0.743q+(b_y/c_y)(1-B_*)\le0.743q+0.504(1-q)<1,
$$
since $B_*\ge q$. Complete the stochastic rows with failure, including all of 000. This attains (5). The result includes $q=0$ by the zero allocation.

Consequently the exact excess over the mirror price is
$$
 P_{\rm skew}-P_{\rm proj}
 =\frac{\delta_A}{u}\,[\min(qM_1,1)-K(q)]_+ .
 \tag{6}
$$
It vanishes through $q_D$ and is strictly positive thereafter, including at one. The two laws agree on the entire projected distribution and the total effect. Equation (1) therefore gives identical results on both biased tests at every common q.

## AT5 · PROVED · A substitute with the actual rotor's two test results

**Choices after inspection.** First take a chord through the temporal mean with one end near the region where C is small and the other where $g<0$. The simple chord below was selected after varying the first x and y coordinates. Then use the exact rotor H and Z themselves to fix the chord. The [separate centered example](PAIR.md) has a different mean and a different sign of $N_2$.

**Example I.** Let
$$
 n_1=(-3/4,1/5,\sqrt{159}/20),\quad
 l=\frac{1-|\mu|^2}{|n_1-\mu|^2},\quad n_2=\mu-l(n_1-\mu),\quad
 p=\frac{ml}{1+l},\quad s=m-p .
$$
The second intersection is on the sphere and the centre equation holds by construction. The mirror law has four atoms with masses $p/2,p/2,s/2,s/2$ using each point and its reflected partner. It can equivalently be implemented at the ideal aperture by randomizing between a rank-one projective readout and its conjugate and retaining the setting label. The temporal Gram and incident coordinates here are real. The simulated assignment uses a single BR2 detector throughout.

**Example II.** Use the exact two integrals in (3), not their rounding. Let $a=(p,x_1,z_1)$ and $b=(s,x_2,z_2)$ now denote *weighted planar coordinates* before multiplication by v. Solve the three linear equations for b
$$
 \begin{aligned}
 (h_0,vh_x,vh_z)\cdot b&=mH,\\
 (z_0,vz_x,vz_z)\cdot b&=mZ,\\
 (1,-\mu_x,-\mu_z)\cdot b&=\tfrac12m(1-|\mu|^2)
 \end{aligned}
$$
and put $a=m(1,\mu_x,\mu_z)-b$. In the second equation $z_0,z_x,z_z$ are the coefficients of the form z from SA1. The last equation enforces
$$
 \lambda^2=p^2-x_1^2-z_1^2=s^2-x_2^2-z_2^2.
$$
The numerical enclosures below ensure an invertible system, $p,s>0$ and a positive radicand. Take the positive root and set
$$
 n_1=(x_1,\lambda,z_1)/p,\qquad n_2=(x_2,-\lambda,z_2)/s .
$$
Both directions have unit length, mean $\mu$ with weights $p/m,s/m$, and $Y=v\lambda$. Only atom 2 contributes to either positive part by the signs below. The first two equations therefore give **exactly** the original rotor H and Z. The rotor itself is reflected. Its optimal price is the same as that of the mirror alternative by (2), even though its label space and its projected distribution can differ. Consequently (6) compares the two-atom projective alternative directly with the actual rotor for every q. Retaining the full failure effect and both calibrated target decisions cannot predict this cost difference.

**NUMERICAL AT5a.** The [outward check](checks/calibrated.py) and [results](experiments/calibrated.txt) use JT4 and BR2. Lines prefixed “AT” and “rotor” refer to Examples I and II respectively. The printed planar rows include v in the last two entries. The switch order in the output is $q_1,q_2,q_D$. Rounded values or conservative ranges are given here. In both examples $h_1<0$, $g_2<0$, $p c_1>0.22$, $s c_2>0.48$, $A_0<0.012$, $J_2<0.33$, $Y/c_y<0.067$, and $a_c/u+b_c<0.51$. For the two c values apply $c\simeq(1.725372,6.646404,0.048878)$ to the respective weighted rows using the [BR2 projected basis](../phase-014-background-floor/experiments/certificate.txt). In particular $s c_2-a_c A_0-(a_c/u+b_c)J_2>0.30$. Together with $0.720<d<0.721$ these check the sufficient conditions in AT4.

| Quantity | I, simple chord | II, match to rotor |
|---|---:|---:|
| First mass p | 0.21424535 | 0.225 to 0.226 |
| Second mass s | 0.23356914 | 0.222 to 0.223 |
| Y | 0.00569893 | 0.00718 to 0.00723 |
| $M_1$ | 1.08388050 | 1.1491 to 1.1494 |
| $J_2$ | 0.32662442 | 0.2986 to 0.2990 |
| k | 0.97238322 | 0.9824 to 0.9831 |
| $q_1$ | 0.70896598 | 0.6904 to 0.6908 |
| $q_D$ | 0.86594123 | 0.8119 to 0.8126 |
| $q_2$ | 0.92261093 | 0.8700 to 0.8703 |
| Extra price at $q=1$ | 0.00016134345 | 0.00009938 to 0.00010243 |

In Example II the second mass is about 0.2224, its weighted planar entries about 0.1222 and 0.1777, with $\lambda^2$ near 0.00294. The full-yield difference is strictly positive throughout the enclosures. A law with this temporal mean is always feasible on the specified interval by AT2. The counterexample separates the **minimum background**, while preserving feasibility.

## AT6 · CONDITIONAL · A fixed electronic test

Use Example I at $q=1$. Select it after inspection because the gap exceeds that of Example II and the chord is available directly from the Gram. Keep TABLE and TAU from BR2, the 100 ps aperture, 112 GHz pole, original phase clock, sharp filled sea, empty reset, transmissions $0.8,0.8,0.491479$ and calibrated joint drive RMS below 1.999633. Interleave the two JT1 incident poles $(1,\pm i)^t/\sqrt2$ and source off, hiding the preparation from both firmware rules. Keep every terminal word. Neither the incident sign nor the source status may enter the decoder.

Test the event consisting of atom 1, including its reflection for the mirror law. In the asymmetric arm $B_1=k,D_1=1-k,E_1=C_1$, $B_2=1-k,D_2=k-1,E_2=-C_1$ at $q=1$. In the mirror arm take $B_1=1,B_2=0,A_1=0,A_2=A_0$. Before reflection one may take $D_1=Y/b_y$, $E_2=-Y/c_y$, $D_2=E_1=0$. The resulting individual densities are nonnegative by the checked bounds. Average this assignment with its reflected copy, retaining separate labels, so that each aggregated atom pair has zero signed differences. These are joint prescriptions for the mirror law. Only the combined word budgets apply.

For each input word the two cutoffs below are for the first event and any report. Multiply their ideal probabilities by $2^{20}$ and round to nearest, as checked in the [interval receipt](experiments/calibrated.txt). In either arm use one uniform integer from 0 to $2^{20}-1$, independently of the observation and preparation. Below the lower cutoff report the first event, up to but excluding the second cutoff report another successful outcome, and otherwise report failure.

| Word | Asymmetric | Mirror |
|---|---:|---:|
| 111 | (99779, 883016) | (75065, 930643) |
| 110 | (0, 36892) | (0, 1188) |
| 101 | (1048576, 1048576) | (1048576, 1048576) |
| 011 | (990659, 1048576) | (1048576, 1048576) |
| 100 | (80115, 563913) | (34390, 572995) |
| 010 | (0, 563913) | (34390, 572995) |
| 001 | (336536, 336536) | (320184, 320184) |
| 000 | (0, 0) | (0, 0) |

On the two incident signs the first-event probabilities are $p\pm Y$ in the asymmetric arm, about 0.21994427 and 0.20854642, and p on both in the mirror arm. Total reports have probability m on both signs in both arms. This distinguishes the label rules, including the y orientation that the two MT2 tests do not resolve. It does not certify the mirror law on each sublabel. Use one million independent stationary shots per sign and evaluate both rules on each word. Across eight frequencies the [Bernoulli bound](../phase-011-temporal-aperture/ELECTRON-TEST.md) gives probability at most $16e^{-12.5}<0.000060$ of any sampling error exceeding 0.0025. With an independently validated absolute systematic allowance of 0.00025 per frequency, plus $2^{-21}$ for rounding, reject a model discrepancy above 0.00276 from its exact prediction or any report on 000. Require a positive asymmetric first-event contrast above 0.00552 for separation from zero. Its predicted value $2Y$ exceeds twice this threshold.

To test the smaller off gap, use the conditional mean difference per off word as in [MD3](../phase-016-matched-encodings/DIGITAL.md). Subtract the mirror second cutoff from the asymmetric second cutoff and divide by $2^{20}$. In table order the numerators are $(-47627,35704,0,0,-9082,-9082,16352,0)$. The range is below 0.08. The statistic removes independent coin noise when estimating a difference of report probabilities on the same raw distribution. The two ideal optima are approximately 0.36962412 and 0.36946278. Their difference is enclosed between 0.0001613434498823 and 0.0001613434498825.

With thirty million independent stationary source-off trials, the probability of sampling error above 0.00004 is at most $2\exp[-2(3\cdot10^7)(0.00004)^2/0.08^2]<0.000001$. Require an independently bounded raw off-law total variation error at most 0.0002, giving systematic shift at most 0.000016 on this statistic. Add at most $2^{-20}$ for the two roundings. Reject a discrepancy above 0.000057 and require the measured paired mean above 0.000057 for positive separation. The predicted difference exceeds twice this allowance.

These are separate falsification tests within a total of 32 million triggers, excluding calibration and reset checks. Temporal correlations, carrier drift, leakage, preparation errors, finite temperature, detector confusion or unverified firmware must be covered by the stated assumptions or independently assessed. The paired mean tests the calibrated word law with specified cutoffs. Actual randomized electronics need separate conditional verification. The tests neither prove optimality under calibration errors nor validate an implemented physical rotor analyzer. No laboratory observations or repetition rate are claimed.

## AT7 · PROVED · Smooth alternatives matching the actual rotor

This extension was added after the two-point check. Keep $q=1$ and the same temporal calibration. Two statements are useful. For smooth densities supported on two small patches one obtains an exact optimum. For smooth densities positive on the entire sphere the following construction supplies a strict separation.

**Two patches.** Write $w_0=(mH,mZ)$ for the actual rotor moments. Replace the first two right sides of the linear system of Example II by $w=(w_h,w_z)$ near $w_0$, leaving the third unchanged. The two weighted planar vectors depend affinely on w. The positive root $\lambda$ is smooth, and every strict sign and inequality in AT4–AT5 persists on a sufficiently small open disk. Both maps $w\mapsto n_i(w)$ are smooth with invertible differential. Indeed, given either endpoint n, the other is the second intersection of the line through n and $\mu$ with the sphere, given by the formula in Example I. This recovers the two masses smoothly, with the index fixed by the sign of y. Evaluating $s(h_2,z_2)$ then recovers w. This smooth left inverse proves full rank between two-dimensional manifolds. Shrink the disk so each endpoint map is a diffeomorphism onto its image and the two images are disjoint.

Take a nonnegative smooth probability density supported compactly in that disk, radially symmetric about $w_0$. Average the two-atom direction measures with that density. The result has a smooth density on the sphere by change of variables with weights $p(w)/m,s(w)/m$, extended by zero outside the two patches. The mean is exactly $\mu$ and the two unnormalized moments are exactly $w_0$ by linearity and the fixed signs. Hence the full nonfailure effect and both tests agree with the rotor.

For each raw word, average its AT4 kernel over w, delivering the corresponding direction and filling unused mass with failure. This is a measurable valid stochastic kernel because the constituent capacities hold. Its cost at $q=1$ is
$$
 m\bar\ell+\delta_B+\delta_A\left(mZ+\frac{1-E_w k(w)}{u}\right).
$$
For the converse group the delivered labels into their two patches. All constraints used in (4) are linear in the integrated effects. The grouped first atom has the average weighted planar row and the average transverse component, so $B_1\le E_w k(w)$. The second gives $B_2\le u(A_2-mZ)$. Since $B\le1$ and $\delta_B+\delta_A/u<0$, the displayed cost is a lower bound as well. The excess over the physical rotor is exactly $\delta_A(1-E_w k(w))/u>0$. The support can be made small enough to retain an excess above 0.00009 by AT5a and continuity.

**Everywhere positive density.** Choose a smooth positive sphere law $\xi$ of mean $\mu$. For example tilt uniform measure by $\exp(\beta n\cdot\hat\mu)$ and normalize, with $\hat\mu=\mu/|\mu|$. The axial mean increases from zero to one as $\beta$ goes from zero to infinity, since its derivative is the positive variance and mass concentrates at the pole. Write $w_\xi$ for its two unnormalized moments. For sufficiently small $\epsilon>0$ translate the smooth disk density in w to centre $(w_0-\epsilon w_\xi)/(1-\epsilon)$, retaining support inside the original disk. Mix the resulting patch law with $\xi$ with respective weights $1-\epsilon,\epsilon$. This has mean $\mu$, exact moments $w_0$, and a smooth density positive everywhere. AT1 supplies its ideal aperture POVM and AT2 supplies a feasible decoder.

For a lower bound use a fixed measurable partition of the sphere separating the original two patch images. The two grouped effects vary continuously with $\epsilon$ by the translated density and boundedness of the integrands. The affine upper bound on $B_1$ in (4) and the affine lower bound $A_2\ge B_g^{(2)}/a_g+B_2/u$, where $B_g^{(2)}$ is the g coordinate of the grouped second effect, still hold by the transverse equation and $G_2\ge0$. In particular, writing K for this grouped upper bound on $B_1$, the cost is at least
$$
 m\bar\ell+\delta_B+\delta_A\left(\frac{B_g^{(2)}}{a_g}+\frac{1-K}{u}\right).
$$
At zero mixing this equals the attained two-patch value, since $B_g^{(2)}/a_g=mZ$. For sufficiently small positive mixing it remains strictly above the rotor cost. No equality with this lower bound or quantitative mixing radius is asserted in the full-support case. Neither extension prescribes a direct physical implementation of the changed analyzer.
