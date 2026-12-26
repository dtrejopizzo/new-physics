# A lower bound for every grouping of the bright cells

## Record check

13 December 2026. Consulted the [entry](../../README.md), [rules](../../GUIDELINES.md), [brief](../../01-context/RESEARCH-BRIEF.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [routes through 031-23](../../05-meta-and-planning/ROUTES-INDEX.md), [design](DESIGN.md), [031 decision](../phase-031-code-union/FINAL-MEMO.md), [US1–3](../phase-031-code-union/SEVEN.md), [UW2–4](../phase-031-code-union/SIX.md), [UG7](../phase-031-code-union/GEOMETRY.md), [LF1–4](../phase-030-local-readout/FILTER.md) and [NP5](../phase-029-finite-collection/PASSIVE.md). The full signal space reopens 031-23. Project and context searches included qutrit, distinguishability norm, Lipschitz reconstruction, tight frame, diameter and clustering. The null direction of 031-14 is unavailable for a fully informative nine-report law. Instead bound the dispersion of all eight bright inverse columns together.

**CITED.** Searched arXiv, journal and institutional web records for distinguishability norms, sparsification, inverse frames, qutrit tomography, diameter versus covariance, Jung's theorem, sum-of-squares clustering and semidefinite relaxation. [Aubrun and Lancien, p. 2](../../00-references/measurement-equivalence/1309.6003v3.pdf) discuss measurement distinguishability. We include a factor one half in variation. Compare [Lim and McCann, pp. 6–7 Theorems 1.10 and 1.12](../../00-references/packet-converse/2001.11851v1.pdf) on the scalar variance and Jung bounds. [Peng and Wei, §2 around (6)–(11) and §3.2](../../00-references/packet-converse/peng-wei-2005.pdf) use a normalized partition projection and a positive contraction relaxation. A later [clustering application](https://academic.oup.com/imaiai/article/13/3/iaae016/7713562) was screened at indexed excerpt level. See the [versions and locators](../../00-references/packet-converse/) and [phase comparisons](bibliography/). No new hardware is specified. A full forward-citation comparison for the weighted inequalities and any priority assessment remain open.

## QL1 · NUMERICAL · A weak direction even in the ungrouped counts

Use [US1–2](../phase-031-code-union/SEVEN.md), $S=(f,g_T,g_X)$, $G=S^\dagger S$ and right-linear inner products. In the order
$$
 v=(b_T,r_T,t_T,b_X,r_X,t_X,r,t),\qquad c_i=r_i+it_i,\quad c=r+it,
$$
the difference is $H(v)=S D(v) S^\dagger$, with
$$
 D=\begin{pmatrix} a & \bar c_T &\bar c_X\\ c_T & b_T & \bar c\\ c_X & c & b_X\end{pmatrix},
 \qquad a=-b_T-b_X-2\Re(m_X c_X+m_{TX} c),
$$
where $m_{TX}=\langle g_T,g_X\rangle$ and $m_T=0$. All directions occur by scaling about the maximally mixed state. Put $d(v)=\|H(v)\|_1/2=\|H(v)\|_{\rm op}$ as in US2. Use $K=\sup_{v\ne0} d(v)/\mathrm{TV}(Bv)$ for the law with slope matrix B, taking $K=\infty$ for a nontrivial kernel.

Keep **all** 8625 bright cells of the ideal LF4 receiver and only one rejection, including all losses. A cell with aligned computed weight x and two terminal ratios $z_T,z_X$ has cross slopes
$$
 2x(\Re(\bar z_T z_X-m_{TX}),-\Im(\bar z_T z_X-m_{TX})).
$$
Indeed the stored alternative amplitudes are the target amplitude times the respective ratios. Subtracting $m_{TX}$ accounts for the change of a. The [program](checks/converse.py) and [receipt](experiments/converse.txt) give raw TV for the two TX unit coordinate changes of .14892130 and .14702858, accurate to $10^{-8}$. Their rejection slopes are about $-.00544583$ and $-.00127852$. These are coordinate increments. A normalized test of the two relative phases must also account for the Gram matrix.

A stronger trial direction is
$$
 v_*=10^{-6}(10767,2454,-8241,-2171,3370,-38509,10^6,0).
$$
The TV is below .14576690. Evaluating $H(v_*)$ on the normalized $g_T+g_X$ gives a Rayleigh quotient above 1.00358328 using
$$
 S^\dagger(g_T+g_X)=(m_X,1+m_{TX},1+\bar m_{TX})^\top .
$$
Thus **$K>6.8848$** even without merging any bright cells. One physical pair uses the positive and negative parts of $H(v_*)$ each divided by $d(v_*)$. They are density operators with orthogonal supports. No grouping can make their TV reach .14526. Arbitrary spectators and the independent matched reference do not supply a second encoding. The bound concerns the record in the design, with no access to fine distinctions inside rejection.

## QL2 · PROVED · A weighted bound for the inverse columns

Group the bright cells into eight labels by any fixed stochastic rule. The reference count conditional on collection can be averaged into that rule. The ninth report remains rejection. Assume K finite. Then B maps onto the eight-dimensional zero-sum space. Let P be any real linear map from the eight input coordinates to seven Euclidean coordinates satisfying $\|Pv\|_2\le R\,d(v)$. Set
$$
 y_j=P B^{-1}(e_j-e_9),\quad j=1,\ldots,8,\qquad y_9=0 .
$$
The diameter of these points is at most $RK$. Take any distribution on the eight bright labels and let Y be its random point centered at its mean, with covariance C and $s=\operatorname{tr}C$. For an independent copy $Y'$,
$$
 2(RK)^2s\ \ge\ \mathbb E\|Y-Y'\|^4
 =2\mathbb E\|Y\|^4+2s^2+4\operatorname{tr}(C^2)
 \ \ge\ 4s^2+4\operatorname{tr}(C^2).
$$
The first inequality uses the diameter and $\mathbb E\|Y-Y'\|^2=2s$. The identity follows by expansion and centering. For any symmetric J use $\operatorname{tr}((C-sJ)^2)\ge0$. Thus for any diagonal W satisfying
$$
 W^2\preceq (1-\operatorname{tr}(J^2))I+2J,\qquad
 \mathbb E\|WY\|^2\le (RK)^2/2 .
 \tag{1}
$$
Here the first relation is the hypothesis and the second its consequence, also trivial for $s=0$. Taking $J=I/7$ would give the scalar variance bound $s\le7(RK)^2/16$. Instead take J diagonal with .08 on the first five coordinates and .30 on the two TX coordinates. We use W diagonal with .9736 and 1.1781 respectively. This prices dispersion in the two weaker directions more strongly.

## QL3 · PROVED · An assignment-independent bound on retained information

Use computed bright row vectors $a_i^\top$ before grouping. Choose an $8\times7$ real L with $g_i=L^\top a_i$ summing to zero. Write $g_i=U p_i z_i$ for any positive mass U, probabilities $p_i$ and real seven-vectors $z_i$, ignoring zero rows. These are auxiliary weights for an inequality. They need not agree with a packet distribution. For the random cell I with this law, let J' be the bright label assigned by the rule $s_{ij}$. The quantity
$$
 \rho_0=\mathbb E\|\mathbb E(z_I\mid J')\|^2
$$
is bounded for any chosen real $c_i$ by
$$
 \rho_0\le \rho=2\sum_i p_i c_i+
 \sqrt{8\sum_{i,k}p_i p_k\big[(z_i\cdot z_k-c_i-c_k)_+\big]^2}.
 \tag{2}
$$
Indeed draw two independent cells conditionally on the same label. Their joint density relative to independent draws is
$$
 F_{ik}=\sum_{j:\pi_j>0}\frac{s_{ij}s_{kj}}{\pi_j},
 \qquad \pi_j=\sum_i p_i s_{ij}.
$$
It has both marginals p and expected dot product $\rho_0$ under the joint law. As an operator on $L^2(p)$ with integration weights $p_k$, F is a positive contraction of rank at most eight. Its quadratic form is the squared norm of conditional expectation. Hence $\sum p_i p_k F_{ik}^2\le8$. Subtract the two scalar terms using the marginals, discard the negative part by entrywise positivity and apply Cauchy–Schwarz. This includes randomized settings and fractional assignments.

For exact rows the inverse identity $P=\sum_{j\le8}y_j B_j$ yields
$$
 \operatorname{tr}(WPL)=\sum_{i,j} s_{ij}g_i\cdot Wy_j
 = U\,\mathbb E[\mathbb E(z_I\mid J')\cdot WY]
 \le U RK\sqrt{\rho/2}.
 \tag{3}
$$
Centering uses $\sum_i g_i=0$ and (1) uses the induced bright label law. If each computed raw column has TV error below E including the complementary rejection, replacing true rows by computed ones costs at most
$$
 2E\,RK\|W\|_{\rm op}\sum_{i,j}|L_{ij}|
$$
on the right of (3), since $\|y_j\|\le RK$. Only the computed rows must obey the centering identity. This removes a possible sensitivity to a small change in the true rejection direction.

## QL4 · NUMERICAL · No nine-report grouping reaches nine

The result for the ideal instrument is **$K>9.062$**. This is a lower bound for the fixed LF4 data and one rejection. It does not apply to arbitrary nine-outcome measurements on a qutrit. It also does not determine the exact cost of the best grouping.

**Projection.** Use the calculated Gram matrix $\widehat G$ and the coefficient matrix $\widehat D$ with the calculated overlaps. Put $A=\widehat G-I$. Apply
$$
 C_1=\widehat D+(A\widehat D+\widehat D A)/2 .
$$
In zero-based basis indices take the real and imaginary parts of $(C_1)_{10}$, then $((C_1)_{22}-(C_1)_{11})/2$, then the real and imaginary parts of $(C_1)_{20},(C_1)_{21}$ in that order. This defines P. The program checks the explicit formula by a second direct matrix calculation on the columns of L. The Euclidean norm of these seven entries is at most $\|C_1\|_F/\sqrt2$.

We use $R=1.00003$. Indeed $\|G-I\|_{\rm op}<.005$ by US1, so the scalar Taylor remainder gives
$$
 \|G^{1/2}-I-(G-I)/2\|_{\rm op}
 \le .005^2/(8\cdot .995^{3/2})<3.2\cdot10^{-6}.
$$
Replacing both roots in $G^{1/2}D G^{1/2}$ and dropping the quadratic term therefore costs below $.000013\|D\|_F$ in Frobenius norm. Overlap errors below $10^{-9}$ give $\|\widehat G-G\|_{\rm op}\le2\cdot10^{-9}$ and $|\widehat a-a|\le2\cdot10^{-9}(|c_X|+|c|)$, adding below $10^{-8}\|D\|_F$. Now $\|G^{1/2}DG^{1/2}\|_F\le\sqrt2\,d(v)$ by the two signs of the traceless spectrum and $\|D\|_F\le\sqrt2\,d(v)/.995$. These estimates prove the stated R.

**Certificate choices.** The seven columns in the program's integer table T divided by 100 specify the entries
$$
 (r_T,t_T,(b_X-b_T)/2,r_X,t_X,r,t)
$$
of the columns of L. The computed rejection row fixes the remaining common population shift by requiring it to annihilate each column. The sum of its two population slopes is above 1.18. All operations here are rational, and $\sum |L_{ij}|<40$. Consequently the error term in (3) is below $10^{-7}RK$ with $E=10^{-9}$.

For each nonzero $g_i$, take the fraction $r_i$ of its squared length on the last two axes. Use
$$
 \ell_i=1+.18(r_i-.58),\qquad c_i=.225+.105(r_i-.58)
$$
with the latter rounded down in units of $10^{-10}$. The mass $U p_i$ is $\ell_i\|g_i\|$ rounded slightly upward. Precisely, the common integer scale for $g_i$ is the product of $10^{16}$ and the cleared denominator of L in the program. At this scale take the floor of the norm plus one, multiply by $\ell_i$, take the floor and add one. Divide by the scale, sum for U and set $z_i=g_i/(U p_i)$. This is an exact choice of weights. For (2) compute all unordered cell pairs including the diagonal with integer coordinates rounded down on a $10^{-5}$ grid. Each rounded norm is checked below $\sqrt{5/4}$. The dot product error is at most $2\sqrt{5/4}\sqrt7\,10^{-5}+7\cdot10^{-10}<7\cdot10^{-5}$. Add that amount before taking the positive part and round square roots upwards.

**Continuum and output.** Run the reviewed deterministic standard-library calculation from the phase directory.

    python3 -I -S -B -W error checks/converse.py

Use the identical LF1 synthesis vector and [UW3 integration estimates](../phase-031-code-union/SIX.md), with analytic disk radius .018 and per-site quadrature error below $5\cdot10^{-14}$. The open-chain propagated vector errors stay below $2\cdot10^{-12}$ for all three packets. The aligned incident vector can differ from the fixed design vector. The two new cross slopes use the same bilinear estimate as the old ones, now between the alternatives. For any setting the sum over bright cells of absolute errors in the cross matrix elements is below $1.1\cdot10^{-11}$ by telescoping and Cauchy–Schwarz, including the common reference. The ratio rounding is bounded as in LR4. Combining the overlap correction, factor two, $10^{-16}$ row floors and complementary rejection gives TV error below E in every column. QL1's Rayleigh check uses the same overlap quadrature with errors below $10^{-12}$, far within $10^{-9}$ on the quotient by substitution, since the denominator is above 1.99 and all coefficients have modulus at most one.

The [receipt](experiments/converse.txt) gives
$$
 \operatorname{tr}(WPL)>24.04888548,\quad U<4.28584063,\quad
 \rho<.76673533 .
$$
The checked inequality is $K\ge\operatorname{tr}(WPL)/(R(U\sqrt{\rho/2}+10^{-7}))$. The computation uses the unprinted rationals.

**Post-inspection choices.** For QL1, scan 16 TX angles modulo $\pi$ and adjust the other entries by coordinatewise minimization of absolute raw slopes with nominal rejection held zero. Round one trial. For the simultaneous bound, a first numerical iteration used a scalar variance bound with unconditioned scores. In rejection-null coordinates, weights proportional to transformed row lengths and repeated inversion of the weighted second-moment matrix suggested T. This gave estimates around 7.7 for the bound. A sampled comparison with a quadratic moment bound was weaker than clipping the dot products in (2). Varying the final two scales and the scalar offsets on weighted subsets suggested the frozen choices. An isotropic variance estimate with clipping gave about 8.6. The anisotropic second-moment weighting uses the fourth moment in (1) to improve it. Only the full integer check determines the claimed result. There is no statistical assumption on the directions or claim that these choices maximize the bound.

**Calibration.** Follow [UG7](../phase-031-code-union/GEOMETRY.md) and the [031 error comparison](../phase-031-code-union/ROBUST.md). A uniform change at most $.0005$ in TV on all incident states increases the gain in any normalized difference by at most .001 by Jordan decomposition. Thus even the most favorable such calibration still has $K'>9.062/(1+.001\cdot9.062)>8.98$.

For the worst calibration in this aggregate class, take a normalized minimizing difference, which exists by compactness. If its output variation is $s>0$, another POVM measures the support of the positive Jordan part and on success produces the normalized negative output difference, otherwise its normalized positive counterpart. This reverses the output difference with unit variation. Mix this law into the original with probability $a=\min(.0005,s/(1+s))$. The variation becomes $(1-a)s-a$. The all-input TV change is at most a. Thus a calibration in the class has $K'>9.107$, using $s<1/9.062$ and allowing infinity, including an original zero gain. This adversary may alter Q and uses the aggregate allowance, unlike a reassignment only of bright cells. The nominal bound keeps Q exactly. For an independent $4/5$ retention with common replacement after monitoring, every inverse cost above is multiplied by $5/4$.
