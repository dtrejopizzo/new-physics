# Two electronic contrast checks at fixed reporting cost

## Record check

12 December 2026. Checked the [design](DESIGN.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [routes through 018-14](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [brief](../../01-context/RESEARCH-BRIEF.md), [BR2](../phase-014-background-floor/RECEIVER.md), [SE4–SE5](../phase-015-spatial-scores/ELECTRON.md), [HP4](../phase-018-receiver-dependence/PARITY.md), [RO1–RO5](OPTIMUM.md), [interval calculation](checks/precision.py) and [receipt](experiments/precision.txt). Project and context searches covered occupation words, grouped events, sign contrasts, null probabilities, digital cutoffs, scrambling and simultaneous sampling errors. The optimal four-label laws change the observable tests in routes 015-15 and 018-13. See the [phase bibliography](bibliography/) for comparisons. The settings and tolerances here were chosen after inspecting the model, before any laboratory data. No measured rates or priority claim.

## RE1 · PROVED · What the two event contrasts measure

Use the same BR2 receiver and the four-label kernels of [RO3](OPTIMUM.md). The two columns below are alternative classical interpretations of a raw occupation word. Both act on the temporal electron source encoding one logical qubit. The spatial column simulates the logical effects of a modular measurement. The temporal column simulates the optimized aperture analyzer. Neither requires a change in capture pulses. Compare each at the same center mass $t=t_0=0.4(G_{11}+G_{33})$ and $v=0.133$. Use x,z,y order, with $y=(0,0,1)$. Let A be the event of any report and E the indicated subset of A.

**Spatial.** Use $n_0,\ldots,n_3$ of RO1, with $\hat h$ the positive normalized planar gradient of h and $f=(\hat h_z,-\hat h_x,0)$. The labels are $-\hat h$ followed by the three directions at azimuths $0,2\pi/3,4\pi/3$ in the $f,y$ plane, each with axial projection $1/3$. Choose $E=\{0,3\}$. The two preparation poles are $\pm q_S$, where
$$
 q_S=\frac{n_0+n_3}{|n_0+n_3|}
     =-\frac{\hat h}{\sqrt3}-\frac f{\sqrt6}-\frac y{\sqrt2}.
$$
Numerically $q_S\simeq(-0.69134932,-0.14844565,-0.70710678)$. Use $m_S=0$ and $\kappa_S=v/\sqrt3$. This direction tests a tetrahedron edge pair. It differs from the laboratory y axis.

**Temporal.** Use $m_T=a e$, $d=(e_z,-e_x,0)$ and $b=\sqrt{v^2-a^2}$ of RO2. The four vectors are $p_j=m_T+b(\sigma d+\lambda y)/\sqrt2$ in sign order $(-,-),(-,+),(+,-),(+,+)$. Choose $E=\{1,3\}$, the positive $\lambda$ labels. Use $q_T=y$ and $\kappa_T=b/\sqrt2$. The preparations are the two spinors $(1,\pm i)^\top/\sqrt2$ on the original rails. For either column a unit pole $r$ here can be prepared in the same phase convention with spinor
$$
 \left(\sqrt{(1+r_z)/2},\ (r_x+i r_y)/\sqrt{2(1+r_z)}\right)^\top .
$$

Write $m,q,\kappa$ for the chosen column. The four successful effects are $t(I+p_j\cdot\sigma)/4$, with $p_j=v n_j$ in the spatial column. The sum on E has scalar coefficient $t/2$ and vector coefficient $t(m+\kappa q)/2$. Since $q\cdot m=0$, the unconditional rates on the two poles are
$$
 P_\pm(A)=t,\qquad P_\pm(E)=t(1\pm\kappa)/2,\qquad
 P_+(E)-P_-(E)=t\kappa .
$$
The two labels in E have positive projection on q and the other two have negative projection. Failure has equal probability on the two poles. Thus the E contrast equals the total variation of the full ideal laws on this particular pair. Equal-prior success is $(1+t\kappa)/2$. The null may be assigned either sign in this decision and stays recorded as failure.

**Placebo.** Keep A exactly as obtained on each window. On a report replace membership in E by an independent fair bit, and on failure set the replacement event $E_0$ false. This preserves every raw word's report probability and even the realized report count, including on the separate off control. It predicts $P(E_0)=P(A)/2$ and zero contrast on the indicated poles. The placebo still conveys whatever state information is present in A on other inputs.

## RE2 · NUMERICAL · A nested integer implementation

Use the [24-bit cutoffs](experiments/precision.txt). For each column use one independent uniform integer $U\in\{0,\ldots,16777215\}$ per trial. In a row with cutoffs $(l,h)$ report E if $U<l$, another successful category if $l\le U<h$, and the single null if $U\ge h$. Thus $A=\{U<h\}$. The value 16777216 is the full-scale endpoint and must be representable as a cutoff. Generate the placebo bit separately.

| Word | Spatial $(l,h)$ | Temporal $(l,h)$ |
|---|---:|---:|
| 111 | (1397748, 2881297) | (7457827, 14915654) |
| 110 | (0, 0) | (0, 0) |
| 101 | (7036671, 16777216) | (10196027, 16777216) |
| 011 | (11636364, 16777216) | (6581189, 16777216) |
| 100 | (2620126, 9679663) | (5857432, 9172756) |
| 010 | (4033451, 9679663) | (3315324, 9172756) |
| 001 | (9231861, 9806864) | (2557119, 5114238) |
| 000 | (0, 0) | (0, 0) |

For reproduction let $K_{ij}$ be the conditional probability of full label j given word i. In RO3 split the paired words **within** each rule before mixing, then multiply by $t/4$. Round $2^{24}\sum_{j\in E}K_{ij}$ and $2^{24}\sum_j K_{ij}$ to nearest integer. The program verifies strict inclusion in each rounding interval. The two thresholds are cumulative, so a single draw respects nesting at every word.

The table below gives reference probabilities per original trigger, rounded to eight places. Off means no added electron. The ideal off E rate is $\sum_i s_i\sum_{j\in E}K_{ij}$ with the [BR2 off probabilities](../phase-014-background-floor/experiments/certificate.txt). The off A rates are the prices in RO4. Multiplying the integer cutoffs divided by $2^{24}$ by those same off probabilities gives digital E rates about 0.210715719 and 0.184728706 and digital A rates about 0.414515996 and 0.369457412.

| Column and preparation | E | Any report A | Placebo $E_0$ |
|---|---:|---:|---:|
| Spatial $+q_S$ | 0.24110054 | 0.44781448 | 0.22390724 |
| Spatial $-q_S$ | 0.20671395 | 0.44781448 | 0.22390724 |
| Spatial off | 0.21071572 | 0.41451599 | 0.20725800 |
| Temporal $+q_T$ | 0.23812671 | 0.44781448 | 0.22390724 |
| Temporal $-q_T$ | 0.20968778 | 0.44781448 | 0.22390724 |
| Temporal off | 0.18472870 | 0.36945741 | 0.18472870 |

For every raw distribution, rounding shifts the probability of E or A by at most $2^{-25}$ by normalization. It shifts $P(E_0)$ by at most $2^{-26}$ and the difference of two E probabilities by at most $2^{-24}$. The category $A\setminus E$ alone can incur both cutoff errors. All ideal rates include failures in the denominator.

## RE3 · CONDITIONAL · A simultaneous rejection rule

Fix the calibration, axes, firmware, sampling plan and allowances in advance. Use the [BR2 pulse table](../phase-014-background-floor/checks/certificate.py) with 100 ps aperture, 112 GHz control pole, transmissions $0.8,0.8,0.491479$, reset to empty memory, a common phase standard and the modeled filled sea. Blind the decoder to preparation and source status. Randomly interleave one million independent stationary shots **per preparation** for the four poles and off, five million triggers total. Log every word, including 000. Run both columns on stored words with independent draws. For each column score its own two poles and the shared off sample. Raw logs and internal draws are for calibration only. Do not combine the two columns into an estimator.

For each of the five preparations check all eight raw frequencies against $w_i+d_i\cdot r$ or $s_i$ on off trials from the [word table](../phase-014-background-floor/experiments/certificate.txt). Check the 18 rates in RE2 as well. These are 58 Bernoulli frequencies. With the [Hoeffding bound](../phase-011-temporal-aperture/ELECTRON-TEST.md) and a union bound, the probability that any frequency departs from its actual stationary mean by more than 0.00245 is at most
$$
 116\exp[-2(10^6)(0.00245)^2]<0.000710.
$$
Independence between frequencies is unnecessary. Require an independently justified systematic error of at most 0.00020 per probability from preparation, timing, leakage, sea, reset, drift within the stationary model, charge classification and randomization together. Add the rounding bound and at most $5\cdot10^{-9}$ for displayed probabilities. Use $\Delta=0.00266$ as the absolute per-frequency allowance.

* Reject the calibrated model if any checked frequency differs from its prediction by more than $\Delta$. Check the deterministic firmware rules separately on the logged words. A report on 000 or 110, a failure on 101 or 011, or any change of A under the placebo invalidates the implementation.
* For each column subtract the rate at $-q$ from the rate at $+q$. Require this contrast above $2\Delta$ for E and within $\pm2\Delta$ for the placebo. Require each E contrast minus its placebo contrast above $4\Delta$. The ideal E contrasts are 0.03438659 and 0.02843893. Each exceeds $8\Delta$, so the control remains separated under adverse errors within the individual allowances.
* Require the measured spatial off A rate minus the temporal one above $2\Delta$. Its ideal value is about 0.04505859, above $4\Delta$. For the common 0.42 ceiling require each measured off A rate plus $\Delta$ at most 0.42. Even $0.414515992+2\Delta<0.42$. These tolerances do not resolve both tighter caps of 0.416 and 0.370.

Violation of independence, stationarity or the systematic bound removes this probability guarantee. No achieved hardware tolerance or experimental run is claimed. The binary grouping checks one directional contrast and the any-report cost. A grouped record alone has at most three outcomes including the null, so its effect vectors cannot span all three Bloch directions. It cannot validate the global reconstruction precision of the four-label experiment. The rounding analysis bounds event probabilities only. It does not certify the full conditional law, the exact mean effect or compliance with the visibility ceiling of each separately rounded label.
