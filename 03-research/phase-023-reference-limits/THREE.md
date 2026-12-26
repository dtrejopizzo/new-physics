# Three labels when the total excitation is hidden

## Record check

12 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [routes through 022-23](../../05-meta-and-planning/ROUTES-INDEX.md), [claims](../../05-meta-and-planning/CLAIMS.md), [brief](../../01-context/RESEARCH-BRIEF.md), [rail reference](../phase-007-finite-reference/FINAL-MEMO.md), [last decision](../phase-022-positive-kernels/FINAL-MEMO.md), [KT1–KT4](../phase-022-positive-kernels/TANGENT.md), [design](DESIGN.md) and [tagged comparison](TAGGED.md). Project searches covered finite phase standards, forgotten sectors, rare outcomes, quantized scores, fixed masses and displacement. In 007 the downstream analyzer is prescribed. Here any number-conserving readout is allowed, with a fixed alphabet after forgetting the sector. This changes 022-8 and 022-10. The equal-mass rule, probability floor, fourth label and finite-shift test were selected after inspection.

**CITED.** Additional arXiv, journal and web queries on the same date combined imperfect reference frames and Fisher information, rare postselection, quantized Fisher matrices, parameter-dependent support and displacement estimation. Compare [Šafránek, Ahmadi and Fuentes, v1, pp. 8–9, Example I](../../00-references/finite-reference/1404.6421v1.pdf) for a finite clock and a different phase problem, [Barnes, Han and Özgür, pp. 2–3, Lemmas 1–2](https://web.stanford.edu/~aozgur/FisherAllerton.pdf#page=2) for conditional scores, [weak-value concentration, pp. 3–4 and 8](https://arxiv.org/pdf/1410.7415#page=3) for a one-parameter comparison and [the regularity discussion, pp. 2–3](https://arxiv.org/pdf/1906.06185#page=2) for changing support. These are selected passage checks. All three labels below count in the same experiment. See the [phase review](bibliography/) for broader coverage. No priority claim.

## QR1 · PROVED · Same supremum, different attainment

Use the number-one signal of the design. The argument works for every fixed integer $n\ge1$ of [QT2–QT3](TAGGED.md). Use their matrix M with subdiagonal $\beta=\sqrt{n+1}$ and superdiagonal $\alpha=\sqrt n$. For reference populations $r_j^2$ take $r_j\ge0$, $\|r\|=1$ on indices $0,\ldots,D$. The pure state with these amplitudes suffices for optimizing all the hidden-label problems here. QT2 simulates any mixed reference by pulling a Schur channel back to the measurement, preserving the symmetry and every reported probability.

Write F for the ordinary Fisher matrix at zero in $(Q,P)=(q/L,pL/\hbar)$ **before** independent erasure. Put
$$
 R=\sqrt{\det F},\quad \tau=\tfrac12\operatorname{tr}F,\quad d=Mr,\quad
 L(r)=\sum_{j:r_j>0}d_j^2,\quad \lambda=\lambda_D=\|M\|^2 .
$$
The active sectors have total excitation $n+j$ for $r_j>0$. Their weights have zero first derivatives. Omit zero-mass outcomes, whose ordinary derivatives vanish. QT1 gives
$$
 R\le\tau\le L(r)\le\lambda . \tag{1}
$$
A phase rotation of the signal at readout commutes with total number. Since the input is a number state, it rotates the displacement axes of F without changing central masses. Thus F can be made diagonal. The inverse-information score estimate in those axes attains physical rms product $\hbar/(\eta R)$ when $R>0$. This uses the incident information $\eta F$ and zero estimate on erasure.

**Result.** With three labels and no sector tag the supremum of R is $\lambda$. For every $D\ge1$ it is **not attained**. With a tag the same value is attained exactly for even D by QT3. Four labels with hidden sector suffice for the tagged precision at every fixed reference, and four are necessary for the support optimum at even $D\ge2$. For $D=0$ all first derivatives vanish. For $D\ge1$ the product infimum is $\hbar/(\eta\lambda)$, tending to $\hbar/[\eta(\alpha+\beta)^2]$ at large D. QR2 proves recovery.

**Necessity.** Let $\pi_{ji}$ be label probabilities conditional on sector j, $u_{ji}$ conditional scores divided by $\sqrt2$, and $u_i$ reported scores divided by $\sqrt2$. With $p_i=\sum_j r_j^2\pi_{ji}$,
$$
 p_i u_i=\sum_j r_j^2\pi_{ji}u_{ji},\qquad
 \sum_i\pi_{ji}u_{ji}=0,\qquad S=\sum_i p_i u_i u_i^\top=F/2 .
$$
On active sectors put $s_j=d_j/r_j$. By QT2 $\tau_j=\sum_i\pi_{ji}|u_{ji}|^2\le s_j^2$. The loss in half trace from forgetting j is
$$
 \sum_j r_j^2 B_j=\sum_j r_j^2\tau_j-\tau,\qquad
 B_j=\sum_i\pi_{ji}|u_{ji}-u_i|^2 . \tag{2}
$$
If $R=L(r)>0$, three positive labels and three affinely independent $u_i$ are necessary since they are centered with nonsingular covariance. Equality forces $B_j=0$ for all active j. The barycentric coordinates of zero in this triangle are unique. Consequently $\pi_{ji}=p_i$ for every active j. Hence $s_j^2=\tau_j=\tau$ is constant there. Conversely this suffices by using the same optimal trine in each active sector. For a fixed mixed reference use the coherence lengths d of QT2 instead.

For $R=\lambda>0$ equality also requires full support by QT3. Then $Mr=\sqrt\lambda\,r$ and $M^\top M r=\lambda r$, hence $M^\top r=\sqrt\lambda\,r$. Subtracting the first rows gives $(\beta-\alpha)r_1=0$, impossible. This excludes equality even with arbitrary unequal probabilities.

## QR2 · PROVED · Two rare labels approach the optimum

Fix a reference with $L(r)>0$ and choose small $p>0$. From here on lowercase p denotes a probability, with the kick always written P. Give each active j probabilities
$$
 \pi_j=\frac{p\,s_j^2}{L(r)},\qquad
 \pi_{j0}=1-2\pi_j,\qquad \pi_{j1}=\pi_{j2}=\pi_j .
$$
Require $\max_j\pi_j<1/2$. The reported masses are $(1-2p,p,p)$. Write $b=(1,1)^\top$, $H=bb^\top/2$, $c_j=\sqrt{1-2\pi_j}$. Use the real orthogonal matrix with columns
$$
 O_j=[C_j,f_j,g_j]=
 \begin{pmatrix}
 c_j&-\sqrt{\pi_j}\,b^\top\\
 \sqrt{\pi_j}\,b&I_2+(c_j-1)H
 \end{pmatrix}.
$$
Take the three output amplitude columns in order of signal numbers $n-1,n,n+1$ to be
$$
 -(f_j+i g_j)/\sqrt2,\qquad C_j,\qquad(f_j-i g_j)/\sqrt2 .
$$
They are orthonormal. Their reference indices are $j+1,j,j-1$. Drop absent columns and assign every orthogonal complement and unused sector deterministically to zero by direct sum. Use the QT2 rephasing for mixed references. These are three invariant effects defined also on high modes.

The derivative vectors of the joint probabilities of sector j and labels $0,1,2$ are the rows of
$$
 r_j d_j\,\operatorname{diag}(C_j)[f_j,g_j].
$$
The lowering arm has a minus sign in the Q tangent and both arms have the same positive imaginary sign in the P tangent. The two factors $1/\sqrt2$ cancel the probability derivative factor two. The conditional information is $s_j^2 I_2$, including zero when $d_j=0$. Summing the derivatives of labels 1 and 2 over j gives the rows of
$$
 \sqrt{p L(r)}[I_2+(A-1)H],\qquad
 A=\frac{\sum_{j:r_j>0}d_j^2 c_j}{L(r)} .
$$
The derivative of zero is minus their sum. Dividing the three outer products by their probabilities gives
$$
 F=L(r)\left[I_2-H+\frac{A^2}{1-2p}H\right],\qquad
 R=L(r)\frac{A}{\sqrt{1-2p}} . \tag{3}
$$
Use the QR1 rotation to attain the rms product. As $p\downarrow0$ at fixed reference this tends to the tagged precision. Then take positive references of QT3 approaching $\lambda$. Only positive p enters the limit. At $p=0$ the apparatus always reports zero at the origin and ordinary information vanishes.

**Four labels.** For exact tagged performance at a fixed reference add a zero score to three common trine scores $\sqrt2\,K e_i$, where $e_i$ are the three trine unit vectors and $K>\max_j s_j$. These are actual scores. In sector j take the QT2 trine with its **base amplitude only** multiplied by $s_j/K$. Each trine label has mass $s_j^2/(3K^2)$ conditional on j and the stated common score whenever used. Assign the residual $(1-s_j^2/K^2)$ times the base projector and the orthogonal complement to the zero label. The effects sum to identity. For $s_j=0$ one may simply report zero. Scores agree across sectors at each used label, giving reported $F=L(r)I_2$. A coin thinning the whole trine would fail to amplify its scores.

## QR3 · PROVED · Equal reported probabilities impose a sharp penalty

Assume $p_i=1/3$ only **after** pooling. Put $\mu=(\alpha+\beta)\cos(\pi/(D+2))$. The maximum R is $\mu^2$. For nonsingular S whiten the scores by $w_i=S^{-1/2}u_i$. Their equally weighted mean is zero and covariance is identity. The two coordinate columns divided by $\sqrt3$ span the plane orthogonal to the constant vector in $\mathbb R^3$ and are orthonormal, so $|w_i|=\sqrt2$. Hence
$$
 \operatorname{tr}\sqrt S=\sum_j r_j^2\sum_i\pi_{ji} w_i^\top u_{ji}
 \le\sqrt2\sum_j r_j^2 s_j
 =\sqrt2\,r^\top M r\le\sqrt2\,\mu .
$$
The last step uses the largest eigenvalue of $(M+M^\top)/2$, verified by its positive sine eigenvector. Since $R=2\sqrt{\det S}\le(\operatorname{tr}\sqrt S)^2/2$, this proves the bound. Equality holds with
$$
 r_j=\sqrt{2/(D+2)}\sin((j+1)\pi/(D+2))
$$
and the same aligned QT2 trine in each sector. After pooling its information is $(r^\top M r)^2 I_2$. The mean excitation is $D/2$ and the ceiling D. For $D\ge1$, $\mu^2<\lambda$ by QR1. For even D, $\lambda-\mu^2=(\beta-\alpha)^2\sin^2(\pi/(D+2))$ by QT3. The sine state also appears in [007](../phase-007-finite-reference/FRONTIER.md) for its own erased-record problem.

## QR4 · PROVED · Probability floors distinguish even and odd ceilings

Fix $D\ge1$ and a lower bound $p\in(0,1/3]$ on each reported probability at zero, before independent erasure. Equivalently the three non-erasure labels have incident masses at least $\eta p$. This imposes no conditional floor given the sector. Let $R_p$ be the maximal precision. QR5 gives a converging construction. With D and n fixed,
$$
 \boxed{\lambda-R_p=
 \begin{cases}
 \Theta(p)& D\ \text{even},\\
 \Theta(\sqrt p)& D\ \text{odd}
 \end{cases}\qquad (p\downarrow0).} \tag{4}
$$
These orders concern a fixed three-label alphabet. The constants need not be uniform as D grows.

**A general bound.** Use the pure reduction, with notation (1)–(2), and assume $R>0$. On the three score points the squared length is an affine function,
$$
 |u_i|^2=\tau+b^\top u_i,\qquad
 |b|\le\frac{2\tau^{3/2}}{R\sqrt p}.
$$
The intercept follows by centering. Indeed $b^\top S b=\operatorname{Var}(|u_i|^2)\le\tau^2/p$ since $|u_i|^2\le\tau/p$, and $\lambda_{\min}(S)\ge R^2/(4\tau)$. Write $Z_j^2=\sum_i\pi_{ji}|u_i|^2$. By conditional centering and Cauchy–Schwarz,
$$
 |Z_j^2-\tau|\le |b|\sqrt{B_j},\qquad
 |\sqrt{\tau_j}-Z_j|\le\sqrt{B_j}.
$$
The second bound is the norm triangle inequality. Thus
$$
 |s_j-\sqrt\tau|
 \le\sqrt{s_j^2-\tau_j}+
       \left(1+\frac{2\tau}{R\sqrt p}\right)\sqrt{B_j}.
$$
Square by Cauchy–Schwarz and integrate with weights $r_j^2$, adding the missing $d_j^2$ on inactive rows. By (2) the sum of the two squared error terms before weighting by the displayed coefficients, including the missing rows, is $\|Mr\|^2-\tau\le\lambda-\tau$. Hence
$$
 2\sqrt\tau(\sqrt\tau-\mu)\le
 \|Mr-\sqrt\tau\,r\|^2
 \le\left[1+\left(1+\frac{2\tau}{R\sqrt p}\right)^2\right]\,(\lambda-\tau).
$$
Here the first bound uses $\|Mr\|^2\ge\tau$ and $r^\top M r\le\mu$. With $a=(\mu^2+\lambda)/2$ we obtain a strict separation for all p,
$$
 \lambda-R\ \ge\ \min\left\{\lambda-a,\
 \frac{2\sqrt a(\sqrt a-\mu)}{1+(1+4/\sqrt p)^2}\right\}.
 \tag{5}
$$
Indeed if $R\ge a$ use $\tau\ge a$ and $\tau/R\le 2$, and otherwise the first term suffices. This also covers singular information. At least one reported mass must tend to zero in every maximizing sequence.

**Stronger odd bound.** For odd D the odd-input block of $M^\top M$ has largest eigenvalue $\lambda'<\lambda$ by QT3. Put $g=\lambda-\lambda'$, $E=\lambda-\tau$ and $s=\sum_{j\ \rm odd}r_j^2$. Then $s\le E/g$ by the spectral bound. On the even sectors $\sum_{\rm even}r_j^2\tau_j\le\lambda' s$ since M exchanges parity. Applying the norm triangle inequality over these sectors and labels gives
$$
 \sum_{\rm even} r_j^2 Z_j^2\le(\sqrt{\lambda' s}+\sqrt E)^2 .
$$
The left side equals $(1-s)\tau+b^\top v$, where $v=\sum_{\rm even}r_j^2\sum_i\pi_{ji}u_i$. By global centering v is minus the corresponding odd sum, which has norm at most $\sqrt{s E}$ by (2) and conditional centering. For $R\ge\lambda/2$, $|b|\le4\sqrt{\lambda/p}$. Consequently
$$
 \lambda/2\le\tau\le E\left[
 (1+\sqrt{\lambda'/g})^2+\lambda/g+4\sqrt{\lambda/(pg)}
 \right].
$$
This bounds $\lambda-R$ below by $\lambda/2$ divided by the bracket, valid also when $R<\lambda/2$.

**Constructions.** Use (3) with the prescribed floor p small enough. The elementary bound $1-\sqrt{1-2x}\le2x$ gives
$$
 \lambda-R\le \lambda-L(r)+2 L(r)\max_j\pi_j .
$$
For even D choose once and for all a full-support optimizer of QT3, for instance equal squared weights on its two parity vectors. Then $\pi_j=O(p)$ and $L(r)=\lambda$. For $D=2m+1$ give the normalized top even vector $v$ of QT3 weight $1-\sqrt p$ in probability and give the remaining weight $\sqrt p$ uniformly to the odd sites. Then $\lambda-L(r)\le\lambda\sqrt p$. Every site has probability at least a fixed positive multiple of $\sqrt p$ for small p, so $\pi_j=O(\sqrt p)$. Both constructions eventually obey $\max_j\pi_j<1/2$ and the global masses are exactly $(1-2p,p,p)$. This proves (4). The order also transfers to the excess in the optimal physical product by taking reciprocals at fixed positive $\lambda$.

Both references use the whole ladder and are consumed per trial. Mean costs in units of $\hbar\omega$ above the reference vacuum are $\sum j r_j^2$. For the equal-weight even construction the mean is $D/2-(\beta^2-\alpha^2)/(2\lambda)$. At even D the normalized odd-site top vector h has mean $D/2$ by symmetry. In its even partner $M^\top h/\sqrt\lambda$ the cross terms in the squared amplitudes are symmetric about $D/2$, and the diagonal terms contribute the extra mean shift $(\alpha^2-\beta^2)/\lambda$. For the odd construction the mean is $(1-\sqrt p)\sum_{k=0}^m 2k v_k^2+\sqrt p(m+1)$ in the even-site indexing of QT3.

## QR5 · PROVED · Recovery at any fixed floor

For $0<p<1/3$ the optimum exists by compactness. Only the center and its two neighbors per active sector enter the probabilities and derivatives. Keep all $D+1$ such three-dimensional blocks, padding missing neighbors with unused coordinates. A triple of positive effects summing to identity in one block is equivalent to a $9\times3$ isometry split into three row blocks by stacking square roots. The effects are the row-block Grams. Restrict back to the actual sector and assign its complement to label zero. This construction continues across zero reference amplitudes because probabilities and derivatives before division use the original linear operators. Only global masses divide the derivatives, and these are bounded below.

For clarity, a two-sided finite approximation at fixed floor is as follows. Use simultaneous $\delta$ nets in Euclidean norm on the nonnegative unit vector r and in operator norm on each isometry. Entry grids followed by normalization and polar orthogonalization suffice. For a grid point within Frobenius distance $\delta/2<1$ of an isometry all singular values differ from one by at most $\delta/2$, so its polar part is within $\delta$ in operator norm. Discard rank deficient points. The same argument with normalization holds for the vector. Take the best R among net points meeting the floor as a lower bound, including the QR3 construction. These bounds converge because any feasible measurement can first be mixed by an arbitrarily small positive amount with independent uniform labels, making the floor strict.

For an upper bound take $\delta<p/8$ and use the relaxed floor $p-4\delta$. The net point nearest any feasible tuple changes each effect by at most $2\delta$ in operator norm on the full direct sum if complement assignments are held fixed. Its input vector changes by at most $\delta$. Each probability changes by at most $4\delta$, and each two-component derivative by at most $8h\delta$ where $h=\sqrt{n+1/2}$. Indeed in any real unit direction the pure input tangent has norm h, its change has norm at most $h\delta$, and the derivative is twice a real matrix element. Both derivative norms are at most $2h$. Subtracting the three outer products divided by their probabilities therefore gives
$$
 \|F-F'\|\le 3h^2\delta(64/p+32/p^2)=B_\delta .
$$
Both matrices have eigenvalues at most $2\lambda$ by (1). Each ordered eigenvalue changes by at most $B_\delta$, so adding $\sqrt{4\lambda B_\delta}$ to the relaxed maximum suffices for an upper bound on R. Compactness and continuity at positive masses give convergence of these bounds. At $p=1/3$ use QR3. These nets address existence and approximation only, with no claim of efficiency.

## QR6 · PROVED · A finite setting and a warning about finite shifts

Take $n=D=1$, populations $(9/10,1/10)$ and $p=1/100$. The mean reference excitation is $1/10$. Then $L(r)=19/10$, $\pi_0=1/1710$, $\pi_1=9/95$ and
$$
 R=\frac{\sqrt{854/855}/10+(9/5)\sqrt{77/95}}{\sqrt{49/50}} .
$$
Squaring positive endpoints gives $1.737<R<1.739$, strictly above the best equal-mass value $(1+\sqrt2)^2/4<1.458$. At efficiency $4/5$ the two rare labels each have incident probability 0.008 at the origin. The corresponding optimal product for this rule with axes aligned lies between $0.718\hbar$ and $0.720\hbar$. The unattained infimum over three-label rules is $0.625\hbar$.

**Finite shift.** Consider the specific QR2 analyzers, with pure nonnegative references. For any displacement and its negative the two input states differ up to a global phase by signal parity, since parity reverses the displacement and the original signal is a number eigenstate. In the three amplitude columns at $\pi_j=0$ this parity acts as $(-1)^n U$ with $U=\operatorname{diag}(1,-1,-1)$ in output coordinates. For $\pi_j>0$ the old amplitude matrix is left multiplied by $O_j$. Outcome phases can be changed freely in computing probabilities. Comparing the two inputs is thus equivalent to comparing $O_j$ and $U O_j U=O_j^\top$ acting on the same old amplitudes. Their operator distance is $2\sqrt{2\pi_j}$, by the two-dimensional rotation in the span of label zero and the equal sum of labels 1 and 2. This also bounds the distance after restricting to present columns.

For the two full distributions before erasure the sum of squared differences of square roots of probabilities is at most $8\max_j\pi_j$. Indeed this holds for the vectors of output amplitudes by summing over orthogonal sectors with total norm squared one. The unused parts resolved separately have identical probabilities under parity, and grouping outcomes only decreases the squared distance by the norm triangle inequality. After independent loss, the affinity $\sum_i\sqrt{p_i^+p_i^-}$ is at least $[1-4\eta\max_j\pi_j]_+$. For N independent repetitions of this rule the total variation of the two laws is at most
$$
 \sqrt{1-[1-4\eta\max_j\pi_j]_+^{2N}}
$$
by multiplying affinities and applying Cauchy–Schwarz to sums and differences of square roots. In both constructions of QR4 this tends to zero at every fixed N, uniformly in the displacement. At the origin the probability of seeing neither rare label is exactly $(1-2\eta p)^N$. Thus local information close to the supremum is compatible with poor sign discrimination at a fixed incident count. The parity estimate is for this construction and complement rule. It does not claim the same finite-shift behavior for all optimizing sequences.
