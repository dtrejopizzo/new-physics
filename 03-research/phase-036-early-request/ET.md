# A calibration obstruction for energy and Fourier time alone

## Record check

13 December 2026. See the [design](DESIGN.md), [prior art](bibliography/PRIORITY.md), [claim ledger](../../05-meta-and-planning/CLAIMS.md) and [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 035-35. The project and context search included early request, separate pairs, diagonal condition, calibrated simplex, signed probes, dual negativity and outcome pricing. Use [QN1–2](../phase-032-three-packets/NINE.md) for the raw rows, [SD1–2](../phase-033-single-shot/DUAL.md) for the unique marginal coefficients, [PL1](../phase-035-alphabet/LOWER.md) for the reduced trace and [ALR1](../phase-035-alphabet/ROBUST.md) for the calibrated extreme labels. We delete **all** position directions, a change of target family allowed by 035-34 and 035-35. The old joint exclusion does not imply the present one. Search choices and inconclusive alternatives are in the [method record](checks/SEARCH.md).

## ER1 · PROVED · A probe that need not be traceless

Fix the early ET request and suppose nine reports work at $C=1/.08=12.5$. Any higher visibility could be reduced to this one. All operators are finite matrices on the QM1 span. Use M for the nominal raw measurement, S for the fixed row-stochastic encoder, j for one of the eight bright messages and $D_j$ for its nominal trace-one dual. Rejection has its own message. For a normalized ET projector P in the closed essential set, set $K=11.5 I+3P$, $g_j=\mathrm{tr}(K D_j)$ and $n_j=\mathrm{tr}((D_j)_-)$. Apply ALR1 at $\delta=1/2000$. Primes denote recalibration under the corresponding binary replacement, $k'=Sg'$ are the recalibrated raw scores and $L=\max k'$. ALR1 actually gives the identity
$$
 g_j=(1-\delta)g'_j+\delta[L+n_j(L-\min k')]. \tag{1}
$$
The construction and choice of extreme labels work separately for each j and P. The replacement can affect the rejection label. All nine $g'_l$ are nonnegative by SD1 applied to ET alone. In particular $L\ge14.5$ by testing P.

For any signed Hermitian probe H with positive denominator define
$$
 m_H=\mathrm{tr}(KH)\bigg/\left(\sum_i[M_i(H)]_++\delta\|H\|_1/2\right).
$$
Then $L\ge m_H$. Indeed $K$ has the calibrated raw expansion with coefficients in $[0,L]$. Its evaluation on H is at most L times the positive mass of the perturbed signed output. This mass is at most $(1-\delta)\sum_i[M_i(H)]_++\delta\mathrm{tr}(H_+)$ by convexity and measurement positivity. The two maps preserve trace, which gives the stated bound. This is a lower bound on a maximum using nonnegative responses. The oscillation argument ALR2 alone is weaker here. We may select any certified floor $14.5\le m\le\min(21,L)$ separately for each cut.

## ER2 · PROVED · Paying for a randomized assignment

Let $\alpha_j=\max_i s_{ij}$ over bright raw labels and $E=\sum_{j=1}^8(1-\alpha_j)$, $e=\min(1,E)$. For rejection use $\alpha_9=1$. Suppose $n_j\le25$. Then
$$
 g_j\ge\delta m[1+(1-e)n_j]. \tag{2}
$$
If $E\ge1$ this follows directly. Otherwise take l attaining $\max g'$. If $l=j$, then $g'_j\ge L$ and (1) suffices because $1-\delta>25\delta$. For $l\ne j$, we have $L\ge\alpha_l g'_l$. At the raw label most often mapped to j the score is at most
$$
 \alpha_j g'_j+(1-\alpha_j)g'_l
 \le g'_j+ E L ,
$$
since $(1-\alpha_j)/\alpha_l\le E$ follows from $(1-\alpha_j)+(1-\alpha_l)\le E<1$. Hence $L-\min k'\ge(1-E)L-g'_j$. The leftover coefficient of $g'_j$ in (1) is $1-\delta-\delta n_j>0$. This proves (2). In particular no raw label is assumed to select its message deterministically.

The bound on $n_j$ is established below before using (2). We next show how to charge the same E to the encoder and get a test independent of E.

## ER3 · PROVED · One polytope for all degrees of randomization

Eliminate the nominal rejection coordinate as in PL1. Let $D(y)$ be the affine trace-one matrix on that slice with seven coordinates y, and $g(y)=\mathrm{tr}(KD(y))$. For each chosen ET direction and m, select an effect F, either a rank-one projector or its complement. Write $\psi(y)=-\mathrm{tr}(F D(y))\le n(y)=\mathrm{tr}((D(y))_-)$. In particular $\psi$ is affine. Define the finite polytope by
$$
 c(y)=g(y)-\delta m(1+\psi(y))\ge0 \tag{3}
$$
for all selected triples. These are the cuts with **zero** randomization penalty. Assume for the moment the following facts, verified separately in ER4.

- The cuts at zero have $c(0)>11$, $g(0)>11.4$, $|\psi(0)|<1.01$ and $\|D(0)\|_1<1.01$.
- In the box $[-10,10]^7$ every point satisfying the cuts is strictly inside the box and has $n(y)<22$. The box can therefore be removed by the segment argument of PL2.

For all eight actual columns $y_j$ take the **largest common** $t\in[0,1]$ for which every $z_j=t y_j$ passes (3). If $t<1$, one cut is active at some $z_j$. On this cut $g(y_j)\ge0$ by nominal feasibility, so
$$
 (1-t)11.4\le g(z_j)=\delta m(1+\psi(z_j))
 \le .0005\cdot21\cdot23 .
$$
Consequently $t>.978$. This already bounds the negative mass of every original column by $(22+(1-t)1.01)/t<25$, using $tD(y_j)=D(z_j)-(1-t)D(0)$ and the variational formula $n(D)=\max_{0\le F\le I}-\mathrm{tr}(FD)$. That formula follows by choosing the negative spectral projector in the eigenbasis. Thus (2) now applies. Evaluating (2) with $\psi$ in place of $n_j$ at the same active cut and using affinity gives
$$
 0=c(z_j)\ge(1-t)[g(0)-\delta m(1+(1-e)\psi(0))]
                 -\delta m e\psi(z_j).
$$
The bracket exceeds eleven. Hence $1-t\le.021 e$ since $.0005\cdot21\cdot22/11=.021$. The bounds also apply for $t=1$ without an active cut.

Take the PL1 matrix of trace one, scores $a_i$ and prices $d_i$. Let $V$ bound $\sum_i[a_i^t z-d_i]_+$ on the cut polytope. Then, by the exact PL1 trace identity and $\sum_j s_{ij}=1$,
$$
 1-.021 e\ \le\ t=\sum_{ij}s_{ij}a_i^t z_j
 \ \le\ \sum_i d_i+\sum_j\alpha_j V
 \ =\ \sum_i d_i+(8-E)V . \tag{4}
$$
Here the $\alpha_j$ enter before bounding the positive parts. For $V>.021$ and $\sum_i d_i+8V<1$, (4) is impossible for every E. This is why a certificate on (3) suffices even when some assignments are far from deterministic.

## ER4 · NUMERICAL · Enclosures and trace check

Run the [driver](checks/et.py) with the [reviewed C11 kernel](checks/poly.c) using [these commands](checks/README.md). The [receipt](experiments/et.txt) gives the following numbers. The final upper bound includes all margins below.

| Quantity | Value |
|---|---:|
| ET cuts | 1260 |
| Vertices ever formed, including the initial box | 21,674,585 |
| Final vertices | 6,751,582 |
| Required trace | 1 |
| Price sum | .805665766261 |
| Score coefficient one-norm | .459196924588 |
| Largest positive-part score on the truncated grid | .024275446001691520 |
| Upper bound for price plus eight copies of V | **< .9999050446** |

### From the measured rows to exact planes

The offline inputs consist of 8625 prices, a trace matrix, and one tuple per cut. Each tuple gives the direction index, nine integers for H in QN1 order, a choice of sign and six integers for a complex three-entry row w. The latter specifies a normalized vector of the physical span with projector J, defined by
$$
 \mathrm{tr}(J S_0 B S_0^\dagger)=
 \frac{wBw^\dagger}{w G^{-1} w^\dagger},\qquad S_0=(f,g_T,g_X).
$$
Indeed take the unit vector proportional to $(S_0^{-1})^\dagger w^\dagger$ on the span. Here $S_0$ is the packet synthesis and S still denotes encoding. Negative sign selects $F=J$, positive sign selects $F=I-J$. Each is valid regardless of how close the vector came to any eigenvector. No phase-space admissibility assumption on J is required. Only the **target** P must be an ET direction.

Use the raw synthesis, Gram control and score arithmetic of [PL2](../phase-035-alphabet/LOWER.md). The printed normalized effect row $\widehat R$ approximates the coordinates of $3P$. For each stored probe h use
$$
 m=\max\left(14.5,
 \frac{11.5 h_0+\widehat R h-6\cdot10^{-7}\|h\|_1}
 {\sum_i [\widehat M_i(h)]_++ .00051\|h\|_1}\right).
$$
The second term lower-bounds the ratio in ER1 when its numerator is positive. The denominator includes rejection and the same QN2 column error and trace-norm bound as [ALR3](../phase-035-alphabet/ROBUST.md). The additional trace coordinate is a rank-one projector of norm one. The maximum recorded floor is below 20.676. This m is held fixed when constructing each true plane.

The raw rejection ratios give $0<Q_0/Q_4<.000051$, $1<Q_1/Q_4<1.10$ and Euclidean norm of the other six ratios below .011 including QN2 errors. At zero $D(0)=(1+Q_0/Q_4)|f\rangle\langle f|-(Q_0/Q_4)|g_X\rangle\langle g_X|$. This verifies the central bounds in ER3 including $g(0)>11.4$. For $\|z\|^2\le301$, write $b_X=-(Q_1/Q_4)b_T+d$. Then $|d|<.20$, $b_X^2\le1.271 b_T^2+1$ by Young's inequality with parameter .05. The leading entry of the QN1 coefficient matrix has magnitude below $1+.10\sqrt{301}+.20+2(.004)\sqrt{301}<3.1$. Therefore
$$
 \mathrm{tr}(D(z)^2)<1.005^2(2.271\cdot301+14)<726 .
$$
If the negative spectral subspace has dimension r equal to one or two, the squared norm is at least $n^2/r+(1+n)^2/(3-r)\ge3 n^2/2$. Otherwise $n=0$. This proves $n<22$.

### Direction selection and errors

There are 606 spectral directions, 527 ordinary temporal frequencies, 125 remote temporal frequencies and two limiting temporal phases. The original indices follow [ALR3](../phase-035-alphabet/ROBUST.md), with all 26830 through 49358 excluded. The extra block starts at 54934. Its uniform spectral step is $1/16384$, ordinary time step $1/128$ and limiting phase step $\pi/2048$. Additional times cluster at $(7+2j)\pi/2$, with offsets $a k/[1000(512-|k|)]$, $0\le j<25$, $|k|\le448$, a selected from the seven integers in the driver. Remote times are signed $\pi(n+k/768)$ with $n$ a rounded integer no greater than 2400. The exact index convention is in the driver. Every selected index belongs to ET.

For ordinary times omit the common phase and use the PL2 degree-20 rule with 400 panels. For remote times use 384000 steps divided by the largest power of two d satisfying $d|s|\le7680$, sharing the same node array. The program checks divisibility and squared amplitude norms. The largest argument is bounded by 7680. The ALR3 error analysis applies with at most 2403 units of initial time rounding at scale $10^{32}$, less than ten units in the angular step. Its disk and width bounds and the ratio $5/36$ remain valid. Thus amplitude errors below $2\cdot10^{-13}$ for ordinary and $2\cdot10^{-18}$ for remote frequencies give coordinate errors below $6\cdot10^{-7}$ before reduction and $1.4\cdot10^{-6}$ after it. Spectral and limiting directions use the same direct evaluations. The auxiliary w is exact and only Gram and rejection-ratio errors enter its normalized row. Applying the same loose bound is valid by homogeneity. The constant for the positive sign in $\psi$ is the trace and is exact.

Combine the reduced rows as $g-\delta m(1+\psi)$. Its coefficients including the constant have errors below $1.5\cdot10^{-6}$. The computed constant exceeds 11.3 and absolute slopes are below seven. Divide by the computed constant and multiply by four million to encode the negated slopes. With rounding, each error in integer units is below
$$
 4\cdot10^6(1.5\cdot10^{-6}/11.2+7\cdot1.5\cdot10^{-6}/11.2^2)+.5<112/70 .
$$
Use intercept 4000112 on the box, since its coordinate one-norm is at most 70. This intersection contains every true feasible point in the box. The final vertices are strictly interior, so the segment argument applies to the true polytope even though (3) need not contain the original columns.

### Integer audit

The simple-polytope edge induction is [PL2's](../phase-035-alphabet/LOWER.md). This version walks the removed endpoints and stores reverse slots. Each crossing uses the six common old planes and the new one. Keys for the remaining edges hold five ordered old indices of eleven bits each. The code checks reciprocal slots, matches on the full key, the two incidences, absence of ties and all size guards. It fills the vacated slots by moving surviving tail entries and immediately repairing reverse links.

For $A=1250000$, $B=4010000$ the signed bound $5!A^4B<2^{127}$ suffices through degree five. Higher alternating minors are computed modulo $2^{192}$. The two relevant sign bounds $8!A^7 B$ and $7!A^6(B\cdot10^8+A\cdot1000000002)$ are each below $2^{191}$. Approximate grid suggestions at $10^{-8}$ are verified by exact minor comparisons within one unit. If the coarse plane test is within $7A$ units, exact signs decide. The final norm check at this grid has squared radius below 300, giving true squared radius below 301 at every vertex, hence throughout by convexity. The coordinate squares sum to less than $7\cdot10^{18}$ even before the guard. The score sum check uses ten times the absolute slope sum plus the absolute prices below $8\cdot10^{12}$ in integer units. Thus score calculations on the $10^{-6}$ truncated grid stay below the signed 64-bit limit.

The PL2 score synthesis error of $4\cdot10^{-6}$ per positive-part sum applies unchanged. Truncation moves each coordinate by less than $1.01\cdot10^{-6}$. Use
$$
 V=.024275446001691520
    +1.01\cdot10^{-6}\cdot .459196924588+4\cdot10^{-6}.
$$
The sum of positive parts is convex and so is bounded throughout by its largest vertex value with these errors added. Now $V>.023$ and $.805665766261+8V<.9999050446$. Equation (4) excludes every encoder with nine messages. The conclusion uses only necessary ET directions. The construction with ten is [ALT6](../phase-035-alphabet/ASSIGNMENT.md). The margin is an auxiliary trace gap. It is not an estimate of visibility or a prediction of an experimental count.
