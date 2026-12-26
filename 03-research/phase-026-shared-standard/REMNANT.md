# When the preparation clock is exhausted, lost or retained

## Record check

12 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [brief](../../01-context/RESEARCH-BRIEF.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [goal](../../05-meta-and-planning/05-GOAL.md), [claims](../../05-meta-and-planning/CLAIMS.md), [routes through 025-21](../../05-meta-and-planning/ROUTES-INDEX.md), [design](DESIGN.md), [QT1](../phase-023-reference-limits/TAGGED.md), [DA1](../phase-024-delayed-axis/DECISION.md), [DB1–DB2](../phase-024-delayed-axis/PARITY.md), [WA1](../phase-025-coherent-record/MEMORY.md), [WC1](../phase-025-coherent-record/CHARGED.md) and [WN1–WN5](../phase-025-coherent-record/NO-TOKEN.md). Record and context searches included remnant, coherence transfer, reference consumption, phase noise and total excitation. Route 025-15 reopens because the clock must now fund preparation. The alternative marginal, additional clock populations, noise and loss controls were chosen after reading the design. The results below apply to this changed marginal.

**CITED.** Supplementary arXiv and journal screening concerned modes of asymmetry, energy-conserving coherence transfer, reference degradation, covariant discrimination and no-broadcasting. [Marvian and Spekkens, v2, pp. 5–6, (2.8) and Proposition 1](https://arxiv.org/pdf/1312.0680v2#page=5) give the mode constraint for covariant maps. [Gour and Spekkens, v2, p. 5, Theorem 3](https://arxiv.org/pdf/0711.0043v2#page=5) discuss pure-state transformations under invariant operations. [Lostaglio and Müller, v2, p. 3, Theorem 1](https://arxiv.org/pdf/1812.08214v2#page=3) exclude broadcasting coherence with finite-dimensional systems. Here every preparation preserves total number with only neutral auxiliaries. It may consume the clock completely. The test fixes a mixed signal and permits a correlated oscillator remnant. See the [phase review](bibliography/) for wider comparisons. Selective passage checks only, with no priority or hardware claim.

## ZR1 · PROVED · Feasibility and forced allocation

Use the [design](DESIGN.md) with the alternative [WN3](../phase-025-coherent-record/NO-TOKEN.md) signal marginal
$$
 \rho_*=(|e\rangle\langle e|+|1\rangle\langle1|)/2,\qquad
 |e\rangle=(|0\rangle+|2\rangle)/\sqrt2 .
$$
There is one incoming clock with density matrix $R$ on levels zero through three and populations $p_n$. Its possible purification and any record of its noise are inaccessible. The oscillator starts in vacuum. The only charged output of preparation apart from the signal is this same nondegenerate clock. The loss control traces it out after preparation, allowing any permitted information transfer beforehand. The retention control allows its full use. Neutral classical flags may guide readout in both controls. The additional quantum memory is a neutral qubit. No preparation or detector labels reach the decoder beyond the common sign reports. Independent erasure has retention $\eta$.

Purify the clock mathematically as $\sum_n\sqrt{p_n}|n\rangle |g_n\rangle$, with unit vectors on populated levels. The weighted vector is zero on an unpopulated level and $g_n$ there may be arbitrary. Thus $R_{nk}=\sqrt{p_np_k}\langle g_k,g_n\rangle$, linear on the right. Set $\gamma_{nk}=|\langle g_k,g_n\rangle|$ on populated pairs and zero otherwise. Dilate the entire preparation, including its private randomness and flags, into a block isometry. In charge n it sends the single occupied input basis vector to
$$
 \sum_{j=0}^n |n-j,j\rangle |v_{n,j}\rangle,\qquad
 \sum_j\|v_{n,j}\|^2=1 ,
$$
where $j$ is the residual charge and the vectors are neutral. Distinct n have orthogonal outputs. The inaccessible $g_n$ remain untouched. This includes flagged probabilistic strategies because their branches enter the vectors with their amplitudes. No branch is deleted.

Support of $\rho_*$ forces the full purified output to have only signal indices zero, one and two, with equal coefficients on zero and two. In particular for each $j=0,1$,
$$
 \sqrt{p_j}\, v_{j,j}\otimes g_j
 =\sqrt{p_{j+2}}\,v_{j+2,j}\otimes g_{j+2}.
$$
The even coefficient is zero at larger j. Let $E_j,O_j$ be the squared norms on $|e,j\rangle, |1,j\rangle$, respectively. Charge probabilities are unchanged. Consequently
$$
 E_0=2p_0,\qquad E_1=\tfrac12-2p_0,\qquad
 O_0=p_1-E_1/2,\qquad O_1=p_2-E_0/2,\qquad O_2=p_3-E_1/2 .
 \tag{1}
$$
These sum to $1/2$ in each parity. **Feasibility is equivalent to nonnegativity of (1) and $\gamma_{j,j+2}=1$ whenever $E_j>0$.** Necessity follows from equality of the simple tensors. For sufficiency assign the specified norms, adjusting phases in the two equal terms. Map the even and odd components to orthogonal neutral vectors, giving zero marginal cross term. The squared norms in each input charge sector sum to $p_n$ exactly, so division by $\sqrt{p_n}$ gives the required isometry there. Extend arbitrarily on unused sectors. The neutral vectors may be measured or discarded. Thus feasibility itself needs no retained quantum memory.

The signal costs one mean excitation. At clock mean one, the nonnegative residual number must vanish even branchwise. This forces $p=(1/4,1/2,1/4,0)$. At the uniform clock of mean $3/2$, (1) instead forces $E_0=1/2$, $O_0=O_2=1/4$ with all other weights zero. It is impossible here to allocate the charged remnant independently of the prepared signal.

## ZR2 · PROVED · Exact price of losing the remnant

Use [QT1](../phase-023-reference-limits/TAGGED.md) units and domains for the driven line, $h>0$, $t=h^2/2$, displacements $\pm\sqrt t,\pm i\sqrt t$ with equal probabilities. The axis arrives after reporting. Work with $K=(P_{\rm succ}-1/2)/\eta$. At output signal number m write the three real translation amplitudes as in [WN2](../phase-025-coherent-record/NO-TOKEN.md),
$$
 a_m=e^{-t/2}t^{m/2}/\sqrt{m!},\quad b_m=a_m(m-t)/\sqrt t,\quad
 c_m=a_m((m-t)^2-m)/(\sqrt2\,t).
$$
Use zeros at negative indices. Set $A_m=(a_m+c_m)/\sqrt2$, $C_m=(a_m-c_m)/\sqrt2$, $L_m=\sqrt{A_m^2+C_m^2}$. All operators in the score use finite unitary shifts and bounded effects. At $h=0$ every score is chance.

For any feasible clock in ZR1 the best quantum gain with either two or four reports and best classical gain with four are
$$
 \begin{split}
 M&=2\sum_{j=0}^1\gamma_{j,j+1}\sqrt{E_jO_j}\le1,\\
 K_{\rm q,lost}&=\frac M4\sum_m |b_m|L_m,\qquad
 K_{\rm cl,lost}=\frac M4
 \sqrt{\left(\sum_m|b_m A_m|\right)^2+\left(\sum_m|b_m C_m|\right)^2}.
 \end{split}                                                     \tag{2}
$$
The factor M multiplies the two gains in WN3. In particular the pure exhausted clock exactly funds that example without any additional source phase. The pure uniform clock with inaccessible remnant gives $M=1/\sqrt2$.

To prove (2), reveal j as a classical tag. This only helps, and is achievable by copying the remnant number to a neutral pointer before losing it. At fixed j the even and odd arms have coefficients $\sqrt{E_j},\sqrt{O_j}$ with inaccessible vectors $g_j,g_{j+1}$ up to phases. The two sign differences after counting depend only on cross terms between the arms, hence carry the common attenuation $\gamma_{j,j+1}$. An absent arm gives zero. For the quantum bound grant access to all neutral preparation environments except the original clock purification. Even and odd neutral vectors need not be orthogonal in this j. One may upper bound them by orthogonal tags as follows. For a given final count and sign-pair decision $d=(d_Q,d_P)$, the payoff operator has form
$$
 H_d=z_d|u\rangle\langle v|+\bar z_d|v\rangle\langle u|,\qquad
 z_d=\tfrac12\sqrt{E_jO_j}\,\gamma_{j,j+1} b_m(d_Q A_m+i d_P C_m)
$$
on unit vectors $u,v$ with phases absorbed. These are the weighted half differences of [DA1](../phase-024-delayed-axis/DECISION.md). The block gain is half the sum of their pairings with the POVM. Since $|z_d|$ is fixed, Cauchy–Schwarz on $\sum_d|\langle v,F_du\rangle|\le1$ for effects summing to identity gives the bound $|z_d|$. Orthogonal tags attain it by the opposite-pair spectral measurement with the same two reports throughout.

For the classical bound refine by measuring every discarded neutral environment in a basis consistent with the original flags. In each branch the even and odd amplitudes have a relative phase $\phi$. After taking the four best decisions the block gain is the product of their magnitudes times
$$
 \tfrac12\gamma_{j,j+1}|b_m|
 (|A_m\cos\phi|+|C_m\sin\phi|).
$$
The phase is fixed across m. Maximize after summing over m, then use Cauchy–Schwarz over branches to bound the sum of amplitude products by $\sqrt{E_jO_j}$. Two equiprobable opposite phases $\phi,\phi+\pi$ with identical magnitudes attain this, canceling the signal cross term. Implement them by reading the two neutral tags of ZR1 in an equal-amplitude basis with the required phase. The final inequality for M follows from Cauchy–Schwarz. These constructions also show that a dephased clock can make the prescribed marginal infeasible. Suppressing only odd charge differences preserves feasibility but makes (2) zero.

## ZR3 · PROVED · Retained oscillator and the neutral qubit

In the retention control restrict now to
$$
 p=(1/4,Y,1/4,Z),\qquad Y+Z=1/2,\qquad 0\le Z\le1/4 .
$$
The mean is $1+2Z$. This includes the two clocks just compared. Allow any noise compatible with ZR1, hence $|R_{02}|=1/4$. Write $X=1/2$ and suppress m on $A,C,L$. Define
$$
 d=\gamma_{01} b_m,\qquad f=\gamma_{03} b_{m-2},\qquad
 D=d^2Y+f^2 Z .
$$
The best quantum gains for two and four reports are the sums over final total charge m of
$$
 q_{2,m}=\tfrac12\sqrt X\, L\sqrt D,\qquad
 q_{4,m}=\tfrac12\sqrt X\,\sqrt{L^2 D+4|ACdf|\sqrt{YZ}} .
 \tag{3}
$$
In particular the four-report gain strictly exceeds the binary one when both attenuated odd arms have positive weight, since at all sufficiently large m every factor is nonzero.

In fact (1) leaves only $|e,0\rangle, |1,0\rangle, |1,2\rangle$, with masses $X,Y,Z$. Grant the analyzer all neutral preparation environments except the clock purification. The first and second neutral tags are orthogonal if $\gamma_{01}>0$ by the fixed signal marginal, since they are the only two terms sharing a remnant number. Otherwise the second term contributes no sign contrast. The third tag lies at a distinct remnant charge. Only the even-odd terms contribute to sign differences in a total sector, since reversing the shift multiplies each entry by the parity of its input total charge up to an overall phase. The odd-odd term can depend on $R_{13}$ but drops out. Absorb overlap phases into the tags. For the purpose of sign **differences** the four resulting vectors in that sector may be written
$$
 (A\sqrt X,\ \pm d\sqrt Y,\ \pm f\sqrt Z),\qquad
 (C\sqrt X,\ \mp i d\sqrt Y,\ \pm i f\sqrt Z).
$$
Indeed the kick contributes $i^{m-1}$ and $i^{m-3}$ on the two odd arms. Treating the phases as equal would miss the second term in (3). These effective vectors need not reproduce the sign-independent probabilities of a noisy clock. The active basis is orthogonal as just shown. The same differences are realized with one neutral qubit by assigning one tag to the even arm and the other to both odd arms.

The weighted half differences have off-diagonal rows $\sqrt X A(d\sqrt Y,f\sqrt Z)/2$ and $i\sqrt X C(d\sqrt Y,-f\sqrt Z)/2$. Each opposite-pair binary test gives the norm of the corresponding signed sum of rows. Adjacent answers cannot improve this by DA1. Exchanging the two block spaces and applying [DB2, (4)](../phase-024-delayed-axis/PARITY.md) proves (3). The real overlap vanishes, so equal weights on both diagonals attain the four-report optimum via the polar construction of DB1. Complete unused subspaces arbitrarily. This saturates the granted-environment bound with no hidden quantum system. The common reports permit a direct sum over sectors.

## ZR4 · PROVED · Exact classical optimum with an entangled remnant

Use the ZR3 clocks. The best classical four-report gain with access to the entire charged oscillator is
$$
 \boxed{\displaystyle
 K_{\rm cl,kept}=\max_{0\le s\le1}\sum_m
 \frac12\max_{\ell}
 \left[ |d|\sqrt{sY\ell_1}+|d|\sqrt{(1-s)Y\ell_2}
                  +|f|\sqrt{Z\ell_3}\right] .}                   \tag{4}
$$
The sector variables are nonnegative and satisfy
$$
 \ell_1+\ell_2+\ell_3=XL^2,\qquad
 \ell_1\le X A^2,\qquad \ell_2\le X C^2 .
$$
The scalar s allocates one phase across all sectors. A single pair of equiprobable preparation tags suffices. The remnant can be entangled with the signal in each branch.

**Derivation.** Refine a classical strategy by resolving its discarded neutral environments, as in ZR2. Each subnormalized branch has amplitudes $x,y,z$ on the three arms in ZR3 with inaccessible clock tags still present. Across branches the squared magnitudes sum to $X,Y,Z$ respectively. Take $x,z$ real nonnegative using the global phase and a readout phase in remnant charge two, absorbing known overlap phases into $y,z$. Set $U=(\Re y)^2$, $V=(\Im y)^2$. In the ordered remnant basis zero, two the two half differences are
$$
 D_Q=x A\begin{pmatrix}2d\Re y&fz\\fz&0\end{pmatrix},\qquad
 D_P=x C\begin{pmatrix}2d\Im y&-ifz\\ifz&0\end{pmatrix}.
$$
Use a zero padding when $m<2$. A report $h=(h_Q,h_P)\in\{-1,1\}^2$ gives the payoff $(h_Q D_Q+h_P D_P)/2$. Let $\pi_h$ be the first diagonal of the report effect. These probabilities have arbitrary sign means $u,v\in[-1,1]$, implemented for example by the product law. The upper off-diagonals $w_h$ satisfy $\sum w_h=0$ and $\sum |w_h|^2/\pi_h\le1$, with zero entries on null probabilities. Conversely fill the other diagonal with these minimal values and distribute the slack.

For fixed probabilities, maximize the off-diagonal contribution by Cauchy–Schwarz after subtracting the mean of $A h_Q-iC h_P$. Use $w_h$ proportional to $\pi_h$ times this centered variable, adjusting the sign of $f$, or zero at zero variance. Its squared deviation is $A^2(1-u^2)+C^2(1-v^2)$, independent of any correlation of the signs. Choose the signs of the two means to maximize the diagonal contribution. The gain in this branch is therefore half the maximum of
$$
 x\left[ |d|(|A u|\sqrt U+|C v|\sqrt V)
       +|f|z\sqrt{L^2-A^2u^2-C^2v^2}\right].
$$
Put $\ell_1=x^2A^2u^2,\ \ell_2=x^2 C^2v^2$ and take the remainder as $\ell_3$. The constraints in (4) hold with $x^2$ replacing X. Every such allocation is attained, including zero coordinates.

The constraints add over branches. For each square-root product Cauchy–Schwarz bounds the summed value by using the summed variables. The same proof works with integrals of flag densities. This gives (4) with $sY=\sum U$ and $(1-s)Y=\sum V$. Conversely take $x=\sqrt X$, $z=\sqrt Z$ and $y=\sqrt Y(\sqrt s+i\sqrt{1-s})$ with either sign equiprobably, undoing the chosen phase conventions. These amplitudes in each normalized branch have exactly the allowed charge probabilities. A neutral random bit and sector isometries realize them. The opposite signs cancel the only unwanted signal coherence. The readout just constructed can depend on this bit. Thus no larger classical ensemble, hidden success branch or alternative correlation with the oscillator can improve (4).

**Consequences.** The objective before maximizing s is concave in s by joint concavity of the geometric mean and convex combination of feasible allocations. Cauchy–Schwarz bounds each sector by $q_{2,m}$, with unconstrained allocation proportional to $(d^2sY,d^2(1-s)Y,f^2Z)$ when $D>0$. If this violates one cap, saturate that cap and distribute the remainder proportionally between the other entries. This follows by holding the offending coordinate fixed and applying Cauchy–Schwarz to the rest. The resulting scalar maximum increases up to its unconstrained point. At the cap the other cap is automatic. If the other weights vanish any feasible completion works. The sums converge uniformly in s by the summability of (3), from the squared column norms and arithmetic-geometric mean. Thus the maxima exist.

For $0<t<1$ and $\gamma_{01}>0$, the first two sectors alone force a strict loss against the binary quantum optimum. They have $f=0$ and $d\ne0$. Equality would require $s=A_m^2/L_m^2$ in both. The ratios lie on opposite sides of $1/2$ because $c_0>0$ and $c_1<0$. For every $h>0$ the quantum four-report optimum strictly exceeds (4) exactly when $\gamma_{01}>0$. If both odd arms contribute, (3) already proves strictness. If $f$ vanishes identically or $Z=0$, (2) applies and WN3 gives strictness. If $\gamma_{01}=0$, simply put all weight on $\ell_3$ for equality.

For example a uniform noisy clock can have $g_0=g_2=g_3$ and $g_1$ perpendicular to them. The marginal is feasible, the lost-remnant test is blind and access to the remnant gives both rivals the same strictly positive gain. Conversely an unobserved random input rotation by zero or $\pi$ preserves the required charge-two coherence and multiplies all gains of the pure clocks by the absolute difference of the two rotation probabilities. A continuous random phase with $|\mathbb E e^{2i\phi}|<1$ destroys exact feasibility for these populations. The noise control requires specifying what information about the random phase is accessible.

## ZR5 · NUMERICAL · Balanced shifts with a uniform clock

Run the reviewed, self-contained [calculation](checks/remnant.py) from this directory with

    python3 -I -S -B -W error checks/remnant.py

The [receipt](experiments/remnant.txt) gives outward enclosures. Entries below are rounded incident probabilities at $\eta=4/5$. The retained and lost rows start with the **same pure uniform clock**. The exhausted control uses the pure mean-one clock forced by ZR1, with positive amplitudes. A smaller mean without the specified distribution would not specify a preparation.

| Step | Clock | Quantum, two reports | Quantum, four reports | Classical, four reports |
|---|---|---:|---:|---:|
| 1/25 | Retained | 0.52474125 | 0.52746972 | 0.52425050 |
| 1/25 | Lost | 0.51655989 | 0.51655989 | 0.51580172 |
| 1/25 | Exhausted | 0.52341923 | 0.52341923 | 0.52234701 |
| 4/5 | Retained | 0.75651991 | 0.79128568 | 0.74037010 |
| 4/5 | Lost | 0.68513465 | 0.68513465 | 0.66527247 |
| 4/5 | Exhausted | 0.76181993 | 0.76181993 | 0.73373056 |

For the pure uniform clock the prefactor on the classical objective after removing $X,Y,Z$ and including retention is $1/(5\sqrt2)$. At $m=0,1$ both caps can be filled. At $m=2$ the second cap binds on the certified bracket for s. The program checks this at the right endpoint where its unconstrained share is smallest. At $m\ge3$ neither cap restricts any s. Indeed $0<t\le8/25$ gives
$$
 c_m/a_m>9,\qquad
 |b_{m-2}/b_m|=\frac{\sqrt{m(m-1)}(m-2-t)}{t(m-t)}>1.9
$$
by monotonicity in m and t. Thus each cap as a fraction of $XL^2$ is at least $64/164$, above $1/(1+1.9^2)$. Beyond the first three sectors the classical optimum contribution equals the binary quantum value independently of s.

Consequently on the bracket, apart from the constant tail and common multiplier, (4) equals
$$
 \left(\sum_{m=0}^1 |A_m b_m|\right)\sqrt s+
 \left(\sum_{m=0}^2 |C_m b_m|\right)\sqrt{1-s}
 + |A_2|\sqrt{b_2^2s+b_0^2}.
$$
The code checks opposite derivative signs and bisects 90 times with rational intervals, using the midpoint as witness and its tangent for an upper bound. The optimal s is near $0.160745$ at the smaller step and $0.341248$ at the larger. The calculation factors out $e^{-t}$, brackets it by alternating partial sums of orders 51 and 52, and uses integer square roots on a $10^{-70}$ grid. At final charges above 34 the omitted incident gains are at most the omitted sum of $L_m^2+b_m^2+b_{m-2}^2$, by (2)–(4) and arithmetic-geometric mean. Subtracting the retained sum from four bounds this by $10^{-35}$. Fair guesses on all those trials therefore suffice for the indicated crossings. No physical coherence time, implementation accuracy or statistical calibration is inferred from the arithmetic.
