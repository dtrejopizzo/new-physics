# What the modular record predicts per incident electron

## Record check

12 December 2026. Read the [entry](../../README.md), [guidelines](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [goal](../../05-meta-and-planning/05-GOAL.md), [routes through 014-20](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [previous decision](../phase-014-background-floor/FINAL-MEMO.md) and [design](DESIGN.md). Searched the project and [brief](../../01-context/RESEARCH-BRIEF.md) for Zak, separate marginals, uniform prior, van Trees, repeated copies, minimax loss, erasure, sampling and source off. [Z1](../phase-006-modular-reconstruction/RECONSTRUCTION.md), [JR17–JR18](../phase-012-joint-register/TRANSFER.md) and [CY4](../phase-013-charged-record/FRONTIERS.md) settle the representation, one-copy comparison and scaling with yield. The parent here is [BR2](../phase-014-background-floor/RECEIVER.md). The pulse and raw data are fixed by the [certificate](../phase-014-background-floor/experiments/certificate.txt) and [independent calculation](../phase-014-background-floor/DIRECT.md). The repeated-copy bounds and finite test below use this specified experiment.

**CITED.** The [prior comparison](../phase-012-joint-register/bibliography/TRANSFER-REVIEW.md) identifies the one-copy calculation in [Quadeer, Tomamichel and Ferrie, v3, §5](../../00-references/joint-simulation/1808.08984v3.pdf). Supplementary web searches on arXiv and journal records used groups of terms for isotropic qubit POVM, fixed measurement, minimax risk, mixed states, Fisher information, van Trees, Gill and Levit, Gassiat and Stoltz. Checked [Gassiat and Stoltz, v1, p. 2, (vT1) and Theorem 4](../../00-references/decision-count/2402.06431v1.pdf) for the Bayesian information inequality and its discussion of [Gill and Levit, Bernoulli 1995](https://doi.org/10.2307/3318681). Checked only the abstract of [Taherpour, Taherpour and Khattab, v1](https://arxiv.org/abs/2608.16840v1) on estimating a direction at known radius under Fisher losses. The calculation below uses squared error on the entire ball and a fixed classical output law. No claim of priority for these specializations. A full historical or citation-chain comparison is deferred. No new transducer is proposed.

## SE1 · PROVED · One-copy reconstruction including erasure

Use the spatial code of JR17, with the two normalized orbitals in adjacent cells of length L in vacuum. The joint observables are $X\bmod L$ and $P\bmod h/L$ from the commuting periodic unitaries of Z1. Momentum acts on $H^1(\mathbb R)$, position on $x\psi\in L^2$, and the kinetic energy is a quadratic form. Every code state obeys the mean energy ceiling $\hbar^2(2\pi/L)^2/(2m_e)$ by JR17. In its coordinates $u\in(0,1)$ and $\phi=LP/\hbar\bmod 2\pi$, write the direction in ordinary x,y,z order as
$$
 n=\big(2\sqrt{u(1-u)}\cos(\phi-\theta(u)),
        2\sqrt{u(1-u)}\sin(\phi-\theta(u)),1-2u\big).
$$
Here $\theta'(u)=16\sqrt{u(1-u)}$ and $\theta(0)=0$. The pushforward of $du\,d\phi/(2\pi)$ is uniform sphere probability $\omega$. Given n away from the two poles, recover $u=(1-n_z)/2$ and $\phi=\arg(n_x+i n_y)+\theta(u)$ modulo $2\pi$. The JR17 cumulative envelope is strictly increasing, so inversion gives the original within-cell position as well. Arbitrary assignments at the poles leave every input law unchanged.

Put $t=\eta q=0.8q$ and $v=0.133$. Take any feasible q. For a Bloch vector r the delivered law is
$$
 dP_r(n)=t(1+v n\cdot r)d\omega(n),\qquad P_r(\varnothing)=1-t .
$$
Write Z for n on reports and zero on failure. Spherical second moments give $E_r Z=tv r/3$, $E_r|Z|^2=t$ and Fisher matrix $J(0)=tv^2 I/3$ per incident copy. The total variation between antipodes $\pm e$ of unit radius is $tv\int|n\cdot e|d\omega=tv/2$. The best equal-prior success is $1/2+tv/4$, attained by the sign of $n\cdot e$ with a fair coin on failure.

For squared Euclidean Bloch loss let $R_N$ be the infimum over estimators from N independent delivered records of the supremum risk over the full ball. Under the uniform pure prior the posterior mean on one trial is $vZ/3$, including the null posterior mean zero. Completing the square makes this Bayes optimal. Its risk at r is
$$
 (1-2tv^2/9)|r|^2+tv^2/9 .
$$
The maximum equals the average over the prior. Hence $R_1=1-tv^2/9$. This includes $q=0$. Conditioning on a report alone would replace t by one and lose the incident-copy accounting.

The separate modular position histogram contains only $r_z$. The modular momentum histogram is uniform since $\int_0^1\sqrt{u(1-u)}e^{i\theta(u)}du=0$. Separate trials of either type, with no label pairing, cannot distinguish $\pm e_x$. Averaging the squared losses on that pair gives at least one for any estimate, and the zero estimate attains one on the ball for every N. The same conclusion holds at zero yield for the joint law. For positive yield the joint moments recover all components from repeated copies. The known encoding then fixes both canonical distributions. This comparison concerns separate **modular** histograms. The full canonical momentum distribution can retain coherences.

## SE2 · PROVED · A budget for independent repetitions

For $t>0$ set $J_0=tv^2/3$. For every $0<a<1/\sqrt3$,
$$
 \max\left\{(1-t)^N,\ 
 \frac{3}{\pi^2/a^2+N J_0/(1-3a^2 v^2)}\right\}
 \le R_N\le \min\left\{1,\frac{9}{Ntv^2}\right\}.
 \tag{1}
$$
On the all-failure event the uniform pure prior remains unchanged, giving the first lower bound. For the second take independent coordinates of r with common density $a^{-1}\cos^2(\pi x/(2a))$ on $(-a,a)$. This prior lies inside the ball, vanishes at the faces of the cube and has Fisher information $\pi^2/a^2$ in each coordinate by differentiation. The one-record information at r on axis j is
$$
 J_{jj}(r)=tv^2\int\frac{n_j^2}{1+v n\cdot r}\,d\omega
 =tv^2\int\frac{n_j^2}{1-v^2(n\cdot r)^2}\,d\omega
 \le\frac{J_0}{1-3a^2v^2}
$$
by antipodal averaging. The failure score is zero.

For clarity, apply the van Trees argument directly. Project estimates onto the closed ball without increasing squared error. Let S be the derivative in coordinate j of the log joint density of r and the N records. Use the product of Lebesgue measure and the N copies of sphere probability plus a null atom as dominating measure. The likelihood is smooth and positive on the cube, and the prior boundary terms vanish. Integrating by parts gives $E[(\hat r_j-r_j)S]=1$. The likelihood scores have conditional mean zero and independent repetitions, so $E S^2=\pi^2/a^2+N E J_{jj}(r)$. Cauchy–Schwarz, summing the three coordinates and bounding Bayes risk by maximum risk proves the lower bound, including biased estimators.

For the upper bound project $3\sum Z_i/(Ntv)$ onto the ball. Before projection its expectation is r and its mean squared error is $(9/(tv^2)-|r|^2)/N$. The zero estimate gives the other upper bound. Sending N to infinity and then a to zero proves
$$
 \lim_{N\to\infty}N R_N=\frac9{tv^2}.
$$
The same squeeze gives $N t R_N\to9/v^2$ for a sequence of yields with $Nt\to\infty$. The risk tends to one if $Nt\to0$. At fixed v a smaller positive q is obtainable from a larger one by independent thinning of each delivered report. Thus maximal feasible q minimizes $R_N$ for each N in this family. A background ceiling may restrict the available q. Thinning preserves the target response at the decreased yield but need not minimize its source-off cost.

## SE3 · NUMERICAL · Predicted rates at the selected pulse

Substitute the [SA2–SA3](ALLOCATION.md) bounds and [enclosed yields and costs](experiments/spatial.txt) into SE1 and (1). The first column is a fraction of the reference yield. The second is the probability of reporting on any incident code state. The third is the minimum probability of reporting when the extra electron is absent.

| q | t | Source off | Equal-prior antipode success | One-copy risk |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0.5 | 1 |
| 0.45 | 0.36 | 0.33407977 | 0.51197000 | 0.99929244 |
| 0.60 | 0.48 | 0.44612275 | 0.51596000 | 0.99905659 |
| 0.75252583… | 0.60202067 | 0.56412544 | 0.52001719 | 0.99881676 |

At the endpoint $J_0$ is about 0.00354971. With a million independent copies and $a=1/2$, (1) places the squared minimax risk between 0.0008248 and 0.0008452. For root mean squared Bloch error at most 0.1 the projected mean suffices at 84,514 incident copies there, or 141,331 at $q=0.45$. These counts concern the continuous record. They assume independent identical copies, exact decoding and calibration, and include all failures.

At the same central report mass as the complete temporal record, $t=0.4478144848\ldots$, the spatial optimum gives about 0.41557155 off, versus [0.36951172](../phase-014-background-floor/RECEIVER.md) for the temporal task. The target distributions differ and the temporal reporting probability varies with the logical state. Matching just the centre does not match every input or inference loss.

## SE4 · PROVED · Two decoders with the same spatial signal

Choose $q=0.45$ after inspecting the branches. It lies on the first branch of [SA3](ALLOCATION.md) and permits a second full-law decoder with no use of 101 or 011. Keep the same hardware in both arms. Use the [BF1 coordinates](../phase-014-background-floor/FIXED.md) of the BR2 raw rows in the order $w,x,z,y$. The basis in the first three coordinates consists of F for 111, C for 100 plus 010, G for 001. A denotes 110, B denotes 101 plus 011. Let $f,c,g$ be the dual forms, evaluated at $X=(1,vn_x,vn_z)$ unless an argument is shown, and let $(a_f,a_c,a_g)$ and $(b_f,b_c,b_g)$ be their values on A and B. Use densities with respect to $t\,d\omega$. For the A density a and the mean B density b take
$$
 \begin{aligned}
 \text{Optimal}\quad
 &a=\left[\frac{b_g f-b_f g}{a_f b_g-b_f a_g}\right]_+,\qquad
 b=(f-a_f a)/b_f,\\
 \text{Rival}\quad
 &a=[g/a_g]_+,\qquad b=0 .
 \end{aligned}
$$
In either case the F, mean C and G densities are
$$
 p_F=f-a_f a-b_f b,\quad p_C=c-a_c a-b_c b,\quad p_G=g-a_g a-b_g b.
$$
Split B and C into their individual rows as in BF1 by factors $1\pm v n_y/H$, with $H=b_y b+c_y p_C$, where $b_y,c_y$ are twice the y components of 101 and 100. Use plus for those two words. The [directional checks](experiments/spatial.txt) apply to the optimum. For the rival, on $g\ge0$ the F,C,G densities are $f,c,g$, and on $g<0$ they are $f-a_f g/a_g,c-a_c g/a_g,0$. The first four positivity margins and the transverse margins for both C forms suffice. Every density is nonnegative. The projected identity is exact and the pair differences supply $v n_y$. The remaining capacity goes to failure and 000 always fails. These constructions use neither the preparation nor the source flag.

For an electronic check define an event E on the full record. If a label is delivered, accept E with probability $(1+n_x)/2$. On failure E is false. Its incident probability is $t(1+v r_x/3)/2$. To compute the two cumulative probabilities given word i with density $k_i$, use
$$
 P(E\mid i)=\frac{t}{2}\int(1+n_x)k_i\,d\omega,\qquad
 P(\mathrm{report}\mid i)=t\int k_i\,d\omega .
$$
The odd parts from the paired rows cancel under $n_y\mapsto-n_y$. For a linear form h the two integrals of $h(X)$ and $n_x h(X)$ are $h_0$ and $v h_x/3$. For either truncated form $[h(X)]_+$ in a, let $\rho=v\sqrt{h_x^2+h_z^2}$ and $d=-h_0/\rho$. The [two enclosed forms](experiments/spatial.txt) satisfy $|d|<1$. Their integrals are
$$
 \int[h(X)]_+d\omega=\rho(1-d)^2/4,\quad
 \int n_x[h(X)]_+d\omega=v h_x(2-3d+d^3)/12 .
$$
Indeed the polar component along $(h_x,0,h_z)$ is uniform on $[-1,1]$ and the transverse conditional mean vanishes. Integrate the linear and quadratic polynomials from d to one. This also checks the report capacities using only the zeroth moments.

**NUMERICAL SE4a.** The [outward calculation](checks/spatial.py) gives the following strict upper cutoffs in units of $2^{-20}$, rounded to nearest. Each ordered pair gives E and any report. The greatest rival load is about 0.93564 at 001. The greatest optimal load is about 0.78791 at each of 101 and 011. The explicit positive margins and capacities validate the two decoders at this q.

| Word | Optimal | Rival |
|---|---:|---:|
| 111 | (0, 0) | (338218, 828133) |
| 110 | (90613, 119259) | (25227, 27024) |
| 101 or 011 | (294098, 826181) | (0, 0) |
| 100 or 010 | (300666, 459293) | (374851, 644432) |
| 001 | (171729, 556826) | (307849, 981093) |
| 000 | (0, 0) | (0, 0) |

## SE5 · CONDITIONAL · Three electronic preparations and a rejection rule

Use the temporal electron source of [JT1](../phase-012-joint-register/JOINT-TARGET.md) and pulse TABLE with third transmission 0.491479, the other two 0.8, 100 ps aperture, 112 GHz pole and joint command RMS below 1.999633. Keep the same phase clock, fixed orientation, empty reset memory, sharp zero-temperature sea and all terminal occupations. Randomly interleave the two incident superpositions $(1,\pm1)^t/\sqrt2$ and the otherwise identical source-off trials, hiding preparation identity from the decoder. These are the x poles. Log all triggers including 000. Apply both tables to each raw word, with one independent uniform integer from 0 through $2^{20}-1$ per table per trial. Below the first cutoff report E, between cutoffs report another label category, and otherwise report failure. A single uniform draw per table keeps E inside the report event. Both tables are fixed before unblinding.

| Input | Optimal E | Optimal report | Rival E | Rival report |
|---|---:|---:|---:|---:|
| $+x$ | 0.18798 | 0.36 | 0.18798 | 0.36 |
| $-x$ | 0.17202 | 0.36 | 0.17202 | 0.36 |
| Off | 0.16811942 | 0.33407977 | 0.17325296 | 0.34891414 |

These are the ideal probabilities, with the off entries quoted to eight decimals. Compare against the unrounded [intervals](experiments/spatial.txt). For each event and input the digital shift is at most $2^{-21}$ by normalization of the word law. Allow at most 0.0005 additional absolute systematic error per cell, independently validated for preparation, timing, nuisance excitations, reset, transfer calibration, charge confusion and randomization together. Assume independent stationary trials within each input. With one million trials per input, three million in total, the [bounded Bernoulli argument](../phase-011-temporal-aperture/ELECTRON-TEST.md) bounds the probability of any of the twelve sampling errors exceeding 0.0025 by $24e^{-12.5}<0.00009$. The two outputs from the same shot may be correlated. The union bound requires no independence between them.

Reject the calibrated model if any frequency differs from its ideal prediction by more than 0.00301 or if 000 ever produces a report. For the two separate positive tests require the measured x contrast in E in each arm and the rival-minus-optimal off report difference each to exceed $2(0.00301)$. The predicted contrasts are 0.01596 and about 0.01483437 respectively. Each exceeds $4(0.00301)$, so both tests pass even after adverse shifts within the stated allowances. Scrambling the reported azimuth independently and uniformly removes the x contrast while preserving the two modular histograms. The predicted E contrast tests the dependence of the joint labels. The off comparison tests a different aspect of the receiver.

This firmware tests two nested events. It cannot certify the continuous record, two-score optimality, the smaller gap to an integrated relaxation or the full minimax guarantee. A further raw calibration should use the [six incident poles](../phase-014-background-floor/experiments/direct.txt), check the failure law and test phase drift and conditional decoding separately. Such additional tests need their own sampling allowances. No trial data or reset rate are available. A finite pole alone gives no repetition rate.

The spatial and temporal isometries encode the same logical state in distinct experiments. The tables act on the temporal occupation words and simulate statistics of the spatial record. Direct spatial readout would require the JR17 preparation, cell alignment and analyzer with separate resource accounting. The calculation assumes no physical converter. Access to the raw word or the random seed changes the inference experiment. The off probability is a control on trials without the extra electron. It does not identify which on-source labels came from the sea or establish a sharp joint readout of canonical position and momentum.
