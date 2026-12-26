# Why a ninth report cannot guarantee eight percent

## Record check

13 December 2026. Read the [question and extension](DESIGN.md), [brief](../../01-context/RESEARCH-BRIEF.md), [route register](../../05-meta-and-planning/ROUTES-INDEX.md) through 035-28, [claim ledger](../../05-meta-and-planning/CLAIMS.md), [PL1–3](LOWER.md), [ALG1–4](ORIENTATION.md), [QN1–2](../phase-032-three-packets/NINE.md), [SD1–3](../phase-033-single-shot/DUAL.md), [ST1–3](../phase-033-single-shot/TAILS.md), [phase review](bibliography/PRIORITY.md) and [calibration comparison](bibliography/DRIFT.md). Record and context searches covered a calibrated simplex, oscillation, rank-two updates, replacement laws, contamination and adversarial calibration. Earlier PL3 perturbs the incoming quantum state. Here a replacement can send the two outcomes of a binary test directly to **raw labels**, even when the encoder randomizes. This satisfies the reopening condition of 035-20. It adds constraints to 035-18 without fixing an anchor from 035-27. All matrices below act on the finite three-packet span or on finite label spaces.

## ALR1 · PROVED · Finding the extreme scores after recalibration

**Proposition.** Fix a row-stochastic encoder S including the dedicated rejection. Suppose nine reports succeed under the [design](DESIGN.md) at cost $C=1/\lambda$. For any nominal dual $D_j$ and normalized target projector P in the closed direction set, there is an allowed calibrated raw measurement with pulled-back scores $k'$ such that
$$
 g_j\ \ge\ \delta\left[\max_i k'_i+n_j\,\operatorname{osc}(k')\right],
 \quad g_j=C-1+3\,\mathrm{tr}(P D_j),\quad
 n_j=\mathrm{tr}((D_j)_-),\qquad \delta=1/2000. \tag{1}
$$
Here $n_j$ is the trace of the negative part, taken positively, and $\operatorname{osc}$ is maximum minus minimum. The law and the pair of raw labels in this bound can depend on j, P and S. A uniform guarantee must withstand every such choice.

**Proof.** By [QM2](../phase-032-three-packets/MARGINALS.md) and SD1 the grouped analysis map A, from Hermitian matrices to report vectors, must be invertible at every allowed calibration. Its inverse columns $D_l$ have trace one. For $K=(C-1)I+3P$, define the unique grouped scores $g_l=\mathrm{tr}(K D_l)$. They are nonnegative by SD1, with the factor C absorbing the visibility. This density identity is first obtained almost everywhere and then on the closed essential directions by continuity. Write $k=Sg$ on the raw labels. Use primes for the corresponding quantities **after** recalibration. No freezing of g is assumed.

Let E project on the negative spectral space of the nominal $D_j$. Put $w_l=\mathrm{tr}(E D_l)$, $\ell=Sw$ and let $u_i$ be the transpose of row i of S. Replace the raw POVM with probability $s\in[0,\delta]$ by the two-effect measurement sending $I-E$ to a and E to b. Each such mixture changes every state's raw law by at most s in TV. The grouped map becomes
$$
 A_s=[(1-s)I+s\{u_a\mathbf 1^t+(u_b-u_a)w^t\}]A .
$$
The bracket preserves coordinate sum and on the zero-sum subspace acts as $(1-s)I+s(u_b-u_a)w^t$. If $u_a\ne u_b$, its eigenvalue on $u_b-u_a$ is $1-s+s(\ell_b-\ell_a)$. This starts at one and cannot vanish by invertibility throughout the segment. Equal rows also give a positive denominator.

Among all ordered raw pairs, including rejection, choose one maximizing
$$
      \frac{k_a-k_b}{1-\delta+\delta(\ell_b-\ell_a)} .
$$
Take this perturbation at $s=\delta$. Evaluating the calibrated expansion of K on every nominal dual gives
$$
 g_l=(1-\delta)g'_l+\delta[k'_a-w_l\Delta],
 \qquad \Delta=k'_a-k'_b .
$$
After multiplication by S and subtraction of rows a and b, the maximizing ratio is exactly $\Delta$. For any other pair c,d, maximality gives
$$
 (1-\delta)(k'_c-k'_d)=k_c-k_d+\delta(\ell_c-\ell_d)\Delta
 \le(1-\delta)\Delta .
$$
Thus a and b attain the **recalibrated** extremes. Now $w_j=-n_j$ and $g'_j\ge0$ prove (1). The construction specifies one fixed raw POVM per test. It never observes the incident state, private coin or decoder choice. Merely maximizing the nominal score difference would leave a gap in this proof.

## ALR2 · PROVED · Converting the raw variation into half-spaces

**Lemma.** Let $H(h)$ be the traceless input from [QN1](../phase-032-three-packets/NINE.md), with real eight-vector h. Write R for the uneliminated row evaluating $3P$ in those coordinates and M for the nominal raw measurement, including rejection. For nonzero h,
$$
 \operatorname{osc}(k')\ \ge\
 \frac{|R_{1:8}h|}
      {\frac12\|M(H(h))\|_1+\delta\|H(h)\|_1/2}.
 \tag{2}
$$
Indeed $k'$ reproduces K on the perturbed raw law. Its pairing with a zero-sum vector is bounded by its oscillation times the vector's half one-norm. For this particular mixture, the unperturbed term costs at most the first denominator term and the replacement costs at most the second by trace-norm contraction. The latter coefficient need not suffice for arbitrary differences of calibrated laws. Also $\max k'\ge C+2$ and $\operatorname{osc}(k')\ge3$ by evaluating K on P and an orthogonal state.

Use $12.5\le C\le12.500001$. If $g_j<.1$, then $n_j\ge-\mathrm{tr}(P D_j)>3.8$. For any certified lower bound $\gamma(P)$ from (2) and the bound 3, put
$$
 \sigma(P)=\min\{.1,\ \delta(14.5+3.8\gamma(P))\}.
$$
Both cases give $g_j\ge\sigma(P)$. Eliminate the nominal rejection coordinate as in PL1. Every bright column y satisfies
$$
 -\bar R_{1:7} y\ \le\ C-1-\sigma(P)+\bar R_0 . \tag{3}
$$
The same price inequality applies to this smaller region. A positive result at visibility greater than .08 would also work at .08 by mixing the output with independent mixed-state samples. The argument includes deterministic and stochastic tables. It does not assume that each bright message can be selected at will.

## ALR3 · NUMERICAL · Strict trace contradiction

The [reviewed Python driver](checks/robust.py) and [integer kernel](checks/exact.c) give the following [receipt](experiments/robust.txt) from the phase folder with `python3 -I -S -B -W error checks/robust.py`. The upper limit below includes all stated errors.

| Quantity | Value |
|---|---:|
| Trace required by PL1 | 1 |
| Raw prices summed | .803408949385 |
| Largest positive-part score on the truncated grid | .02447595062816232 |
| Total absolute score coefficients | .459797917509 |
| Outward half-spaces | 450 |
| Vertices constructed including initial box | 3,610,192 |
| Vertices surviving | 1,312,800 |
| Upper bound for the right side of PL1 | **< .9992853751** |

Thus no nine-message table fixed before drift can guarantee .08. Even $C=12.500001$ is excluded with the same data by the outward margin below. In particular the supremum is at most $1/12.500001<.08$. The trace gap is a proof margin in an auxiliary inequality. It is not a measured probability or a visibility gap of that size.

### Enclosing the raw laws and directions

All search choices are frozen as integers or exact decimals. The [PL2 reconstruction](LOWER.md) applies to the same $10^{16}$ raw grid and $10^{12}$ price and matrix units. The code checks the matrix entrywise sum below three. Use its $4\cdot10^{-6}$ uniform error on each positive-part score in the box. For (2) take eight coordinate probes, the first minus fourth axis and sixteen recorded integer combinations. No spanning approximation is needed since each probe supplies a necessary condition. For each h use
$$
 \gamma_h=
 \frac{|\widehat R_{1:8}h|-6\cdot10^{-7}\|h\|_1}
      {\frac12\|\widehat M(H(h))\|_1+.00051\|h\|_1},
 \qquad \gamma=\max(3,\max_h\gamma_h).
$$
Hats mean calculated rows. The denominator includes all raw labels. Each of the eight traceless basis operators has trace norm at most $2(1.005)(1+.004)$ by QN1, the overlap bounds and the Gram norm. In detail the diagonal differences have matrix trace norm two before conjugation. Each real or imaginary off-diagonal pair costs two plus at most twice the corresponding overlap modulus for trace correction. The factor .00051 absorbs both $\delta(1.005)(1+.004)$ and half the [QN2](../phase-032-three-packets/NINE.md) column error $2.1\cdot10^{-9}$. No bound on the angle between a probe and P is needed. The computed shifts range from .02141634 to .04512301 with these rounded endpoints.

Of the 450 rows, 195 are spectral, 121 ordinary temporal, 47 additional temporal, 52 remote temporal, 28 spatial, six limiting temporal and one limiting spatial. The original finite grids and the temporal endpoint circle use PL2 conventions. Indices 24578 through 24781 also allow odd multiples of $\pi/2$ from $-203\pi/2$ to $203\pi/2$. Additional near-zero times use the exact decimals in the driver. The spatial circle starts at 47311 with endpoint ratio $41^{3/4}$ from ST3. In each circle the angle is $\pi$ times its zero-based offset divided by 1024. Either Fourier tail supplies these limiting phases. All finite time and position evaluations are in the dimensionless QM1 variables with opposite Fourier signs.

For remote indices $i=49814+40k+2m+b$ use
$$
 t=(2b-1)\pi\left(\mathrm{round}(2040/(m+1))+k/128\right),
 \quad 0\le k<128,\quad 0\le m<20,\quad b\in\{0,1\}.
$$
The remote amplitude comes from direct quadrature, independent of any asymptotic search. Use the PL2 degree-20 weights. For $|t|>320$ take $800\cdot24/d$ panels, where d is the largest power of two satisfying $d|t|\le320\cdot24$. Here d divides the sampled grid with an integral number of panels. On disks of radius $.018d/24$ the PL2 complex bound $10^7$ still holds. The width-to-radius ratio is at most $5/36$, giving integrated error below $2.31\cdot10^{-20}$ per amplitude by the PL2 formula. The phasor recurrence has at most 384000 steps. One step has argument at most .04 in magnitude and input error below ten fixed-point units at scale $10^{32}$, including reduction of the remote time by the grid spacing. The series and integer products cost below $10^3$ units per step. The accumulated error is below $6\cdot10^{-24}$. With total absolute integration weights below 2000, the original native template errors and integer weight rounding, $2\cdot10^{-18}$ per remote amplitude suffices. The finite-grid and endpoint errors retain the PL2 allowance $2\cdot10^{-13}$. The code checks amplitude-triple norm above $10^{-8}$ for remote rows and $10^{-5}$ otherwise. Hence the PL2 bounds $6\cdot10^{-7}$ on each unreduced coordinate and $1.4\cdot10^{-6}$ on each reduced coordinate hold here too.

### Exact clipping and margins

For each inequality (3), divide the seven coefficients by the computed $11.5-\sigma+\bar R_0>11$. Use the **same** lower bound on the shift in the true and approximate inequalities. Including the extra cost $10^{-6}$, the denominator error is at most $2.4\cdot10^{-6}$ and the numerator magnitude is below seven. After multiplying by $2\cdot10^6$, each coefficient errs by less than
$$
 2\cdot10^6(1.4\cdot10^{-6}/10.99+
 7\cdot2.4\cdot10^{-6}/10.99^2)<1 .
$$
Rounding to the nearest integer adds at most .5. The intercept 2000105 absorbs $7\cdot10\cdot1.5$ on the box of radius ten. As in PL2, zero satisfies the true constraints and the verified polytope lies strictly within the box, excluding feasible points outside by the segment argument.

Use [PL2's simple-polytope induction](LOWER.md) with seven active planes, checking every ambiguous incidence exactly. Normal coefficients are at most 615000 in magnitude and offsets at most 2001000. The degree-six bound $6!\,615000^5\,2001000<2^{127}$ allows signed 128-bit partial minors. Larger minors and tests use arithmetic modulo $2^{192}$. Signs agree with ordinary integers since both
$$
 8!\,615000^7\,2001000,\quad
 7!\,615000^6(2001000\cdot10^8+615000\cdot1000000002)
$$
are below $2^{191}$. Floating point proposes a point on a $10^{-8}$ grid. Exact minor comparisons enclose each coordinate within one such step. A plane residual outside $7\cdot615000$ grid units decides the side directly. Otherwise use the full determinant, rejecting ties. Final score coordinates truncate toward zero at $10^{-5}$, hence error below $1.001\cdot10^{-5}$. The checked aggregate integer magnitude below $8\cdot10^{12}$ keeps score sums within signed 64-bit range. Each vertex is enumerated by the induction, including intersections after all cuts. Convexity of the priced excess yields
$$
 .803408949385+
 8(.02447595062816232+1.001\cdot10^{-5}\cdot.459797917509+
 4\cdot10^{-6})<.9992853751<1 .
$$
This is a finite obstruction to the continuum task because each selected direction is necessary. Sufficiency on the full lines comes separately from [ACS1–3](SPECTRA.md) and [ALT6](ASSIGNMENT.md).
