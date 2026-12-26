# What averaging the high-level population permits

## Record check

12 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [brief](../../01-context/RESEARCH-BRIEF.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [goal](../../05-meta-and-planning/05-GOAL.md), [routes through 026-22](../../05-meta-and-planning/ROUTES-INDEX.md), [claims](../../05-meta-and-planning/CLAIMS.md), [design](DESIGN.md), [ZE3–ZE5](../../02-foundations/INTERNAL-RECORDS.md) and [the previous decision](../phase-026-shared-standard/FINAL-MEMO.md). Record and context searches included dimension witnesses, almost qudits, guessing, reference charges, shared flags and leakage. Routes 026-20 and 026-22 motivate a quantitative restriction on the joint transmitted system. The asymmetric families, support bounds, endpoint analysis and numerical budgets were selected after the design.

**CITED.** Targeted arXiv and journal searches included almost-qudit communication, average versus peak energy, quantum reference frames, minimum-error discrimination of linearly independent states and rank-one measurements. Compare [Pauwels et al., v2, pp. 1–2](https://arxiv.org/pdf/2208.07887v2), [Pauwels, Pironio and Tavakoli, v3, pp. 3–5, especially (8)](https://arxiv.org/pdf/2405.07231v3#page=5) and [Singal and Ghosh, v1, p. 5](https://arxiv.org/pdf/1402.4553v1#page=5). These cover the almost-dimension hypothesis, shared randomness, a guessing bound and projectivity of a minimum-error measurement. Here the same input must serve both coherent and charge-resolving branches. The comparison below uses that constraint. See the [phase bibliography](bibliography/) for broader comparisons. Selective passage checks, no hardware or priority claim.

## YA1 · PROVED · The three sectors and the calibration distinction

Use a carrier $\mathbb C^2\oplus\mathbb C e$ with charges zero and one, respectively. The two low states may describe a degenerate spin. The high state has **multiplicity one**. Assume arbitrary source control at the cut, including a phase aligned to the receiver's independent standard $(|0\rangle+|1\rangle)/\sqrt2$ of mean charge $1/2$ and maximum one. The signal preparation phase is supplied separately. The receiver has only invariant operations, label-independent neutral ancillas and possible shared classical randomness independent of the three uniform labels. No prior entanglement or other memory crosses the cut. The score $P$ is correct guessing at unit retention. Every value becomes $1/3+\eta(P-1/3)$ under independent retention $\eta$, including $4/5$.

For now condition on a shared seed. Let $p_i$ be the high populations and $t=\sum_i p_i$. It suffices to use pure codewords
$$
 \psi_i=\sqrt{1-p_i}\,g_i+\sqrt{p_i}\,e,\qquad \|g_i\|=1,\quad g_i\perp e .
$$
Indeed each state at fixed population is in the convex hull of pure states with that population. Any support of rank at least two admits a nonzero Hermitian perturbation preserving trace and that expectation, and perturbing in either direction to rank loss gives the decomposition by iteration. Phases are in $g_i$. Mixed preparations cannot improve a linear score at a fixed measurement.

Total charges zero, one and two give respectively the low component alone, a copy of the entire code, and the high component alone, each with amplitude factor $1/\sqrt2$. Invariant POVMs act independently on these blocks. Hence
$$
 6P=\sum_i (1-p_i) w_i+\sum_i|\langle f_i,\psi_i\rangle|^2+\max_i p_i,\qquad
 w_i=\langle g_i,G_i g_i\rangle,                                      \tag{1}
$$
at optimal measurement. The $G_i$ are a spin POVM. The middle block uses an orthonormal basis $f_i$ on the three-dimensional code. To see sufficiency for independent codewords, the minimum-trace Hermitian dual majorizing all three projectors is positive definite. Strict feasibility gives equality to the POVM maximum. Complementarity puts each effect in the kernel of the dual minus the corresponding projector, of dimension at most one. Three such effects summing to identity form a projective measurement. Approximation by independent triples, compactness of the bases and continuity of optimal scores give sufficiency even for dependent codewords. Approximation is used only for this measurement fact. The sectors all report the same three possible guesses.

Write $P_*(p)$ for the best value at **mean** leakage $p=\mathbb E t/3$. It is the upper boundary of the convex hull of the one-seed pairs $(t/3,P)$ from (1). The set is compact. Two seeds suffice on the upper boundary by taking the endpoints of a supporting segment. This gives an exact finite optimization even when the following analytic bounds leave a gap. A calibration allowing at most p takes the running maximum. The conclusions below for $p\le1/3$ also hold with that cap, since mixing with the perfect orthogonal code at $1/3$ can only help. For larger caps perfection remains feasible.

Distinguish $p_i=p$ **within every seed** from equality observed only after averaging. Apply a shared random cyclic permutation to any code and undo it on the guess. This preserves success and makes every label's observed leakage exactly the original mean. A test of the three averaged populations therefore faces $P_*(p)$ too. A receiver without the shared permutation may perform worse.

## YA2 · PROVED · A one-parameter upper bound

Write $q_i=|\langle e,f_i\rangle|^2$, so $\sum q_i=1$. Define
$$
 F(u,q)=(\sqrt{(1-u)(1-q)}+\sqrt{uq})^2,\qquad
 L_c(q)=\frac{1-c+\sqrt{(1+c)^2-4cq}}2 .
$$
The middle terms of (1) are bounded by $F(p_i,q_i)$ by projection onto the two charge spaces. Moreover $F(u,q)-cu\le L_c(q)$ by the larger eigenvalue of the projector on $(\sqrt{1-q},\sqrt q)$ minus $\operatorname{diag}(0,c)$. The eigenvector can have nonnegative entries, so this scalar bound is sharp.

Order the populations with $p_1$ largest. Since $0\le w_i\le1$ and $\sum w_i\le\sum\operatorname{tr}G_i=2$, the first sum of (1) is at most $2-p_2-p_3$. The two outer sectors together are bounded by $2+2p_1-t$. For every $\lambda\ge1+\sqrt2$ it follows that
$$
 \boxed{6P_*(p)\le 2+3(\lambda-1)p+
 L_{\lambda-2}(q)+2L_\lambda((1-q)/2),\qquad
 q=\frac{\lambda^3-2\lambda^2+2\lambda-2}{\lambda(\lambda-2)(3\lambda-2)}.}       \tag{2}
$$
Indeed the coefficient subtracted from $F$ is $\lambda-2$ on label one and $\lambda$ on the others. For fixed $q_1=q$, concavity of $L_\lambda$ makes the other two equal at the upper bound. The remaining function is concave with derivative
$$
 -\frac{\lambda-2}{\sqrt{(\lambda-1)^2-4(\lambda-2)q}}
 +\frac{\lambda}{\sqrt{1+\lambda^2+2\lambda q}} .
$$
It starts positive and ends nonpositive, allowing a one-sided infinite derivative. Equating terms gives (2), including $q=1$ at the threshold. The bound is affine in the leakage, so it applies upon averaging seeds, even those with $t>1$. The spin-only and middle-sector relaxations can favor different codes. No claim of simultaneous saturation is needed.

## YA3 · PROVED · Explicit violations of the equal-population bound

When every $p_i=p$ in a single code the outer score in (1) is at most $2-p$. Concavity in q gives a middle score at most $3F(p,1/3)$. Both hold with equality by choosing a Fourier basis for $f_i$ with positive high components, its normalized projections $g_i$ on the spin, and $G_i=2|g_i\rangle\langle g_i|/3$. Thus
$$
 P_{\rm eq}(p)=\frac{2-p+\sqrt{2p(1-p)}}3 .
$$
It is concave and covers mixtures of codes with equal populations within each seed. Keep these directions and measurements, guess one on the high-only sector, and use populations $(p+2a,p-a,p-a)$. For any $0<p<1$ and small positive a the change in $6P$ is $2a+O(a^2)>0$. Indeed the low term is constant, the first derivatives cancel in the middle and the high-only term increases by $2a$. This also demonstrates why symmetry of the observed rates cannot justify a symmetric optimizer.

**Binary pair.** For $0\le t=3p\le1$, send one spin direction alone and two states in the plane of the other spin direction and e, with real coordinates $(\cos\alpha,\sin\alpha)$ and $(\cos\beta,-\sin\beta)$. Take $0\le\beta\le\alpha$ and $\alpha+\beta\le\pi/2$ with $\sin^2\alpha+\sin^2\beta=t$. On the plane, diagonalize the difference of the projectors in the middle sector. Its nonzero eigenvalues are $\pm\sin(\alpha+\beta)$ when distinct. Equation (1) gives
$$
 6P=4+\sin(\alpha+\beta)(1+\sin(\alpha-\beta)).
$$
Let $d=\sin(\alpha-\beta)$. For interior t, $0\le d\le\sqrt t$ and $\cos(\alpha+\beta)=(1-t)/\sqrt{1-d^2}$. The square of the excess over four is $(1+d)^2-(1-t)^2(1+d)/(1-d)$. Its derivative has the sign of $(1-d)^2(1+d)-(1-t)^2$, a polynomial strictly decreasing through zero on the chosen range. At its unique root $\sin(\alpha+\beta)=\sqrt d$. Thus this family achieves $6P=4+(1+d)\sqrt d$, with endpoints by continuity.

**Reflected pair.** Let $g,h$ be orthonormal spin directions. Choose $u+2v=t$, $0\le v\le u\le1$, $q,w,z\in[0,1]$, $y=\sqrt{1-w^2}$. Send
$$
 \sqrt{1-u}\,g+\sqrt u\,e,\qquad
 \sqrt{1-v}(-w g\pm y h)+\sqrt v\,e .
$$
Measure the middle sector in the basis $\sqrt{1-q}\,g+\sqrt q\,e$ and $(-\sqrt q\,g\pm h+\sqrt{1-q}\,e)/\sqrt2$. Use spin effects formed by the outer products of $\sqrt{1-z^2}\,g$ and $(-zg\pm h)/\sqrt2$. These sum to identity. Direct substitution gives
$$
 6P=F(u,q)+[\sqrt{1-v}(\sqrt q\,w+y)+\sqrt{v(1-q)}]^2
 +(1-u)(1-z^2)+(1-v)(zw+y)^2+u .                         \tag{3}
$$
At $z=1$ the first message never receives the low-only guess, even though its low component may be nonzero.

## YA4 · PROVED · Sharp endpoint costs with shared randomness

The two limits under the mean calibration are
$$
 \begin{aligned}
 P_*(p)&=P_{\rm eq}(p)+\frac{3}{8\sqrt2}\,p^{3/2}+o(p^{3/2})&& (p\downarrow0),\\
 6P_*(p)&=6-\sqrt2(1-3p)+O((1-3p)^2)&& (p\uparrow1/3).
 \end{aligned}                                                   \tag{4}
$$
For the second, (2) at $\lambda=1+\sqrt2$ gives the tangent upper bound exactly. In the binary pair $1-d=(1-t)/\sqrt{1+d}=(1-t)/\sqrt2+O((1-t)^2)$, proving the match.

For the first, initially omit shared randomness and take an optimal pure triple at exact p. Write $\epsilon=\sqrt p$, $p_i=\epsilon^2 x_i^2$ with $x_i\ge0$, $\sum x_i^2=3$, $x_1$ maximal. Put $R(q)=\sqrt{q(1-q)}$, $r=R(1/3)=\sqrt2/3$, and let $\mathbf1$ denote the all-ones triple. Define
$$
 \Delta_0=2-\sum_i w_i,\qquad
 \Delta_1=\sum_i(F(p_i,q_i)-|\langle f_i,\psi_i\rangle|^2).
$$
Both are nonnegative. Expanding only the square root of $1-p_i$ in (1) gives uniformly
$$
 6P=4-\Delta_0-\Delta_1+2\epsilon\sum_i x_i R(q_i)
 +\epsilon^2\sum_i x_i^2(2q_i-1+\delta_{i1}-w_i)
 -\epsilon^3\sum_i x_i^3 R(q_i)+O(\epsilon^5).
$$
The deficit $3r-\sum x_i R(q_i)$ bounds below a positive constant times
$D^2=\|x-\mathbf1\|^2+\|q-\mathbf1/3\|^2$. Indeed twice r times that deficit equals
$\|r x-R(q)\|^2+\|q-\mathbf1/3\|^2$, using the componentwise R. Also $|R(s)-r|\le |s-1/3|/r$ on the unit interval by subtracting squares. The second-order coefficient is $-2+\Delta_0+O(D)$ by replacing each $x_i^2$ by one. Comparison with the feasible equal code implies
$$
 \Delta_0(1-\epsilon^2)+\Delta_1+c\epsilon D^2
 \le O(\epsilon^2 D+\epsilon^3)
$$
for some $c>0$. Thus $D=O(\epsilon)$ and $\Delta_j=O(\epsilon^3)$.

In particular $w_i\to2/3$. To check this take any converging subsequence of the measurements and spin vectors. Vanishing $\Delta_1$ forces the spin rays to be the projections of the basis vectors, of squared projected norm $2/3$. Vanishing $\Delta_0$ forces each limiting effect onto the corresponding ray. Those three ray projectors are linearly independent because their squared pairwise overlaps are $1/4$, by orthogonality of the original basis. Their unique resolution of identity has weights $2/3$.

Now write $x=\mathbf1+\epsilon h$, $q=\mathbf1/3+\epsilon k$ with bounded triples h and k. Then $\sum h_i=-\epsilon\|h\|^2/2$, $\sum k_i=0$. Taylor expansion around $1/3$, dropping the nonpositive deficits, bounds $6(P-P_{\rm eq})/\epsilon^3$ above by
$$
 -r\|h\|^2+2R' h\cdot k+R''\|k\|^2+2h_1+o(1),
 \qquad R'=1/(6r),\quad R''=-1/(4r^3).
$$
In the limit both triples have zero sum. Maximizing in k gives $k=4h/27$, leaving $-c_0\|h\|^2+2h_1$ with $c_0=8r/9$. The maximum is $2/(3c_0)$ at $h=(e_1-\mathbf1/3)/c_0$, where $e_1$ is the first real coordinate vector. To attain it take these h and k, renormalize $\mathbf1+\epsilon h$ to length $\sqrt3$ and take a basis with high row $\sqrt{q_i}$. Use its normalized spin projections for $g_i$ and unnormalized projected outer products for $G_i$. Both deficits vanish and the expansion holds with equality to leading order.

Finally for any $a>3/(8\sqrt2)$ the function $P_{\rm eq}(p)+a p^{3/2}$ dominates the one-seed optimum on a sufficiently small interval from zero and is concave there. Its tangent at small positive p also dominates every one-seed value outside that interval, since the slope tends to positive infinity and scores are at most one. Averaging the tangent bound over all seeds and letting a decrease proves (4).

## YA5 · NUMERICAL · Size of the remaining interval

The reviewed [script](checks/asymmetry.py) uses no file input or external packages. Run from this directory with

    python3 -I -S -B -W error checks/asymmetry.py

Its [receipt](experiments/asymmetry.txt) rounds upper endpoints up and achievable bounds down at nine decimal places. It evaluates (2) at one rational price per row, bisects the binary-pair cubic 100 times and checks (3) at the listed rational inputs in the script. The inputs were chosen after exploratory coordinate searches over $u,q,w$ with z maximizing the spin quadratic, and scalar comparisons of prices. The search supplies no certificate. Only substitution of the frozen decimals is needed. Every radical uses integer square roots on a $10^{-30}$ grid with the indicated direction of rounding.

| Mean p | Equal ceiling | Achievable with unequal populations | Mean ceiling |
|---:|---:|---:|---:|
| .001 | .681232998 | .681242256 | .681269600 |
| .01 | .710237491 | .710636186 | .711583611 |
| .03 | .737082254 | .741599612 | .744585072 |
| .10 | .774754690 | .817390896 | .818678587 |
| .20 | .788561809 | .901454629 | .901745517 |
| .30 | .782691357 | .976211887 | .976225897 |

The binary pair loses to the equal code at .001 and .01. The reflected pair improves on the equal code in all nine checked rows but loses to the binary pair at .03 and .05. The remaining width is below .003 in every checked row. These intervals are for the single high state and balanced independent readout standard. They do not bound an unobserved degenerate leakage space, establish an exact optimizer in the interior, or identify a constituent. To check the stated ordering before rounding, the exact binary root satisfies $d+d^2-d^3=3p(2-3p)$ and hence $d\ge3p(2-3p)/2>.002$ on these rows. Its lower bracket remains above .002 after bisection. The square-root error is below $2^{-100}/\sqrt{.002}+10^{-30}$. All radicals in (3) use direct rational radicands. Summands before squaring have magnitude at most three and error at most $6\cdot10^{-30}$ by the product rule on factors in the unit interval. The resulting error in either score is below $10^{-27}$ before directed decimal display. This is much smaller than the displayed separations.
