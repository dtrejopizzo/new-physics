# A third level occupied only by the background

12 December 2026. A third gate can carry **zero** incident-state information and still restore positive visibility under a mandatory empty flag. The improvement comes from the permitted use of charged outcomes. This construction predicts a substantial report rate with the source off.

## Record check

Read [the design](DESIGN.md), [routes through 012-20](../../05-meta-and-planning/ROUTES-INDEX.md), [status](../../05-meta-and-planning/02-STATUS.md), [goal](../../05-meta-and-planning/05-GOAL.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [phase 012 decision](../phase-012-joint-register/FINAL-MEMO.md), [DR1–DR3](../phase-005-detector-response/CAPTURE.md), [ID14 and cited determinant precedents](../phase-009-information-disturbance/SECTORS.md), [previous third-counter test](../phase-009-information-disturbance/THIRD-COUNTER.md), [JR1–JR4](../phase-012-joint-register/DECODER.md), [J witness](../phase-012-joint-register/ALL-PLANES.md), [temporal target](../phase-012-joint-register/JOINT-TARGET.md), [spatial target](../phase-012-joint-register/TRANSFER.md) and [source register](bibliography/). Searched the project and [brief](../../01-context/RESEARCH-BRIEF.md) for empty words, extra counters, charge, postprocessing and false reports. The earlier third-counter comparison used a different passive unitary and cost. The present flag constraint changes the two-counter obstruction in JR3. The use of a real gate was the first test. The positive-exponential family and operating points below were added after the first cost bound. No priority claim.

## CF1 · PROVED · Independent occupation with explicit finite subspaces

Use direct J in [JR12](../phase-012-joint-register/ALL-PLANES.md), including its constant readout rotation to $(0,1,0)$. On the aperture write $s=t/T+1/2\in(0,1)$, $T=100$ ps, with zero extension to the line. The inner product is linear on the right. Let $g_1,g_2$ be the rotated gates and $b_1,b_3$ the restricted input rails of JT1. The sharp sea projector $P_-$ selects $\nu<0$ for the transform with kernel $e^{2\pi i\nu s}$. Frequency here is in cycles per aperture measured from the Fermi edge. Use the actual full-line projector with its infinite tails. Choose a unit vector h with Dirichlet traces satisfying
$$
 h\perp g_1,g_2,b_1,b_3,P_-g_1,P_-g_2 . \tag{1}
$$
In either subspace below, take the orthogonal projection of the first ordered coordinate vector with nonzero projection onto the constraint kernel, normalized to length one. The real subspace uses real projections and both parts of each constraint. This prescription by finite linear algebra specifies a fixed gate even if the constraints are dependent. It uses the ideal waveforms and inner products. Implementing them to finite accuracy requires calibration.

At third transmission $0\le t_3\le4/5$ write $F=\|P_-h\|^2$ and $p=t_3 F$. The captured covariance for a pure incident electron is block diagonal, with the old two-mode block and the scalar p. The signal block vanishes on h by rail orthogonality and the sea cross terms vanish by the last two constraints. The storage vacuum contributes no charge. Therefore for each word $i=11,10,01,00$ with original effect $E_i$, the new effects in order of the appended bit are
$$
 E_{i0}=(1-p)E_i,\qquad E_{i1}=pE_i . \tag{2}
$$
Indeed every occupied-set moment factors by the quasifree determinant, hence every complete word by inclusion-exclusion. Pure-state equality extends by affinity to arbitrary incident mixtures. The same factorization holds off source. No independence is assumed between the first two counters. The independent bit leaves the raw sign success unchanged. Every one of the eight outcomes remains available and the decoder must send 000 to failure.

**Real gate.** Within the first 13 real sines $\sqrt2\sin(j\pi s)$ the twelve real equations leave dimension at least one. Reality and Plancherel give $F=1/2$ exactly. Also $B_h=\|h'\|^2\le169\pi^2$. This option uses finite sine support before zero extension.

**Gate concentrated in the filled band.** Take
$$
 h(s)=\sum_{j=1}^8 c_j e^{2\pi i j s},\qquad \sum_j c_j=0,\qquad \sum_j |c_j|^2=1 .
$$
The extra linear constraint makes both traces zero. At most seven complex equations leave dimension at least one before normalization. Use the coordinate order of these eight exponentials. The unsubtracted derivative bound would be $256\pi^2$. In fact
$$
 4|c_8|^2\le
 \left(\sum_{j=1}^7\frac4{60-j^2}\right)
 \sum_{j=1}^7(60-j^2)|c_j|^2
 \le\sum_{j=1}^7(60-j^2)|c_j|^2 .
$$
The first inequality is Cauchy–Schwarz using the trace and the parenthesized sum is below 0.954. Thus $\sum j^2|c_j|^2\le60$ and $B_h\le240\pi^2$.

The sign of the exponential matters. For $\nu>0$ the transform is
$$
 \hat h(\nu)=\frac{e^{2\pi i\nu}-1}{2\pi i}
 \sum_{j=1}^8 c_j\left(\frac1{\nu+j}-\frac1{\nu+d}\right),\qquad d=7/2.
$$
Write $H_j(\nu)$ for the square of the real difference in parentheses. Cauchy–Schwarz bounds the leakage by $\pi^{-2}\sum_j\int_0^\infty\sin^2(\pi\nu)H_j(\nu)d\nu$. Each $H_j$ is a positive mixture of decaying exponentials, since it is $(j-d)^2/[(\nu+j)^2(\nu+d)^2]$ and $(\nu+j)^{-2}=\int_0^\infty u e^{-(\nu+j)u}du$. Its integral against $\cos(2\pi\nu)$ is nonnegative by the elementary Laplace integral. Interchanging integrals is justified by integrability of $H_j$. Hence the factor $\sin^2$ can be replaced by $1/2$ for an upper bound. Direct integration and convexity of the reciprocal give
$$
 \int_0^\infty H_j(\nu)\,d\nu
 =\frac1j+\frac1d-2\frac{\log j-\log d}{j-d}
 \le\frac{(j-d)^2}{jd(j+d)} .
$$
The sum of these eight rational upper bounds is below 0.62. Thus $1-F<0.62/(2\pi^2)<0.032$. Both constructions have $F<1$ since an entire transform of a nonzero compactly supported gate cannot vanish on a half-line.

## CF2 · NUMERICAL · Certified command costs

The [J certificate](../phase-012-joint-register/experiments/witness.txt) gives $B_J<785$ for the sum of the two original squared derivative norms. Use the [CD1–CD2 three-level drive inverse](DRIVE.md) with the same controls as [DR1–DR3](../phase-005-detector-response/CAPTURE.md). Its capture column is $R=(\sqrt{4/5}\,\bar g_1,\sqrt{4/5}\,\bar g_2,\sqrt{t_3}\,\bar h)^t$. In particular $D(s)=I-\int_s^1RR^*\succeq\operatorname{diag}(1/5,1/5,1-t_3)$ by orthonormality. The flag independence in (2) does not make the causal drive block diagonal. Bound the **joint** command using the determinant term and the inequality on $D^{-1}$,
$$
 U^2\le 2\log 5-\log(1-t_3)
 +\left(\frac5{112\pi}\right)^2
 \left[4 B_J+\frac{t_3}{1-t_3}B_h\right]. \tag{3}
$$
This drops a nonpositive integral. The 112 GHz common pole, carrier, zero internal Hamiltonian, fixed phase, zero gate traces, independent reset and dimensionless command RMS convention are unchanged. The extra storage level, command component and resolved charge output are additional resources. No hard frequency cutoff or independent peak constraint is imposed.

| Added waveform | Third transmission | Third charge probability | Upper bound on $U^2$ | Upper bound on U |
|---|---:|---:|---:|---:|
| Real | 0.102 | 0.051 | 3.99880 | 1.99970 |
| Filled band | 0.093 | $>0.090024$ | 3.99961 | 1.99991 |
| Real | 0.8 | 0.4 | 6.80964 | 2.610 |
| Filled band | 0.8 | $>0.7744$ | 7.37565 | 2.716 |

For the first two lines one can reproduce the upper bounds with $\pi>3.14159$, $\log 5<1.609438$ and $-\log(1-t_3)\le t_3+t_3^2/2+t_3^3/[3(1-t_3)]$. For the other two lines use $3\log 5$. The logarithm bounds $1.609437<\log 5<1.609438$ follow by summing $2\sum_{k=0}^{29}(2/3)^{2k+1}/(2k+1)$ with the omitted tail bounded by $2(2/3)^{61}/[61(1-4/9)]$. For all three equal transmissions the integrated squared coupling alone is $3\log5$, so $U>\sqrt{3\log5}>2.197$ even before using any derivative lower bound. The equal-transmission examples therefore require extra drive. These estimates leave room to improve the command overhead.

**Refinement after the first comparison.** The [CD2 reflection bound](DRIVE.md) applies to a more specific choice in the same subspaces. Use the antiunitary $Cf(s)=\overline{f(1-s)}$ on the line. It preserves the aperture and commutes with $P_-$ since in frequency it acts by conjugation and phase multiplication. The **unrotated** J columns and $b_1,b_3$ are fixed by C. Use these columns in (1), which is invariant under their constant rotation. For a C-fixed h the equations are real since the inner products of fixed vectors are real. Thus seven odd-index real sines through index 13 suffice in the real option. For the second option take all eight $c_j$ real, leaving six real equations plus the one trace relation. In both cases dimension is still at least one and the same projection prescription works over the reals. The output rotation of the equal pair exchanges the two columns under C and leaves h fixed. CD2 now gives, dropping its negative term,
$$
 U^2\le 2\log5-\log(1-t_3)+
 \left(\frac5{112\pi}\right)^2
 \left[\frac{12}5 B_J + t_3(1+5t_3/2)B_h\right].
$$
In particular the filled-band option at $t_3=0.215$ gives $U^2<3.9996$ and $p>0.20812$. At equal transmissions the bounds improve to $U<2.454$ for the real option and $U<2.522$ for the filled-band option. Use the same constants as above and bound $-\log(1-t_3)$ by its first eight terms plus $t_3^9/[9(1-t_3)]$ at 0.215. The first table remains valid without imposing reflection symmetry.

## CF3 · PROVED · Exact saturation for an independent bit

Take any linearly independent four-effect qubit parent and append a Bernoulli bit as in (2). Write its original probability vector as $w+Dr$ and its inverse columns as $(1,r_i^t)^t$, so $w+Dr_i=e_i$. Here D is the matrix of gradients. Each original word has positive mass. Consider a nonfailure target $\mu(dy)(I+a(y)\cdot\sigma)$ whose essential support of a contains the unit sphere, with $\|a\|\le1$. Let
$$
 m=\int d\mu,\qquad d=\int a\,d\mu,\qquad
 V=\frac1{\max_i\|r_i\|},\qquad
 \ell_i(v)=m+v d\cdot r_i .
$$
The requested law multiplies this target by q, scales its contrast by v and assigns the remaining probability to failure. For $0\le v\le1$ the exact maximum yield factor is
$$
 q_{\max}(p,v)=
 \begin{cases}
 \min(1,p/\ell_{00}(v)),&0\le v\le V,\\
 0,& v>V .
 \end{cases} \tag{4}
$$
At every admissible q, the incident-centre probability of a nonfailure report is $qm$.

**Proof.** Write $K_{ib}$ for the nonfailure part of the decoder after i and bit b. The averaged measure $(1-p)K_{i0}+pK_{i1}$ is forced by uniqueness of the original affine inverse on every measurable set. It must equal
$$
 H_i(dy)=q(1+v\,a(y)\cdot r_i)\mu(dy). \tag{5}
$$
For $q>0$ these measures are nonnegative exactly when $v\le V$ by full support. At such v the input vectors $vr_i$ are in the state ball. Thus $0<\ell_i(v)\le1$ by full support and the original nonfailure effect bound. The condition $K_{000}=0$ now requires $q\ell_{00}(v)\le p$. Conversely, for $i\ne00$ use $K_{i0}=K_{i1}=H_i$. For $p>0$ use $K_{001}=H_{00}/p$ and $K_{000}=0$. Complete each row by failure. At $q=0$ always report failure. This proves (4), including the endpoints. In particular a hull test on the nonempty effects alone loses the p dependence for $0<p<1$, since the directions stay fixed throughout that interval.

**False reports.** Let $s_i$ be the original source-off word probabilities. The bit is still independent with the same p. Every implementation of the specified nonfailure law on this register therefore gives precisely
$$
 P_{\rm off}(\text{report})=q\sum_i s_i\ell_i(v). \tag{6}
$$
If a budget $\epsilon$ is imposed on that probability, take the minimum of (4) and $\epsilon/\sum_i s_i\ell_i(v)$ on $[0,V]$. The denominator is strictly positive. In particular a zero budget prohibits positive q. The entire off-source law on reported labels is fixed by $\sum_i s_i H_i$, even if the splits between the two bit values differ.

**Spatial pilot.** For the [JR17 Zak record](../phase-012-joint-register/TRANSFER.md) one has $m=4/5$, $d=0$ and full spherical support. At $v\le V$, (4) gives $q_{\max}=5p/4$ for the transmissions here. The central yield and off-source report rate then both equal p. More generally they both equal $4q/5$. Full yield factor one is impossible for a compactly supported independent gate at $t_3\le4/5$, since $F<1$. In the absence of an RMS ceiling it can be approached using the same eight-exponential construction shifted to indices $k+1,\dots,k+8$ as $k\to\infty$. Equations (1) and the trace still leave a nonzero kernel, and the positive-frequency leakage is bounded by $\pi^{-2}\sum_{j=1}^8(k+j)^{-1}$ before the trace subtraction. Each finite k has finite price. This comparison assumes the same logical qubit with separate temporal and spatial encodings. The electronic flag arises on the temporal receiver. No transducer or third source is inferred.

## CF4 · NUMERICAL · The temporal and spatial operating points

For the primary record use [the aperture Gram G](../phase-012-joint-register/experiments/target.txt) and [the direct J inverses and word rows](../phase-012-joint-register/experiments/witness.txt). Then $V_J\in(0.11555427,0.11555428)$, $m=2(G_{11}+G_{33})/5$ and $d=(4G_{13},0,2(G_{11}-G_{33}))^t/5$. Here $G_{13}$ is real. Substitution yields $m\in[0.447814484785,0.447814484786]$ and the following outward intervals.

| Original word | $d\cdot r_i$ | $\ell_i(0.11)$ |
|---|---:|---:|
| 11 | [1.196965314948, 1.196965314949] | [0.579480669429, 0.579480669430] |
| 10, 01 | [0.494794218606, 0.494794218607] | [0.502241848832, 0.502241848833] |
| 00 | [−1.617676612021, −1.617676612020] | [0.269870057463, 0.269870057464] |

Consequently these **sufficient q values** apply at visibility 0.11. They require separate stochastic decoders for the two targets.

| Waveform | $t_3$ | Temporal q | Spatial q |
|---|---:|---:|---:|
| Real | 0.102 | $3/16$ | 0.06375 |
| Filled band | 0.093 | $1/3$ | 0.1125 |
| Real | 0.8 | 1 | 0.5 |
| Filled band | 0.8 | 1 | 0.968 |

Using the reflection refinement of CF2 at $t_3=0.215$ raises the sufficient temporal q to 0.77 and the spatial q to 0.26, since $0.77\cdot0.269871<0.20812$ and $0.26\cdot0.8<0.20812$. For the weaker gate $0.269871/3<0.090024$. If an exact weak-bit probability of 0.09 is desired, choose $t_3=0.09/F<0.093$ after gate calibration. The same two weak filled-band q entries still work and (3) decreases. The exact frontier at each p is (4). The mandatory flag can make **higher** visibility easier at fixed q. At $p=0.4$ the temporal factor $q=1$ works at $v=0.11$ but fails at $v=0$ since $m>0.4$. Decreasing v increases the nonfailure mass required from 001 even though the centre law stays fixed. This example concerns this parent and the stated complementary failure.

**Reproducing the off-source probabilities from the same receipt.** Write $M_j$ for the sum of original effects with counter j occupied. If B is the two-by-two source-off covariance and L the two-by-two transmitted signal amplitude, then $M_j=B_{jj} I+L^*|j\rangle\langle j|L$. Hence $b_j=B_{jj}=\lambda_{\min}(M_j)$ and $K=L^*L=M_1+M_2-(b_1+b_2)I$. Put $\delta=\det B$. By [ID1](../phase-009-information-disturbance/COINCIDENCES.md), $E_{11}-\delta I=L^*\operatorname{adj}(B)L\succeq0$, so
$$
 \det(E_{11}-\delta I)=\delta\,\det K,\qquad
 \delta=\frac{c-\sqrt{c^2-4\det E_{11}}}{2},
 \qquad c=2w_{11}+\det K .
$$
The smaller root is forced by $\delta\le\lambda_{\min}(E_{11})\le c/2$. The source-off law is
$$
 (s_{11},s_{10},s_{01},s_{00})=
 (\delta,b_1-\delta,b_2-\delta,1-b_1-b_2+\delta).
$$
The intervals below and above use the printed rational endpoints of the two phase 012 receipts throughout, rounding only at display except for square roots. For a positive interval $[l,h]$, use $\lfloor\sqrt{10^{36}l}\rfloor/10^{18}$ and $(1+\lfloor\sqrt{10^{36}h}\rfloor)/10^{18}$ by integer square roots after flooring the radicands. For Pauli rows use $\lambda_{\min}=w-\|d\|$ and $\det=w^2-\|d\|^2$. These steps specify the arithmetic independently of any optimization.

| Quantity | Enclosure |
|---|---:|
| Both $b_j$ | [0.268369394065, 0.268369394066] |
| $\det K$ | [0.047209557290, 0.047209557291] |
| $\det E_{11}$ | [0.002463129228, 0.002463129229] |
| $s_{11}$ | [0.007916153915, 0.007916153916] |
| Each $s_{10},s_{01}$ | [0.260453240150, 0.260453240151] |
| $s_{00}$ | [0.471177365784, 0.471177365785] |
| $\sum_i s_i d\cdot r_i$ | [−0.494995728191, −0.494995728190] |
| $\sum_i s_i\ell_i(0.11)$ | [0.393364954684, 0.393364954685] |

For $q=1/3$ the centre reports about 0.14927 per trial and the source-off rate is already about 0.13112. Restoring charge on every report certifies little about the origin of that charge.

## CF5 · CONDITIONAL · A finite control with an empty-word veto

Take the real flag at $t_3=4/5$, $q=1$, $v=0.11$, using the extra command budget in CF2. Use event A of [JR15](../phase-012-joint-register/ELECTRON-TEST.md), grouping the upper semicircle at 5.5 GHz and lower semicircle at 15.5 GHz in energy divided by h, retaining all weights. Count A if an independent uniform integer in $[0,2^{20}-1]$ is strictly below the cutoff. This table is for the binary control only.

| Three-bit word | 110, 111 | 100, 101 | 010, 011 | 000 | 001 |
|---|---:|---:|---:|---:|---:|
| Cutoff | 263103 | 282001 | 225875 | 0 | 243630 |

For 00 the effective cutoff is exactly $(2/5)243630=97452$. All four effective cutoffs therefore agree with [the checked rounded event](../phase-012-joint-register/experiments/event.txt). The two sign probabilities are about 0.20747939 and 0.19584941. The off-source prediction is
$$
 2^{-20}(263103s_{11}+282001s_{10}+225875s_{01}+97452s_{00})
 \ \in [0.171926393784,0.171926393785] .
$$
The first off-source estimate grouped 10 and 01 with one cutoff and gave 0.18586739. This was an arithmetic error. Equal off-source frequencies still require the two distinct conditional cutoffs.

As an example of a rejection rule, record one million independent trials each on positive, negative and off-source preparations, with independent sampling, blinded ordering and fresh reset. Assume a prevalidated total systematic bias below 0.00025 for **each** binary probability, including electronics, source, gate calibration and sampling. Keep every charge word. Reject if any of the three event proportions differs from its stated rounded prediction by more than 0.00226, or if a raw 000 is ever marked A. With the exact digital assignment and Bernoulli sampling, the chance of any sampling deviation exceeding 0.002 is at most $6e^{-8}<0.0021$ by [the two-sided tail bound](../phase-011-temporal-aperture/ELECTRON-TEST.md). The extra $0.00001$ covers decimal display. This test checks a necessary coarse prediction. It neither certifies the whole continuous law nor tests the model independently of the stated bias and reset assumptions. The off-source result is itself incompatible with a literal excess-electron tag.
