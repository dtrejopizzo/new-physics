# A sharp recovery bound from one block of electron coherences

## Record check

13 December 2026. [Design and adaptations](../03-research/phase-039-training-cost/DESIGN.md#reference-leakage-and-phase-cycling), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-407](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-405 and 039-407. Keep the [GDT4 pole and guide](CROSS-TANGENTS.md), [GNS7–9 normalization](WEAK-DIRECTION.md) and trusted analyzers on the transmitted five-mode code. Remove the pure fixed point assumption. The first comparison adds matched phase operations, the second measures leakage separately and the last changes the probe menu.

## GNT1 · PROVED · Isolate the complex-linear transfer

Write the code as $\mathbb C\psi\oplus T$ of dimension $n=d+1$, with tangent projector P. A common trace-preserving completely positive channel N returns the code before analysis. The environment is inaccessible. For $x\in T$ define
$$
 Lx=P N(|x\rangle\langle\psi|)\psi,\qquad
 H=\Re\mathrm{tr}\,L,\quad s=\|L\|_1,\quad m=\|L\|_{\rm op}.
$$
The first norm sums singular values. The generator of the phase operation is the bounded projection P on the whole code. Apply $U_z=|\psi\rangle\langle\psi|+zP$ before storage and its inverse afterwards, z uniform over the cube roots of unity and unavailable to N except through the allowed input. Average after correcting the known pole transmission of each preparation. For the input $|x\rangle\langle\psi|$ the four output blocks receive factors $z, z^2,1,z$ in row order starting with the base. Only the lower-left block survives. The adjoint input gives its adjoint. Hence GNS7's signed differences hold exactly for L even when N moves the base. Three phases are minimal for universal matched phase averaging with positive weights cancelling both moments. The functions $1,z,z^2$ must be orthonormal on the phase distribution, hence its support has at least three points. This minimality concerns the stated averaging rule.

The two GNS analyzers invert these differences since the sum of their two real projections is bounded below by .30 on the tangent space. Their original normalized four directions span T over the complex numbers. L is determined by the differences, which contain no other channel data after averaging. Under a common coordinate change preserving the distinguished base ray, L is unitarily conjugated. Independent input and output tangent frame changes preserve its singular values. H needs a matched coordinate convention.

## GNT2 · PROVED · Exact worst recoverability for all singular spectra

Define $F_{\rm opt}(N)$ as the supremum, over arbitrary trace-preserving quantum recoveries on the output, of the probability of recovering a normalized maximally entangled state with an untouched reference. For any prescribed L with $m\le1$ the minimum over all compatible N satisfies
$$
 n^2\min_{N:L_N=L} F_{\rm opt}(N)=
 \begin{cases}
 1+\max\{m,s^2/(1-2s)\}, & 0\le s\le1/3,\\
 4s, & 1/3\le s\le1,\\
 (1+s)^2,&1\le s\le d.
 \end{cases}                                                    \tag{1}
$$
Only the indicated block is promised. Population data or hardware restrictions may strengthen the guarantee. At a fixed signed trace H alone the exact minimum follows by inserting $s=|H|,m=|H|/d$ since the right side is nondecreasing and $L=(H/d)I$ is feasible. In particular for five modes the .998 scalar response gives $H=3.992$ and sharp minimum .99680256. These are a coherence contrast and a corrected fidelity, respectively.

### Lower bound

Use the unnormalized Choi matrix $J=\sum_{ij}|i\rangle\langle j|\otimes N(|i\rangle\langle j|)$ in input-output order. Input zero denotes the base. Independent basis rotations on input and output tangent spaces preserve optimal recovery since the known rotations can be undone in the recovery, with the input rotation undone last. Diagonalize L by singular value decomposition, writing $l_i\ge0$ for its entries. Then $J_{ii,00}=l_i$ for $i>0$. In particular $m\le1$ by two-by-two minors and the input marginal I.

The recovery dual is
$$
 t=n^2 F_{\rm opt}(N)=\min_Y\{\mathrm{tr}Y:I\otimes Y\ge J\}.
$$
Indeed stack the columns of each adjoint recovery Kraus map into input-output order. The sum of their outer products is positive with output marginal I, and conversely every such matrix gives a recovery. Its trace pairing with J sums squared Kraus traces of the composition. Dualizing the marginal gives the display, with strict feasibility on both sides from scalar identities. This is the conditional min-entropy optimization in the [literature screen](../03-research/phase-039-training-cost/bibliography/).

Set $B=I\otimes Y-J$, $\delta=t-1$, $p=J_{00,00}$, $v=B_{00,00}$. The input marginals of J and B are I and $\delta I$. Thus $p\le1$, $0\le v\le\delta$, and $\delta\ge m$ by the analogous minors of B. Suppose $s>0$, so p and v are positive. Evaluate each matrix on the sum of all $|ii\rangle$, choosing the opposite sign on the base for B. By positivity and the base column,
$$
 t\ge p+2s+s^2/p,\qquad t\ge v+2s+s^2/v .
$$
Each left side bounds the relevant quadratic form since both J and B are bounded above by $I\otimes Y$. The first gives $4s$ and, for $s\ge1$, $(1+s)^2$. For $s\le1/3$, if $\delta\ge s$ then $\delta\ge s^2/(1-2s)$. Otherwise the second expression decreases up to s, so $1+\delta\ge\delta+2s+s^2/\delta$, the same bound. For $s=0$ use $t\ge1$.

### Matching channels and recovery certificates

Choose diagonal $Y=\mathrm{diag}(y_0,\ldots,y_d)$, $y_0=p+v$. On the span of $|ii\rangle$ prescribe one of J,B by a rank-one block, the other by subtracting from Y. Use $b=(\sqrt v,-l_1/\sqrt v,\ldots,-l_d/\sqrt v)$ and $a=(\sqrt p,l_1/\sqrt p,\ldots,l_d/\sqrt p)$. On the remaining vectors $|ij\rangle,\ i\ne j$, use diagonal entries only.

| Regime | p | v | $y_i$ for $i>0$ | Prescribed block |
|---|---:|---:|---|---|
| $0<s\le1/3$ | s | $\delta=\max(m,s^2/(1-2s))$ | $l_i(1+s/\delta)$ plus any nonnegative additions making their sum $1-s$ | $bb^\dagger$ for B |
| $1/3\le s\le1$ | s | s | $2l_i$ | $bb^\dagger$ for B |
| $1\le s\le d$ | 1 | s | $(1+s)l_i$ | $aa^\dagger$ for J |

In the first row the additions exist by the definition of $\delta$. Each rank-one block is dominated by Y since the sum of its squared vector components divided by the respective $y_i$ is at most one, dropping zero-over-zero terms. In the first two rows the sum before additions is $v/(s+v)+s/(s+v)$, and in the last it is $(1+s)/(1+s)$. This also fixes the required base column signs.

To complete J let $j_i=J_{ii,ii}$. Each row needs additional mass $1-j_i$ in columns other than i with capacities $y_j$. This is possible precisely when $j_i\le1$ and $y_i-j_i\le\delta$ where now $\delta=\mathrm{tr}Y-1$. Both hold on the base by inspection. On tangent entries in the first row $j_i\le y_i\le1-s$ and $y_i-j_i=l_i^2/\delta\le\delta$. In the middle row $j_i=2l_i-l_i^2/s\le s$ and $l_i^2/s\le s\le4s-1$. In the last row $j_i=l_i^2\le1$ and $y_i-j_i\le 1+s\le(1+s)^2-1$. Fill each row independently up to capacity. Off-diagonal input marginal entries vanish by the different output indices. Thus J is a channel and Y is a matching dual witness. At zero use a constant base reset with $Y=|\psi\rangle\langle\psi|$. This proves (1), including achievability without a pure fixed point promise.

**Discriminating case.** At $s=1/5$ in five modes, L supported on one tangent gives minimum $1.2/25$, whereas $L=I/20$ on T gives $(1+1/15)/25$. Both have the same trace and trace norm. The largest singular value matters at low transfer. At high transfer the trace norm alone suffices for this minimax task. No claim about the exact fidelity of every compatible channel follows.

## GNT3 · CONDITIONAL · Original displacements with active phase control

For each GNS9 trial choose z independently. Prepare the inverse-pole input for $(\psi\pm z e_i)/\sqrt2$ and rotate the stored output by $U_z^\dagger$ before the old analyzer. Use the actual known $p_z\in[.8,1]$ per shaped state in the signed coefficient. The uniform blank contributes zero. Since every score vector is centered, multiplication by $1/p_z$ keeps all trial scores inside the same worst-case interval for that group. The original sixteen groups and proportional allocations still apply with three possible phase variants each. Stationarity, no hidden phase feed to storage, common decoding and per-group incident TV error .0001 including control error are required.

By (1) the null $F_{\rm opt}\le.95$ implies $H\le5\sqrt{.95}-1<3.874$. Under $L=.998I$ the mean is 3.992. The [GNS9 cut](WEAK-DIRECTION.md) at 3.933 and 500,000,016 attempt upper count retain their .0041 one-sided error bound with no independent reference-leakage test. Each phase operation is a physical control. In the isolated five-level model it is a known projector rotation through angle at most $2\pi/3$, which fits the 100 ps post-storage rotation budget of [GMR7](RECOVERY.md) if combined with the analyzer into one calibrated unitary. This says nothing about uncontrolled phase drift or achievable isolation.

## GNT4 · CONDITIONAL · Keep the original pulses and monitor leakage

Instead omit phase cycling and let $\eta=1-\langle\psi,N(|\psi\rangle\langle\psi|)\psi\rangle$. A Stinespring isometry has $V\psi=\psi\otimes a+\xi$ with $\xi$ on the tangent output and $\|\xi\|=\sqrt\eta$. For each setting t and direction i put
$$
 D_{ti}=5\sum_l(T_t y_i)_l |a_{tl}\rangle\langle a_{tl}|
$$
in GNS8 notation. Then $\sum_t D_{ti}\psi=d_i$ since $D_{ti}\psi=\Pi_t y_i$. The mean of the original contrast is $\sum_{ti}\Re\langle V\psi,(D_{ti}\otimes I)Ve_i\rangle$. The base component yields H. For the rest, group first by setting and then by orthogonal output port. The residual modulus is bounded by
$$
 \sqrt\eta\sum_t \left(\sum_l\left\|\sum_i 5(T_t y_i)_l e_i\right\|^2\right)^{1/2}.
$$
Indeed after projecting the output at l the environment amplitude has norm at most the indicated input norm by isometry. The squared inner quantity equals $5\sum_{ij}\Re\langle e_i,e_j\rangle\Re\langle\Pi_t y_i,\Pi_t y_j\rangle$. Cross amplitude-phase terms vanish and the normalizing factors cancel within each pair in the raw Gram coordinates.

**NUMERICAL GNT5.** The [rational check](cycle.py) bounds the two square roots by 10.2 and 10.9 using GNS8's projection errors below .001 each. The stacked port norm error is at most $4\sqrt5(.001)<.009$ per setting. Thus the bias is below $21.1\sqrt\eta$ for positive leakage and zero at zero leakage.

**CONDITIONAL GNT6.** With $\eta\le10^{-6}$, use 1,600,000,000 signal trials allocated as in GNS9, rounding up at most sixteen times. The null mean is below $3.874+.0211$. The alternative here is .998 capture with base reset on failure and ideal post-capture readout, so its uncycled mean is 3.992. At cut 3.944 and bias allowance .0337 both margins exceed .014. The one-sided risk is below .0041.

For an explicit guard interleave ten million independent original base attempts, with a separately calibrated measurement of P. Require zero leakage flags. At least .8 pole transmission and .75 detection of actual leakage yield a missed-guard probability at most $\exp(-6)<.0025$ if $\eta>10^{-6}$. At zero leakage a false flag rate at most $10^{-10}$ per launch adds at most .001 rejection probability. These monitor assumptions, including preparation purity and no loss of sensitivity by coherent interference, are strong and unverified. They require an independent error budget. Uniform base words in the two usual analyzers alone cannot certify this guard. Constant pure-base and constant maximally mixed channels both give such words.

## GNT7 · PROVED · An optimal range design for a single balanced analyzer

**Record check.** Secondary control in the [design](../03-research/phase-039-training-cost/DESIGN.md#reference-leakage-and-phase-cycling). Keep matched phase cycling but allow different input shapes in the same coherent span. This is an auxiliary calibration task. It replaces the two displacement settings by one fixed balanced five-port analyzer plus a controlled output phase. It cannot be counted as a single fixed physical measurement for all phases.

Write the base as $\mathbf1/\sqrt5$ in the analyzer basis. For each of the ten unordered pairs S of ports let
$$
 x_S=(\mathbf1_S-2\mathbf1/5)/\sqrt{6/5}.
$$
These real unit tangents satisfy $\sum_S x_S x_S^t=(5/2)P$ since every port occurs four times and every distinct pair occurs once. For the cycled signed states along $x_S$ the mean probability difference vector on transmission is $2\Re(Lx_S)/\sqrt5$. Consequently H equals the sum over S of the dot products of these differences with $w_S=x_S/\sqrt5$. This recovers the trace, not all of L. Under scalar capture q and base reset the conditional probability of landing in the nominated pair is
$$
 q(1/2\ \pm\sqrt6/5)+(1-q)2/5 .
$$
The large sign contrast is a calibrated prediction about chosen probes, not a simultaneous sharp value of energy, time, position or momentum.

**Optimality and count.** Compare exact real linear estimates of H from matched-phase signed probability differences for arbitrary unit tangents with this balanced analyzer. Charge the sum of both signs' score ranges using one common transmission lower bound $p_{\min}$. Center each word vector w since a probability difference sums to zero. Testing the identity transfer gives $4\le(2/\sqrt5)\sum\|w\|$. At range r the maximum centered squared norm is $6r^2/5$. Indeed center a vector in the cube $[0,r]^5$ and maximize the convex squared norm at vertices, giving $k(5-k)r^2/5$. Thus the total range charge is at least $20/(\sqrt6\,p_{\min})$. The ten pairs attain it.

Equality requires every nonzero contrast to have two levels of multiplicities two and three (strict convexity along each individual coordinate before centering) and its tangent to be positively aligned with that contrast by real Cauchy–Schwarz. Combining repeats and sign reversals, the positive weights on the pair projectors must give a scalar identity on T since every contraction L is possible. Let B be the weighted sum of uncentered pair indicator outer products. Then $PBP=kP$, so $B=kI+\mathbf1 u^t+u\mathbf1^t$ for a real vector u. Each diagonal entry equals the sum of its off-diagonal row entries by the pair construction, hence $k+2u_i=3u_i+\sum_j u_j$. All $u_i$ coincide and every pair must have equal positive weight. Ten directions are necessary at this optimum. This is a range result, with no assertion of minimum sample complexity or optimality over general POVMs.

## GNT8 · CONDITIONAL · A finite signed calibration

Prepare the incident inverse-pole version of $(\psi\pm z x_S)/\sqrt2$, using the same phase rule. Score the output l by $\pm w_{Sl}/p_z$, with uniform independent words on pole failure. Use 5,000 independent attempts per signed pair group, drawing fresh phases inside each group, and sum the twenty means. Setting-independent storage, known normalization, trusted analyzer, fixed timing, blank controls and the same .0001 incident TV allowance are needed. The equal ranges have sum at most $25/\sqrt6<10.21$ at $p_{\min}=.8$. The cut 3.933 has margin above .0579 on both sides including bias. With 100,000 signal attempts either wrong-side probability is below $\exp[-2(100000)(.0579)^2/10.21^2]<.0017$ for the .95 fidelity null and .998 scalar alternative. This excludes independent calibration, vacuum, phase checks and reset overhead. It certifies existence of a recovery in the model. There is no implemented recovery or laboratory measurement here.

**Verification.** Run `python3 -I -S -B 02-foundations/cycle.py` for the leakage price, phase orders, 1,820 sorted rational spectra on a twelfth grid including zero and boundaries, and monitor margins. See [receipt](cycle.txt). The [offline verifier](../05-meta-and-planning/verify.py) also checks the centered subset identity, range and signal confidence. The finite grid illustrates (1). Its general validity rests on the proof.

**OPEN.** How do partial phase control and errors correlated with the selected phase change the fidelity guarantee? Can native displacement performance alone test the requisite channel model in an electronic device?
