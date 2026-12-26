# Spatial control with fixed continuous marginal effects

## Record check

12 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [routes through 019-13](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [preceding decision](../phase-019-optimal-reconstruction/FINAL-MEMO.md) and [design](DESIGN.md). Searched the record and [brief](../../01-context/RESEARCH-BRIEF.md) for scalar marginals, modular position and momentum, matched sectors, Zak energy bounds, informational completeness, fixed yield and word costs. [Sectors](../phase-016-matched-encodings/SECTORS.md) match marginal effects in a price comparison. [AZ1–AZ4](../phase-017-asymmetric-records/ZAK.md) give the orbital conventions and restrictions. [RA5](../phase-019-optimal-reconstruction/ACTIVE.md) supplies one fixed spatial code. Here the changed question is how much precision can vary with those very marginal measures fixed, even with fixed loads and a fixed full background law.

**CITED.** Targeted arXiv and web searches on the same date combined informationally complete joint observables, phase space, postprocessing, fixed or trivial marginals, continuous secret sharing and uniform sums modulo one. [Carmeli, Heinosaari and Toigo, pp. 1–2 and 18–19, Proposition 5](https://arxiv.org/pdf/1111.3509#page=18) discuss finite conjugate observables and a uniqueness boundary. [Dibert and Csirmaz, p. 5, §3.1](https://arxiv.org/pdf/1310.7418#page=5) describe the Chor–Kushilevitz uniform sum construction used in MX1. These are selected passages. A related [thesis](https://www.etd.ceu.edu/2011/dibert_alexander.pdf) was accessible only as a search excerpt. See the [phase review](bibliography/) and [reconstruction literature](../phase-019-optimal-reconstruction/bibliography/) for adjacent methods and limits. No priority claim or new device. The spatial choice, two families, splitting constant and test below were selected after inspection.

## MX1 · PROVED · Exact scalar marginals allow all centered experiments

Fix the **last construction of RA5**, including its marginal shapes. The coordinates are $s\in(0,1)$ and $\phi\in[0,2\pi)$. With zero extension outside the indicated cell, take
$$
 g_i(s)=2\sin(2\pi(s-i/2)),\quad i/2<s<(i+1)/2,\qquad
 \chi_j(\phi)=\sqrt{12}\sin(3(\phi-j\pi/3)),\quad j\pi/3<\phi<(j+1)\pi/3,
$$
for $i=0,1$ and $j=0,\ldots,5$. Define probability measures
$$
 d\mu_s=\tfrac12\sum_i g_i^2\,ds,\qquad
 d\mu_\phi=\tfrac16\sum_j\chi_j^2\,\frac{d\phi}{2\pi},\qquad
 \nu=\mu_s\otimes\mu_\phi .
$$
Use $v=0.133$ and the common incident yield $t=2(G_{11}+G_{33})/5\simeq0.4478144848$ from the [JT4 Gram calculation](../phase-019-optimal-reconstruction/experiments/precision.txt). Require marginal effects $t I\,d\mu_s$ and $t I\,d\mu_\phi$, with one common failure $(1-t)I$. Thus this is a centered spatial control at the temporal **center** yield. Neither the JR17 densities nor the state-dependent temporal failure are imposed here.

In fact any feasible centered standard Borel experiment with this t and normalized contrast at most v on a finite parent with positive center weights can be delivered at the same precision with these two marginals. Even the joint center measure can be fixed at $t\nu$. To prove it, write the original successful effect as $t(I+p(l)\cdot\sigma)\,d\lambda(l)$, where $\lambda$ is a probability law on the label space $\mathcal L$ and $E_\lambda p=0$. The successful reporting kernel on word i has density $t k_i(l)$ relative to $\lambda$ by positivity of its raw center weight. Use the two cumulative distributions $F_s,F_\phi$ and define
$$
 D=(F_s(s)+F_\phi(\phi))\bmod 1 .
$$
Under $\nu$, D is uniform conditional on either single coordinate, since the two continuous cumulative transforms are independent uniforms. Choose a measurable $Q:[0,1)\to\mathcal L$ with law $\lambda$ under uniform input, for instance by embedding the label space as a Borel subset of the line and using a quantile, redefining on any exceptional null set. Replace the kernel by
$$
 t k_i(Q(D))\,d\nu .
$$
Its total load is unchanged, and either coordinate alone has the corresponding normalized marginal times that load, separately for each word. Substitution in the effect identity gives $p(Q(D))$ with the two prescribed marginal effects. Keep the original failure probabilities. The old label is recovered from the pair. Conversely the regular conditional law of the pair given $Q(D)$ under $\nu$ restores the new labels from the old independently of input and word, since their densities depend only on that function. This preserves the risks of all randomized procedures at every sample size as well as reporting costs. For squared loss, conditioning a randomized estimate on the observed labels can only reduce its risk, so deterministic minimax precision agrees as well. This argument also works for other atomless scalar marginal laws. It uses exact continuous labels, arbitrary measurable decoding and freedom in their joint dependence. It does not settle the two calibrated rotor marginals.

## MX2 · PROVED · Two families on the same output space

Work in the BR2 Pauli order x,z,y. Use the [SA1](../phase-015-spatial-scores/ALLOCATION.md) form h and set
$$
 e=(h_x,h_z,0)/\sqrt{h_x^2+h_z^2},\quad
 d=(e_z,-e_x,0),\quad y=(0,0,1),\qquad
 U=(d+y)/\sqrt2,\quad W=(d-y)/\sqrt2 .
$$
Thus $e,U,W$ are orthonormal and U and W have identical x,z projections. Every successful law below is
$$
 t(I+v n(s,\phi)\cdot\sigma)\,d\nu,\qquad |n|=1\quad \nu\text{-almost everywhere}.
$$
Within each family start at $\kappa=0$ and change a fraction $0\le\kappa\le1$ of each W group to U with its sign retained. The assignment is a deterministic function of the two output coordinates.

* **Antipodes.** In slot 0 assign columns $0,\dots,5$ the list $e,-e,U,-U,W,-W$. In slot 1 reverse every sign. In columns 4 and 5 perform the replacement when the local angular cumulative probability $\int_{j\pi/3}^\phi\chi_j^2\,d\phi'/(2\pi)$ is below $\kappa$, using the same rule for both slots. Each column still has opposite entries at every angle. In each slot the opposite signs within each column pair integrate to zero. The two conditional means of n vanish, so both marginal measures are exact.
* **Latitude.** Partition $[0,1)$ in the D coordinate from MX1, starting with $-e$ on length $1/4$. Follow with four intervals of length $3/16$ each for
$$
 n=e/3+(2\sqrt2/3)V,\qquad V=U,-U,W,-W
$$
in order. Replace on the initial fraction $\kappa$ of the last two intervals. The transverse terms cancel and the axial mean is $-1/4+(3/4)/3=0$. Apply MX1.

Every family member has the same joint center law. Within a family the full joint signal law also agrees on every state with zero y component. Neither auxiliary marks nor a disclosed random setting enter the output.

## MX3 · PROVED · BR2 attains the prices with common word loads

Keep [BR2](../phase-014-background-floor/RECEIVER.md) with the prescribed sea, pulses and readout. Let $X=(1,v n_x,v n_z)$ and $Y=v n_y$. Use the projected columns $F,A,B,C,G$ of SA1 and its coordinate forms $f,c,g$ in the basis $(F,C,G)$. B and C each sum two projected words. Put $r_c=a_f/b_f$, $M=f/b_f$, $N=g/b_g$, $h=(M-N)/(r_c-a_g/b_g)$. Evaluate all forms on X. For chosen A density a and B mean density b, set $p_i=i(X)-a_i a-b_i b$ for $i=f,c,g$, denoting these three densities by $p_F,p_C,p_G$ respectively. The choices are
$$
\begin{array}{c|cc}
 & a & b\\ \hline
 \text{Antipodes} & [h]_+ & M-r_c[h]_+\\
 \text{Latitude} & 0 & \min(M,N)/S
\end{array}
\qquad S=t E_\nu\min(M,N)\ \text{for the latitude}.
$$
In word order 111, 110, 101, 011, 100, 010, 001 take densities relative to $t\,d\nu$ given by
$$
 p_F,\quad a,\quad b\pm\frac{0.54Y}{b_y},\quad
 p_C\pm\frac{0.46Y}{c_y},\quad p_G ,
$$
where $b_y,c_y$ are the positive y differences of the two pairs, plus for 101 and 100. These reproduce X by the basis equations and Y since $0.54+0.46=1$. The additive split matters because the replacement generally breaks y reflection. The linear Y terms integrate to zero even conditional on either single coordinate, while X is pointwise unchanged as $\kappa$ varies. Hence **both marginal kernels for each word** and every individual load are unchanged within a family. Also the complete source-off joint measure is unchanged, since each pair has equal raw off probabilities. Assign unused mass and all of 000 to the one failure.

For antipodes the projected rule is T of SA1. It sets $p_F=0$ everywhere and $p_G=b_g[N-M]_+$. Its hinge mean is $H=(h_0+v\sqrt{h_x^2+h_z^2})/6$. For latitude $M,N>0$ on the support and $S>1$, giving positive $p_F,p_G$ and exact unit loads on both B words. MX6 verifies the strict split inequalities and remaining loads on the finite support. The off probability is $t\ell_0+\delta_A t E a+\delta_B t E b$ by SA1. Thus the respective minima for these laws are
$$
 P_{\rm anti}=t[\ell_0+\delta_B M_0+(\delta_A-r_c\delta_B)H],
 \qquad P_{\rm lat}=t\ell_0+\delta_B .
$$
The first attains the pointwise lower bound of [RA1](../phase-019-optimal-reconstruction/ACTIVE.md), whose necessity requires no reflection. The second attains the universal centered floor because $\delta_A>0,\ \delta_B<0,\ t E b\le1$. Consequently at this yield **0.370 is infeasible** for any centered spatial law, while both families fit 0.42. The latitude family works even at the exact floor. The load and off-law equalities compare different $\kappa$ in the same family. The two families have different costs.

## MX4 · PROVED · From optimal precision to complete loss of one axis

Write $R_m$ for the minimax squared Bloch error over the closed ball on m independent incident trials of a fixed design. For $\kappa<1$ let $C=\lim_{m\to\infty}mR_m$. By [RR1–RR3](../phase-019-optimal-reconstruction/RISK.md) this equals the worst trace of inverse Fisher information, with $R_m\le\min(1,C/(\sqrt m+1)^2)$. The strict hypotheses hold, since $v<1$ and the null is constant with positive mass. In the $(e,U,W)$ basis the central Fisher matrix per incident preparation in both families is
$$
 J(0)=\frac{tv^2}{3}\operatorname{diag}(1,1+\kappa,1-\kappa).
$$
For the antipodes, each independent coordinate reflection preserves the direction distribution, so the unique maximum of the strictly concave inverse trace in RR2 is at zero. It follows that
$$
 C_{\rm anti}=\frac3{tv^2}\left(1+\frac2{1-\kappa^2}\right).
$$
For the latitude family both transverse reflections remain. Hence the maximizer has input Bloch vector $\rho=(b/v)e$, $|b|\le v$. Summing the terms $tv^2 E_\nu[nn^\top/(1+v n\cdot\rho)]$ gives
$$
 J(\rho)=\frac{tv^2}{3(1+b/3)}
   \operatorname{diag}\left(\frac1{1-b},1+\kappa,1-\kappa\right).
$$
The trace of its inverse is quadratic in b with negative curvature. Thus
$$
 C_{\rm lat}=\frac{3(1+b_*/3)}{tv^2}
 \left(1-b_*+\frac2{1-\kappa^2}\right),\qquad
 b_*=\min\left(v,\frac{\kappa^2}{1-\kappa^2}\right).
$$
In particular the worst input reaches a pure pole at $\kappa=\sqrt{v/(1+v)}$. To recover the stated upper bounds, take the maximizing reference $\rho_*$ and average $\rho_*+J(\rho_*)^{-1}p/(1+p\cdot\rho_*)$, using $p=v n$ on reports and zero on failure. Shrink toward $\rho_*$ with weight $1/(\sqrt m+1)$ on that reference and project onto the ball as in RR2–RR3.

At $\kappa=0$ both attain the universal centered optimum $9/(tv^2)$, since every admissible central matrix has trace at most $tv^2$. RR3 gives the uniform asymptotic lower bound even for changing designs. For $\kappa\uparrow1$ the coefficient diverges. At $\kappa=1$ the two pure states $\pm W$ have identical laws for every m. Averaging their squared errors gives at least one, attained in the worst case by estimating zero. Hence $R_m=1$ exactly. This excludes an explanation by an invertible relabeling of the coordinates.

## MX5 · PROVED · Direct orbitals and a single shared spatial source

For the two antipodal endpoints take the [AZ1](../phase-017-asymmetric-records/ZAK.md) fixed-spin vacuum model on $L^2(\mathbb R)$, cell length $L>0$, momentum $P=-i\hbar\partial_x$ on $H^1$ and position X on $x\psi\in L^2$. Jointly measure the spectral variables of $\exp(2\pi i X/L)$ and $\exp(-iLP/\hbar)$, with $\phi=LP/\hbar\bmod 2\pi$. On rectangle $(i,j)$ choose a constant logical spinor $2u_{ij}u_{ij}^*=I+n_{ij}\cdot\sigma$ using the actual endpoint direction of MX2. Put
$$
 Z=g_i\chi_j u_{ij}^*/\sqrt6,\qquad
 \psi_c(L(k+s))=\frac1{\sqrt L}\int_0^{2\pi}
          Z(s,\phi)c\, e^{ik\phi}\frac{d\phi}{2\pi}\quad(k\in\mathbb Z).
$$
Each rectangle has center mass $1/12$. The two zero conditional means give an isometry and the exact undiluted scalar marginals. Vanishing sine traces match the Zak seam $Z(1,\phi)=e^{i\phi}Z(0,\phi)$ and all internal joins. Parseval and the two sine frequencies give the same kinetic quadratic form $4\pi^2 I$ in units $\hbar^2/(2m_e L^2)$ and the same first and second position forms
$$
 \tfrac12 L I,\qquad L^2\left(9+\int s^2\,d\mu_s\right)I\ \preceq\ 10L^2 I .
$$
Indeed position acts as $L(s+i\partial_\phi)$ and the real cross term vanishes. This uses weak first derivatives and allows infinite cell support. Retain independently with efficiency $\eta=4/5$ and then probability $t/\eta$. Replace each retained pair by an independent sample from $\nu$ with probability $1-v$. This gives the stated physical target with the same two marginal effects in both cases. The ideal orbitals differ. Cutting a sine at an interior angular quantile and jumping to another spinor need not preserve the position form, so this direct claim is limited to the endpoints.

**One fixed code for all delivered laws.** Instead keep just the ideal $\kappa=0$ antipodal code, or literally the RA5 axes $\pm e,\pm d,\pm y$. Its direction R is uniform at center on six signed orthogonal axes. After the reference efficiency $\eta$, use the kernel
$$
 K_R(ds\,d\phi)=\frac t\eta (1+3v R\cdot n(s,\phi))\,d\nu.
$$
Nonnegativity follows from $3v<1$. The mass is $t/\eta$ and the two marginal kernels are $(t/\eta)\mu_s$ and $(t/\eta)\mu_\phi$ even for fixed R. The identity $E RR^\top=I/3$ and $E R=0$ give $\eta E[(I+R\cdot\sigma)K_R]=t(I+v n\cdot\sigma)d\nu$. This operation on the ideal labels implements the visibility once. It may change both coordinate values on a trial. Only the final pair or failure is observed.

A single fixed **compressed** joint spectral measure has just one unprocessed law. Even a stochastic kernel on the efficient ideal antipodal reference with axes $e,U,W$ cannot reproduce the undiluted duplicate-U endpoint at this t. To produce unit directions $\pm U$, extremality requires mass entirely from the corresponding signed directions, whereas their required combined mass $2t/3$ exceeds the available $\eta/3$. No direct finite-position orbital realization for the latitude assignment is assumed. The electronic simulation in MX3 instead starts on the temporal code for the same logical qubit and pays only the BR2 prices. It has no spatial label input or source-status flag. These assertions concern the logical effects and specified resource model, without a spatial converter or hardware validation.

## MX6 · NUMERICAL · Margins and a separating event

The [interval check](checks/spatial_control.py) uses the [BR2 word intervals](../phase-014-background-floor/experiments/certificate.txt) and the JT4 yield endpoints from the [phase 019 check](../phase-019-optimal-reconstruction/checks/precision.py). It carries integer intervals on a $10^{-120}$ grid, rounding outwards with integer square roots. It checks every supported direction, positive split slack, effect residuals, off costs and word loads at both endpoints. Exact equalities follow from MX2–MX3, with zero in a residual interval serving only as a consistency check. Every intermediate load equals the corresponding endpoint load analytically. From this directory the reviewed deterministic Python 3.9.6 replay is `python3 -I -S -B -W error checks/spatial_control.py`. The second replay matched the [receipt](experiments/spatial_control.txt) byte for byte. No measurements or seed enter the calculation.

| Family | Minimum off | 111 | 110 | Each B | Each C | 001 | $C$ at $\kappa=1/2$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Antipodes | 0.415350868 | 0 | 0.13517046 | 0.98995802 | 0.54453627 | 0.65210982 | 1388.6451 |
| Latitude | 0.414515992 | 0.17173870 | 0 | 1 | 0.57695286 | 0.58453465 | 1397.6054 |

Here $S\simeq1.1368584120$ and the optimum is about 1136.1642. On the nonaxial labels the lower bounds on $b-0.54|Y|/b_y$ and $p_C-0.46|Y|/c_y$ exceed 0.0108 and 0.0055 respectively in the first family and 0.1735 and 0.3508 in the second. These margins test the individual pair members. A saturated unit load in the second family has no upward tolerance.

For a fixed joint event take the **original positive W group** throughout. In the first family it is the union of rectangles $(0,4)$ and $(1,5)$. In the second it is $5/8\le D<13/16$. On independent preparations of $+W$ and $-W$, count the event per incident trial including all failures in the denominator. Its probability difference is respectively
$$
 (1-\kappa)\,tv/3\simeq(1-\kappa)\,0.01985311,\qquad
 (1-\kappa)\,tv\sqrt2/4\simeq(1-\kappa)\,0.02105740.
$$
Indeed the event has center weight $1/6$ or $3/16$ before retention and the positive W projection there is $1$ or $2\sqrt2/3$ until replacement. At full replacement both differences vanish. Any single-coordinate test has zero pole contrast throughout. The off control predicts the same event probability across all replacements within each family. This binary comparison can refute the predicted correlations. Verifying full calibration and reconstruction precision requires more than this event.
