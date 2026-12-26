# A common family of seven stationary devices

## Record check

13 December 2026. Read the [continuation](DESIGN.md), [earlier routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 039-41, [context](../../01-context/), [FCB2–3](LOWER.md), [FCO1–3](OVERLAP.md), [FCS1–6](PRICE.md), [raw synthesis](../phase-035-alphabet/ASSIGNMENT.md) and [search comparison](bibliography/). Searches covered interactive testing, multiple alternatives, adaptive likelihood trade-offs and the response of a Naimark dilation. Reopen 039-24 to 039-26 and 039-32 with a sharper conditional loss inequality and six alternative directions about one stationary center. All directions, event masks, weights, counts and smoothing constants below followed inspection. Each adversarial device belongs to the abstract raw drift ball. No hardware mechanism for the perturbation is assumed.

## FCH1 · PROVED · The cost of a large likelihood increment

Use the FCO1 notation for a binary transcript. Conditional on any common history, let $q_i$ be the one-step midpoint law, $q_i(1\pm x_i)$ the two laws. Take $d=4t^2$, $s>4t^2$, and suppose there are numbers $z_i\ge0$ with
$$
 \sum_i q_i z_i\le d,\qquad
 |x_i|\le r\le.1,\qquad
 x_i^2\le z_i(1+\gamma |x_i|-s z_i/d),
$$
where $\gamma=0$ for a symmetric pair and 1 for an edge from a common center. Null probabilities can be ignored. These hypotheses are verified below. They strengthen the second-moment control when a large increment consumes some of the same allowance.

For $z>0$ write $R=x^2/z$ and put
$$
 L=s/[d(1+r)]-3>1,\quad p=1-r^2,\quad
 \beta=\gamma/3,\quad A=1+3\gamma/(4L).
$$
We have $R\le1+r$ and $z\ge x^2/(1+r)$. For $0\le u\le1$,
$$
 R(1-u^2x^2)^{-3/2}
 \le R+2(1+r)x^2
 \le 1+\gamma|x|-Lx^2
 \le A-(1-\beta)Lx^2 .
$$
The first bound uses the derivative of $(1-w)^{-3/2}$ below 2 on $[0,.01]$. The last completes the square for $\gamma=1$.

Use the Gaussian functions F, K and one-step function G of [FCO1](OVERLAP.md), at variance v and log-likelihood coordinate y. By the formula there for $G''$, the loss $G(0)+xG'(0)-G(x)$ equals
$$
 z\int_0^1 2(1-u)R(1-u^2x^2)^{-3/2}K(v,y+\operatorname{atanh}(ux))\,du .
$$
For $z=0$ it vanishes. Differentiating the Gaussian gives $K_y^2/K\le .294v^{-3/2}$ and the one-sided bound $K_{yy}\le .179v^{-3/2}$. Before dividing by $\sqrt{2\pi}$ the dimensionless maxima are $2/\exp(1)$ and $2/\exp(1.5)$ by differentiation. Taylor-expand K from above, using $|\operatorname{atanh}(ux)|\le u|x|/p$. The first two moments of u against $2(1-u)$ are $1/3$ and $1/6$. After removing z the integral is at most
$$
 AK-(1-\beta)Lx^2 K+\frac{A|x||K_y|}{3p}
   +\frac{.179 A r^2}{12p^2 v^{3/2}}
 \le A(K+C v^{-3/2}),\qquad
 C=\frac{.294 A/[36(1-\beta)L]+.179 r^2/12}{p^2}.
$$
For the last bound maximize the quadratic in $|x|$. Thus expected loss is at most $h(K+C v^{-3/2})$ where $h=dA$. The linear term averages to zero.

Start the FCO1 likelihood recursion at $(y,1)$ for a fixed y, allowing unequal testing weights. Telescope with step h, initial smoothing c and $v_*=c+Nh$. The same variance Taylor error and integral bounds as FCO1 give
$$
 \int\min(e^y p_0,e^{-y}p_1)\ge
 B=F(v_*,y)-C I_3-.1h(I_1+I_3)
$$
for transcript densities including all learner coins. Here $I_1=h/\sqrt c+2(\sqrt{v_*}-\sqrt c)$ and $I_3=h/c^{3/2}+2(1/\sqrt c-1/\sqrt{v_*})$. This finite comparison holds conditionally at each step. No normal approximation to training data is involved.

## FCH2 · PROVED · Several alternatives sharing one center

Suppose an admissible center and k admissible outer devices have pairwise disjoint success sets of learned rules. Include all prior randomness in the transcript and integrate only fresh reporting coins. The outer success sets $S_j$ are disjoint and the center gives their union probability at most .05 for a successful learner. For some j, $P_0(S_j)\le .05/k$. But $P_j(S_j^c)\le.05$. Therefore
$$
              B\le .05(e^{-y}+e^y/k) . \tag{1}
$$
Indeed the weighted overlap is bounded by the errors of the test selecting j on $S_j$. The same B must hold on every center-to-outer edge. This argument requires separation also between **outer** devices. If those shared successful decoders, the division by k could fail.

Let V denote the raw measurement isometry. Choose $Y_1,Y_2$ with $V^\dagger Y_a=0$ and for a real unit vector n write $Y_n=n_1Y_1+n_2Y_2$. Assume contractions on the two coordinate axes and on directions used for outer devices. Take
$$
 W^2=I+s(Y_1^\dagger Y_1+Y_2^\dagger Y_2)
$$
with positive W. Use $\theta=0$ or $\theta=2t$ and $n=(\cos(j\pi/3),\sin(j\pi/3))$, $0\le j<6$. A common raw alphabet is obtained by forgetting the copy in the following three-copy isometry,
$$
 \begin{pmatrix}
 V+\theta Y_n\\
 \sqrt{s-\theta^2}\,Y_n\\
 \sqrt s\, Y_{n^\perp}
 \end{pmatrix}W^{-1}.
$$
Summing squared amplitudes cancels the direction dependence of the quadratic term by the real rotation. The three-copy center is independent of n on every event. Normalization is exact. By the FCO2 half-norm argument, $W^{-1}$ costs at most s, the added squared terms at most s and the cross term at most $|\theta|$ in TV uniformly on states.

For a pure probe let $\zeta=W^{-1}\psi$, $a_i=\|P_i V\zeta\|$, $b_i=\|P_iY_n\zeta\|$, $g_i=\Re\langle P_iV\zeta,P_iY_n\zeta\rangle$. On each edge, with the center first,
$$
 q_i=a_i^2+s b_i^2+s\|P_iY_{n^\perp}\zeta\|^2+2t g_i,\qquad q_ix_i=-2t g_i .
$$
Hence $r=t/(\sqrt s-t)$ suffices. Take $z_i=d b_i^2/q_i$ on positive cells. The sum bound follows by contraction. Cauchy–Schwarz gives $x_i^2\le z_i a_i^2/q_i\le z_i(1+x_i-s z_i/d)$. Stacking the amplitudes with square roots of mixing weights proves the same inequalities for mixed probes and stochastic grouping. They hold even for full raw training access. A one-direction triple uses the same proof without the perpendicular copy. For a symmetric pair at $\theta=\pm t$ the midpoint cross term vanishes, giving $\gamma=0$ and $r=t/\sqrt s$.

## FCH3 · PROVED · One physical perturbation for every edge

Take a faithful state $\rho$ and two real score functions $h_1,h_2$. Let $F(h)=(I-VV^\dagger)\operatorname{diag}(h)V$, as in [FCS1](PRICE.md). Choose an invertible positive matrix R with
$$
 R^2\succeq \rho M^*(h_n^2)\rho,\qquad h_n=n_1h_1+n_2h_2
$$
in the directions tested. Set $Y_a=F(h_a)\rho R^{-1}$. The inequality implies $Y_n^\dagger Y_n\preceq I$ since $F(h_n)^\dagger F(h_n)\preceq M^*(h_n^2)$. The common R makes the map linear in n. Normalizing the directions separately could spoil the differences along the hexagon.

Suppose the same decoder works for two devices. Write the two tilt vectors as $z,z'$ in the real plane. Their spacing is at least $2t$ and $(z-z')/\|z-z'\|$ has angle a multiple of 30 degrees. For any event with raw score matrix D, let $Q=V^\dagger DV$. The drift bound and success give $\|Q-A_0\|\le\tau=e+.0005=.00055$. Subtract the two physical effect errors conjugated by W. The common center cancels. After taking the expectation in $R/\mathrm{tr}R$, cyclicity gives
$$
 2t|\Re\mathrm{tr}(\rho V^\dagger D F(h_n))|
 \le e(1+2s)\mathrm{tr}R. \tag{2}
$$
This holds for the normalized difference n of that pair even if neither is the center.

For a traceless direction H approximate $q=M(H)$ by $p h_n$ with $p=M(\rho)$ and one-norm error $\epsilon$. Write $C_n=M^*h_n$. If c is the ideal event probability on the f packet and $a=.08$, then the calculation of FCB2, with state Cauchy–Schwarz after subtracting $ac+(1-a)\mathrm{tr}(A)/3$, gives
$$
 \Re\mathrm{tr}(\rho V^\dagger D F(h_n))
 \ge a\mathrm{tr}(HA)-\tau\|H\|_1-2\epsilon
 -\sqrt{\mathrm{tr}(\rho C_n^2)}
 \big(a\sqrt{\mathrm{tr}(\rho(A-cI)^2)}+\tau\big).
$$
Indeed the unprojected term differs from $\mathrm{tr}(HQ)$ by at most $\epsilon$, and $|\mathrm{tr}(\rho C_n)|\le\epsilon$. The remaining product is bounded in the state seminorm. If the difference points along the opposite orientation, swap the two devices. It suffices to check six unoriented axes, one selected spectral event for each.

## FCH4 · NUMERICAL · Common matrix and spectral masks

Use [packing.py](checks/packing.py) and [the output](experiments/packing.txt). Let U have the three physical packet columns and $G=U^\dagger U$. Use $\rho=U D_w U^\dagger$ with $D_w=\mathrm{diag}(.88,.06,.06)$. Use the two QN1 traceless directions given by the rows
$$
 10^{-3}\begin{pmatrix}
 3&8&0&6&77&-57&1000&0\\
 -5&-2&-9&8&55&76&0&1000
 \end{pmatrix}.
$$
Set $H(n)$ to their real combination. Form the two h columns by dividing each synthetic contrast by the positive synthetic mixture probabilities and rounding to ten decimals. The Euclidean row norms are below seven. For all six tested n the coordinate one-norm of $H(n)$ is below two, and the mixture has coordinate one-norm 1.12. Thus $\epsilon<10^{-7}$ by the $2.3\cdot10^{-9}$ column bound and the rounding loss. The [XME1](../phase-037-marginal-error/EIGHT.md) trace-norm estimate in packet coordinates gives $\|H(n)\|_1<2.36$.

Choose $R=UKU^\dagger$, where K has diagonal $(.356,.020,.0283)$ and upper triangle in the order fT, fX, TX
$$
 (.0005+.00228i,\ \ .00019+.00141i,\ \ -.00015-.00027i).
$$
Use [FCB3](LOWER.md) to form the packet matrices of $C_n$ and $M^*(h_n^2)$ from five raw sums for $h_1,h_2,h_1^2,2h_1h_2,h_2^2$. The program uses the printed overlaps and $.866025403784$ for $\sqrt3/2$, within $10^{-12}$ by squaring. The angular replacement changes h by less than $7\cdot10^{-12}$ and each squared weight by less than $10^{-9}$. The physical response columns have absolute sums below three by the trace norm bounds on the basis and trace preservation. Each raw moment coordinate therefore changes by less than $49(2.3\cdot10^{-9})+3\cdot10^{-9}$. Applying the packet conversion, including the overlap guard and magnitude at most 49 for the base moment, gives absolute complex entry errors below $2\cdot10^{-6}$. For the trace-norm test the angle error is covered by the $10^{-8}$ squared allowance since the coordinates are linear combinations of the two displayed rows with absolute sums below two. The same angle allowance is used in the mask calculation below.

The real block representation of a Hermitian matrix with real and imaginary parts A and B is the symmetric matrix with block rows $(A,-B),(B,A)$. Positive pivots give $K\succ0$, $\mathrm{tr}(KG)<.405$ and
$$
 K\widehat G K-D_w\,\widehat{U^\dagger M^*(h_n^2)U}\,D_w\succ10^{-5}I .
$$
The entry allowances, Gram error below $10^{-10}$ and $\|K\|\le\mathrm{tr}K<1$ cover the transfer to true matrices. This proves the required order for $R^2$. For $C_n$ enlarge absolute real and imaginary components by .000002. The weighted squared column norms divided by .995 bound $\mathrm{tr}(\rho C_n^2)$ as in FCB3. All are below $.03^2$.

For each n form 4096 equal energy bins. Retain bins with a positive computed midpoint pairing between the six off-diagonal coordinates and the centered spectral features. This defines six fixed masks. Integer truncation of the selection coefficients is part of that definition. For evaluating their contrasts each component uses the midpoint remainder $40000/(24\cdot2048^2)+10^{-9}$ of FCS5 irrespective of which bins were selected. Allow another $10^{-9}$ in the final pairing for angle rounding. All six ideal contrasts exceed .6372. The three absolute centered off-diagonals are below .021, .021 and .32, so $\mathrm{tr}(\rho(A-cI)^2)\le[1.88(.021)^2+.12(.32)^2]/.995<.12^2$.

## FCH5 · CONDITIONAL · Necessary counts

Use $s=.0000439,t=.000206$. The maximum drift is .0004998. The lower response in FCH3 is at least .0493733 and $2t(.0493733)>.00005(1+2s)(.405)$. This violates (2) on every pair, including outer pairs. For $c=.0185$, $y=.753$, $k=6$, at 23,600,000 launches FCH1 gives $B>.04135347$, whereas (1) requires $B<.04124226$. Thus any common learner needs **at least 23,600,001 launches**. The same obstruction holds for just the spectral law on the band. Neither the choice of the next probe by feedback nor full training access to all raw cells removes it.

For the calculation, completing squares gives $F(v,y)=e^y Q(\sqrt v+y/\sqrt v)+e^{-y}Q(\sqrt v-y/\sqrt v)$ with Q now the standard normal upper tail. Use integer square roots at scale $10^{16}$, degree 11 for $e^y$ plus at most twice the first omitted term on $[0,1]$, and the degree-16 exponential upper polynomial of FCO1 in the integral for each tail with $\sqrt{2/\pi}<.797886$. For the first argument use the upper root for the leading term and the lower root in the denominator. The second argument increases with the root. Both are positive at the tested counts.

As controls, retain the earlier [FCS5](PRICE.md) J bounds and recompute the slope at each stated s. Use $k=2,y=.28$ for the one-direction triples and $y=0$ for the symmetric pair. The programs give the following independent exclusions.

| Family | Event | $10^6s$ | $10^6t$ | c | N excluded |
|---|---|---:|---:|---:|---:|
| All, triple | E or P | 78 | 200.48 | .0085 | 20,000,000 |
| Deterministic bright, triple | E or P | 78 | 196.15 | .008 | 20,900,000 |
| All, pair | T or X | 90 | 351.70 | .0105 | 5,400,000 |
| Table 038, triple | E or P | 60 | 137.08 | .006 | 42,900,000 |
| Table 038, triple | T or X | 64 | 127.60 | .005 | 49,500,000 |

The seven-device bound supersedes both spectral controls on unrestricted and deterministic encoders. For the particular 038 table the strongest displayed floor is **49,500,001** from the individual Fourier windows. The family of alternatives uses two quadratures of the same coherence. The [separate response loss](SHARING.md) across all three laws is not added to any of these sample counts.
