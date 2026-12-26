# Which resource bounds restore a strict gap?

## Record check

12 December 2026. Read the [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [goal](../../05-meta-and-planning/05-GOAL.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [routes through 022-23](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [brief](../../01-context/RESEARCH-BRIEF.md), [design](DESIGN.md), [finite rail reference](../phase-007-finite-reference/FINAL-MEMO.md), [KT3–KT5](../phase-022-positive-kernels/TANGENT.md), [KD1](../phase-022-positive-kernels/DISPLACEMENT.md) and [QT1](TAGGED.md). Searches covered number conservation, phase references, photon counting, displacement estimation, energy tails, zero probabilities, rare scores, support and moment constraints. This examines the stability of the [optimized-signal construction](SIGNAL.md) under additional restrictions. The generating-function test, second-moment threshold and second-largest label test were chosen after inspection.

**CITED.** Supplementary arXiv and journal searches used imperfect reference frames, displacement sensing without phase reference, Fock counting, Fisher singularities and finite-energy probes. [Šafránek, Ahmadi and Fuentes, v1, pp. 4–6, Theorems III.1–2](https://arxiv.org/pdf/1404.6421v1#page=4) treat loss of quantum Fisher information under imperfect frames. [Oh et al., v2, pp. 2–4](https://arxiv.org/pdf/2006.09976v2#page=2) use Fock probabilities for a phase-independent displacement strength. The present test requires both signed first derivatives at zero with the preparation convention of [QT1](TAGGED.md). See the [phase review](bibliography/) for wider comparisons. No priority claim or new hardware proposal.

## QB1 · PROVED · A deficit identity controls the whole signal population law

Use the product preparation, joint phase averaging after the displacement, invariant effects and ordinary zero-point Fisher matrix F **before** erasure of [QT1](TAGGED.md). Allow mixed states. Let the signal populations be $\pi_n$ with $N=\sum n\pi_n\le1$ and the reference populations $p_j$ with $0\le j\le D$. Set
$$
 P(z)=\sum_n\pi_n z^n,\quad R(z)=\sum_j p_j z^j,\quad
 Q(z)=\sum_s q_s z^s=P(z)R(z)
$$
where $q_s$ is the initial mass of total excitation s. Here P and Q denote functions only. For the raising and lowering masses of QT1,
$$
 B(z)=\sum_s B_s z^s=R(z)(zP(z)+z^2P'(z)),\qquad
 A(z)=\sum_s A_s z^s=R(z)P'(z).
$$
Indeed the diagonal masses carried from level n are $(n+1)\pi_n$ to $n+1$ and $n\pi_n$ to $n-1$, convolved with the reference. No coherence assumptions enter these identities. The first moments justify the derivatives up to $z=1$ from below.

Let d be the score vector of the reported record, and $d_s$ that of the record with sector s appended, including the sector probability in the derivative. Write $E_s$ for integration against this **subprobability** of mass $q_s$. Put
$$
 T_s=2(\sqrt{B_s}+\sqrt{A_s})^2,\qquad
 I_s=E_s|d_s|^2,\qquad
 L_s=T_s-I_s+E_s|d_s-d|^2 .
$$
Even a dormant sector is included with $I_s=0$. QT1 gives $L_s\ge0$. Conditional expectation of the scores gives $\sum L_s=\sum T_s-\operatorname{tr}F$. Define
$$
 T_*=6+4\sqrt2,\quad \Delta=T_*-\operatorname{tr}F,\quad
 \delta=\sum_s(\sqrt{B_s}-\sqrt{2A_s})^2,\quad K=4+3\sqrt2 .
$$
Expanding and using $B(1)=1+N,\ A(1)=N$ yields
$$
 \boxed{\Delta=K(1-N)+\sqrt2\,\delta+\sum_s L_s .} \tag{1}
$$
In particular projecting away a rare sector cannot be justified by its small probability alone.

Let $P_*(z)=(2-z^2)^{-1/2}$ and $C_D=2^{D+1/4}$. By Cauchy–Schwarz
$$
 \sum_s|B_s-2A_s|
 \le\sqrt{\delta}\sqrt{2(B(1)+2A(1))}\le\sqrt{8\delta}.
$$
On $[1/2,1]$ one has $R(z)\ge2^{-D}$, and
$$
 \left(\sqrt{2-z^2}\,P(z)\right)'
   =\frac{A(z)-B(z)/2}{R(z)}\frac{2}{\sqrt{2-z^2}} .
$$
Integrating from 1, with length at most $1/2$, proves
$$
 \boxed{\sup_{1/2\le z\le1}|P(z)-P_*(z)|\le C_D\sqrt\Delta .} \tag{2}
$$

**A limiting check.** Along any sequence with fixed finite D and $\Delta\to0$, the probability laws are tight by the first-moment bound. Every subsequential limit has generating function $P_*$ on $(1/2,1)$ by (2). Power series uniqueness identifies every coefficient. Thus the whole sequence converges to
$$
 \pi^*_{2j}=\frac1{\sqrt2}\binom{2j}j8^{-j},\qquad \pi^*_{2j+1}=0.
$$
Since $P_*'(1)=1$ and (1) forces $N\to1$, the first moments converge as well. Subtracting any fixed finite partial sum of the first moments and then increasing its cutoff proves that no nonzero fraction of the excitation escapes to infinity. In fact $\sum_n(1+n)|\pi_n-\pi_n^*|\to0$. This conclusion need not hold for higher moments. It uses neither convergence of the scores at vanishing probabilities nor continuity of Fisher information at a change of support.

For independent retention $\eta=4/5$ every trace deficit at least $b>0$ implies the physical locally unbiased product is at least $2\hbar/[\eta(T_*-b)]$ when $b<T_*$, by KT3. Conversely a sequence approaching the free product must have $\Delta\to0$ and $F\to(T_*/2)I$ by the two-eigenvalue arithmetic–geometric mean inequality. All probabilities in the remaining tests are measured before this independent erasure.

## QB2 · PROVED · A finite cutoff or a sufficiently small second moment

**Upper tail.** For any integer $m\ge1$ put $h=1/(2m)$, let j be the least even integer at least m and set
$$
 c_m=\pi_j^*\,m!\,(h/2)^m>0 .
$$
Then
$$
 c_m\le C_D\sqrt\Delta+\Pr_{\rm signal}\{n\ge m\}. \tag{3}
$$
Indeed take the order m forward difference at $1/2$ with step h. It annihilates the first m monomials. On $P_*$ it is at least $\pi_j^* m!h^m$, since all coefficients are nonnegative and the m-th derivative of $z^j$ is at least $m!$ on this interval. This follows also by integrating the derivative over an m-dimensional cube of side h. The sum of the absolute coefficients of the difference is $2^m$. Apply this bound to (2) and to the tail of P. In particular a hard support cap $n\le m-1$ costs at least $(c_m/C_D)^2$ in trace, even with all sectors visible. This is a sufficient quantitative gap and can be very small.

**Second moment.** Suppose $\sum n^2\pi_n\le B_2<5$, with $B_2\ge0$. Put $\gamma=5-B_2$ and $u=\gamma/16$. Taylor's formula with a bounded second derivative from above gives
$$
 P(1-u)\le1-Nu+(B_2-N)u^2/2 .
$$
The first three derivatives of $P_*$ at 1 are $1,4,24$. The third derivative is nonnegative and nondecreasing, so
$$
 P_*(1-u)\ge1-u+2u^2-4u^3 .
$$
By (1)–(2),
$$
 C_D\sqrt\Delta+\frac{u+u^2/2}{K}\Delta
 \ \ge\ \gamma u^2/4>0 . \tag{4}
$$
This gives an explicit strict gap. In (4) and below an inequality $C_D\sqrt\Delta+c\Delta\ge b>0$, $c\ge0$, implies $\Delta\ge [2b/(C_D+\sqrt{C_D^2+4bc})]^2$. Independently, the subsequence argument and Fatou force a limiting lower bound of 5 on the second moment, even if second moments fail to converge.

**Sharp threshold for the supremum.** The limiting even law itself has second moment 5. For the three-label approximation by rare odd levels, one can enforce the very same bound. Use $\omega_n=(n+1)\pi_n^*/2$ for even n. The law assigning $\omega_n$ to level $n+1$ has first and second moments 4 and 28 by the displayed derivatives. At small $\varepsilon>0$ put mass $\varepsilon\omega_n$ at $n+1$ and use the unnormalized law $(1-6\varepsilon)\pi^*+5\varepsilon\delta_0$ on even levels. The mean is $1-2\varepsilon$ and second moment $5-2\varepsilon$. These are populations of one pure signal with phase choices as in the [signal construction](SIGNAL.md). The two rare masses remain unchanged by this even adjustment. At the amplitude level the even part differs from the limiting vector by $O(\varepsilon)$ in the common ladder graph norm, since it changes only a common factor and the vacuum coefficient. Thus each odd-label probability derivative changes by $O(\varepsilon^{3/2})$ relative to using the limiting even amplitudes, by Cauchy–Schwarz against the odd part of norm $\sqrt{\varepsilon}$. This leaves the limiting information unchanged. Even a uniform exponential moment is possible for any fixed exponent below $(\log 2)/2$, by the explicit coefficients. Finiteness of all moments, without small numerical bounds, does not by itself restore the gap.

## QB3 · PROVED · Score bounds and finite reporting

Suppose $|d|\le C$ almost surely for the reported record. No bound is imposed on the score with sector information restored. Then
$$
 2B_s\le T_s
 \le 2C^2 q_s+2L_s
$$
because $I_s\le2 E_s|d|^2+2 E_s|d_s-d|^2$. For integers $k>D+C^2$,
$$
 \sum_{s\ge k}B_s
 =\sum_{n+j\ge k-1}(n+1)\pi_n p_j
 \ \ge\ (k-D)\sum_{s\ge k-1}q_s .
$$
Consequently $(k-D-C^2)\sum_{s\ge k-1}q_s\le\Delta$. Every signal with $n\ge k-1$ belongs to this tail. With $k=\lceil D+C^2\rceil+2$ in (3) this yields
$$
 C_D\sqrt\Delta+\frac{\Delta}{k-D-C^2}\ \ge\ c_{k-1}>0 . \tag{5}
$$
The bound applies to discrete and continuous records, including sector tags if their scores are bounded.

If each occupied discrete label has probability at least $\rho>0$, take $C^2=T_*/\rho$ by the total trace bound. If an incident probability floor is used instead, divide that floor by $\eta$ for the non-erased labels. Thus every such discrete rule has a uniform gap at fixed D. Each individual finite alphabet experiment has some positive minimum among its occupied probabilities. Hence **no finite alphabet attains the free trace or product**. A fixed number of labels across experiments does not impose a common lower probability. On a continuous alphabet a pointwise lower bound on the density alone would not provide this conclusion.

## QB4 · PROVED · Near the free product, two out of three labels must become rare

For three reported labels, let their probabilities be $\lambda_i$ in decreasing order. If $\lambda_2\ge\rho>0$ and $\det F>0$, all three are occupied. With $l=\lambda_{\min}(F)$ one has
$$
 |d_i|^2\ge l\rho\qquad (i=1,2,3).
$$
Indeed choose $j\ne i$ with $\lambda_j\ge\rho$ and a unit direction orthogonal to the third score. On that axis the other two score components have weighted sum zero. The projected information is therefore at most $\lambda_i(1+\lambda_i/\lambda_j)|d_i|^2\le |d_i|^2/\rho$. This argument exploits the number of labels even when one of them is arbitrarily rare.

For $0<z\le1$, $Q(z)\ge z^{D+1}$ since $P(z)\ge z^N\ge z$ by Jensen. Also
$$
 B(z)\le 2z Q(z),\qquad A(z)\le B(z)+\delta .
$$
The first follows from $P'(z)\le1$ and $P(z)\ge z$. The second follows from bounding $2A_s$ by $2B_s+2(\sqrt{2A_s}-\sqrt{B_s})^2$. Thus
$$
 \begin{aligned}
 l\rho Q(z)&\le\sum_s z^s E_s |d|^2
 \le 2\sum_s z^s T_s +2\sum_s L_s\\
 &\le 32 z Q(z)+8\delta+2\sum_s L_s
 \le 32 z Q(z)+4\sqrt2\,\Delta .
 \end{aligned}
$$
Here $T_s\le4(A_s+B_s)$ and the final inequality uses (1). For $l\ge1$ take $z=\rho/64$ to obtain
$$
 \Delta\ \ge\ b_\rho=\frac{\rho}{8\sqrt2}\left(\frac{\rho}{64}\right)^{D+1}.
$$
For $l<1$, $\det F\le T_*-1$ by the trace bound. Therefore the physical product is at least
$$
 \frac{\hbar}{\eta}\min\left\{\frac{1}{\sqrt{T_*-1}},\,\frac{2}{T_*-b_\rho}\right\}
 \ >\ \frac{2\hbar}{\eta T_*}.
$$
This is a product obstruction. Small trace deficit by itself need not imply sensitivity on both axes.

**Independent limiting argument.** For a sequence approaching the free product, pass to converging reference populations and label probabilities. By QB1 the limiting signal population is even with positive vacuum mass. At the smallest occupied reference level j in the limit, the sector mass converges to $p_j\pi_0^*>0$, but $B_j,A_j\to0$. For the lowering term only the signal level one could contribute at the limiting minimum and it is absent. Thus $I_j\to0$ and (1) implies $E_j|d|^2\to0$. Some label receives a positive limiting share from this sector after a further subsequence and its score tends to zero. Every vanishing label contributes at most $\sqrt{T_*\lambda_i}$ to the mean score. If two masses had positive limits and the third vanished, the zero-mean identity would force the other positive-mass score to zero as well. The remaining rank-one contribution cannot give the isotropic limit. If all three masses had positive limits, the other two scores would be bounded and collinear in any further limit, again impossible. Hence $\lambda_2,\lambda_3\to0$ and $\lambda_1\to1$.

This costs statistical resolution. On any fixed number M of independent incidents, a record with $\lambda_2+\lambda_3\to0$ has probability at most $M\eta(\lambda_2+\lambda_3)$ of showing either rare label at the origin. This limit concerns observations at the operating point. It makes no uniform Taylor assertion at a fixed nonzero displacement, and imposes no charge cutoff on signal preparation unless specified.
