# Five coherent capture levels after the common response

## Record check

13 December 2026. See the [decision](../03-research/phase-039-training-cost/DESIGN.md#passive-transfer-and-a-finite-memory-control) and register through 039-257. Start from [GDT1–8](CROSS-TANGENTS.md), [the operational goal](../05-meta-and-planning/05-GOAL.md), [the brief](../01-context/RESEARCH-BRIEF.md) and [the register](../05-meta-and-planning/ROUTES-INDEX.md). Compare the one-body fermionic implementation [M13](../03-research/phase-003-fermionic-readout/CAPTURE.md), the zero-Hamiltonian inverse [DR1–3](../03-research/phase-005-detector-response/CAPTURE.md), the many-level version [CD1](../03-research/phase-013-charged-record/DRIVE.md), [the 022 three-level register](../03-research/phase-022-positive-kernels/READOUT.md), [the 029 interface](../03-research/phase-029-finite-collection/INTERFACE.md) and [QM1](../03-research/phase-032-three-packets/MARGINALS.md). The inverse dynamics already exist in the project. The questions here are whether those dynamics can implement the five GDT modes with priced controls and a filled input line, and what comparison survives without a separate loss flag.

Keep GDT6's eight signed preparations, base, two tasks, bounded scores, normalization factors and sum convention. In particular the task can be known before the readout or announced after a single classical report. No conditioning on successful capture is allowed. With no herald the apparatus is permitted a fixed score even on an empty record. The comparison uses this permission on **both** sides. Below, blank means no storage occupation, while pole failure means that the excess electron left in the inaccessible arm. These events differ.

## GCP1 · PROVED · What the empty record can contribute

Suppose the accessible output is the positive-frequency transmitted field of the GDT4 pole with unitary loss dilation, together with a fixed uninformative environment. For a unit input $v$ the excess output is the direct sum of $|Kv\rangle\langle Kv|$ and a vacuum sector of weight $1-\|Kv\|^2$. There is no access to the other arm. A stationary filled edge realizing this decomposition is given below. Grant any measurement on this output, including a private ancilla, followed by a single classical report. Labels may be refined freely in an upper bound. For each task use the GDT6 scores $|b_{jl}|\le2$ on all labels, including any blank. Retain the weighted sum of the two signed probabilities minus the baseline quadratic penalty.

Write $r_j=\Re\langle f,\chi_j\rangle$. Since $N_{j+}-N_{j-}=4r_j$ and both unnormalized transmitted norms squared are $2p$, the failure branch contributes at most
$$
 \Omega=\sum_{j=1}^4\max_b\{2r_j b-(1-p)b^2\}
       =\sum_j r_j^2/(1-p).
$$
Indeed one may separately optimize over the vacuum sector and each score, since the state is block diagonal. With the GDT4 real Gram G and its normalized Schur complement A, the amplitude directions have $r_j=-G_{0j}/(G_{00}\sqrt{A_{jj}})$, the phase directions have zero r. This follows by substituting the projected derivative into $\chi_j$ and using $\Re\langle f,\partial_j f\rangle=0$. The [checker](pole.py) verifies $\sum r_j^2<4(1-p)^2$. Thus $b_{j0}=r_j/(1-p)$ respects the cap. The one-particle branch gives exactly the GDT6 support, by the same completion of squares. A separate vacuum word and the five successful words suffice.

Consequently the sharp full-waveform benchmarks in sum units are
$$
 \begin{array}{ll}
 .036711474<\Omega<.036711475,\\
 2.518020391<pX_{\rm late}+\Omega<2.518020392,\\
 2.593800456<pX_{\rm early}+\Omega<2.593800459.
 \end{array}
$$
Here $X_{\rm early}$ sums the two separate optima. Early and late access both benefit. In particular the common ceiling with unrestricted blank reporting is higher than the GDT7 threshold 2.515. A no-click word forced to score zero can justify the old comparison only if a physical loss cannot be freely translated into a scored label. The GDT test has a fixed rejection channel, whereas this comparison grants access to the vacuum event.

## GCP2 · PROVED · A causal pole on two filled rails

Work in $s=t/t_0$ with $t_0=\hbar/E_0$ and the $e^{-ius}$ convention. Assume a coherent energy-preserving, flux-normalized interface mapping the positive-momentum guide into one spin-resolved chiral rail with the stated spectral phase. This is needed to transfer the two preparation families. No additional time detector is put before that interface. Use the wide-band, number-conserving linear model of M13. Both independent rails have the same sharp zero-temperature Fermi edge at zero and carry no other signals. Add one unit orbital strictly above zero on the first rail. These are gauge-invariant quasifree states with one-particle covariance the filled projector plus an orthogonal rank-one projector. All line formulas below act on square-integrable amplitudes, with the corresponding canonical anticommutation relations (CAR) implemented on smeared modes.

Use one auxiliary storage level c, inputs $y_1,y_2$, and through outputs
$$
 c'=-2c+\sqrt2(y_1+y_2),\qquad z_l=y_l-\sqrt2 c .
$$
Pass only $-z_2$ to the analyzer. The derivative of the storage norm squared equals incoming minus outgoing flux. On the stationary full line $c(s)=\sqrt2\int_{-\infty}^s e^{-2(s-v)}(y_1+y_2)(v)\,dv$. The transfer from rail one to the observed line is $2/(2-iu)=K(u)$. The two-port matrix before the output sign is identity on the antisymmetric combination and multiplies the symmetric one by $1-4/(2-iu)$ of modulus one. Thus both filled inputs are essential to this particular proof of an unchanged sea. The stationary output covariance on the observed rail is exactly
$$
 P_-+|Kv\rangle\langle Kv|
$$
with $P_-$ the negative-frequency projection. The sea has a fixed state, the positive sector has the GCP1 one-electron or vacuum state, and there is no cross covariance. This gives the same predictions on the CAR algebra by Wick expansion. It avoids attributing an ordinary finite-particle vacuum vector to an infinite sea.

**Finite start.** Let $I=[-25000,25000]$. Use an empty independent c, open both couplings from zero to $\sqrt2$ on $[-25011,-25010]$ with multiplier $\rho(x)=3x^2-2x^3$ in elapsed time x, keep them open through I, then reverse the ramp over one unit. In the ramps the damping is $2\rho^2$. The storage at $s_0=-25010$ is a normalized mode of the initial storage and the inputs through $s_0$, by the passive equations. Its real weights are nonnegative by integration of the scalar evolution. The stationary storage there is another such mode with nonnegative real weights, hence the two have overlap $\gamma\in[0,1]$.

For all measurements restricted to the observed rail in I the finite start costs at most $e^{-20}$ TV. To prove this, the two input embeddings of the observed segment are isometries by the flux identity and backward solution. They agree except for the replacement of the mode at $s_0$, with output coefficient $h_0(s)=\sqrt2 e^{-2(s-s_0)}$ on I. Its norm squared is at most $e^{-40}/2$. Hence the embeddings coincide on the complement of $h_0$. Their unit images of $h_0/\|h_0\|$ have real overlap $1-(1-\gamma)\|h_0\|^2$. The rotation taking one image to the other and fixing the common complement has distance from identity at most $\sqrt2\|h_0\|\le e^{-20}$. Its second quantization on the affected two modes has the same distance, since it is identity on vacuum and on double occupation by determinant one. The even two-mode unitary implements the rotation on the CAR algebra including all other modes. For any initial state the probability change for any event is bounded by that distance, by the pure-vector bound in a state representation or purification. This proves the uniform claim, also for the filled sea. Neither warm-up output nor final cavity contents may be inspected. Closing after I cannot affect the record.

## GCP3 · PROVED · Scalar capture on the prepared span

Write $g=(g_1,\ldots,g_5)$ for an orthonormal row of temporal analysis modes on the entire line in the transmitted GDT4 span. Use the early or common optimal analyzer of GDT6. All these modes have spectral support in $[.01,1]$. The time convention uses the unitary Fourier transform. Taper with $0\le h\le1$ equal to one for $|s|\le20000$, zero outside I and
$$
 h(s)=35x^4-84x^5+70x^6-20x^7,\quad x=(25000-|s|)/5000
$$
on each transition. Its polynomial derivative is $140x^3(1-x)^3$. Put
$$
 L=\int h g^\dagger g,\quad M=\int h^2g^\dagger g,\quad
 q=.998,\quad R(s)=\sqrt q\,L^{-1}h(s)g(s)^\dagger .
$$
By the GDT7 derivative bound on the same full span, $\epsilon=(250/20000)^2$ gives $(1-\epsilon)I_5\preceq L\preceq I_5$. Compression of multiplication by h gives $L^2\preceq M\preceq L$ by inserting the projection onto the span. Consequently
$$
 \int Rg=\sqrt q I_5,\qquad
 qI_5\preceq E=\int RR^\dagger\preceq q L^{-1}\preceq(1-\delta)I_5,\quad
 \delta=1-q/(1-\epsilon)>.001844.
$$
Thus every transmitted control amplitude is read in its original analyzer coordinates times $\sqrt q$. The taper does not impose an additional GDT7 tail charge. The inversion of L is fixed using the full known span before any data. It does not require knowing which input was launched.

## GCP4 · PROVED · Five passive levels and finite control prices

Use five initially empty storage levels with zero internal Hamiltonian, complex couplings b and a scalar input y from GCP2. With primes denoting dimensionless time derivatives, use
$$
 x'=-bb^\dagger x/2+b y,\qquad y_{\rm out}=y-b^\dagger x.
$$
Prescribe b offline by the CD1 inverse
$$
 D(s)=I_5-\int_s^{25000} RR^\dagger,\quad
 W'=\tfrac12 RR^\dagger W^{-\dagger},\quad W(25000)=I_5,\qquad b=W^{-1}R.
$$
This separate GDT comparison uses a different target transmission from the fixed $4/5$ in Paper 02 and phase 005. It does not revise those results. Differentiation gives $WW^\dagger=D\succeq\delta I_5$, proving bounded continuation and uniqueness. Since $(Wx)'=Ry$, the terminal stored input contribution is exactly $\int R y$. The initial storage term supplies the vacuum remainder. Flux conservation and substituting $y=y_{\rm out}+b^\dagger x$ in the backward problem give a number-preserving one-body unitary, hence the specified CAR transformation. The forward network is causal. Each setting uses one predetermined multicomponent coupling, with no data-dependent switch.

Let $w=\|b\|^2$ and give each quadrature a separate drive pole of dimensionless time $\theta=10/112$, with command $u_c=b+\theta b'$. This pole controls b and differs from the signal filter K. Both endpoint values of b vanish. The CD1 identities give
$$
 m=\int w=-\log\det(I_5-E),\quad
 C_b=\int\|b'\|^2=\int R'^\dagger D^{-1}R'-\tfrac14\int w^3,\qquad
 \int\|u_c\|^2=m+\theta^2 C_b .
$$
Indeed $w=(\log\det D)'$ and $W^{-1}R'=b'+wb/2$, whose squared cross term integrates to zero. The last integral is the **squared** joint drive price in the unit-aperture convention of CD1. Changing time to the unit interval rescales amplitudes by $\sqrt{50000}$ and the pole time by $1/50000$, preserving the integral.

By Plancherel $\int\|g'\|^2\le5$. Bessel on the common spectral band gives $\|g(s)\|\le1/\sqrt{2\pi}<.4$ and $\|g'(s)\|\le1/\sqrt{6\pi}<.231$. Use $\sqrt q/(1-\epsilon)<1$ and $\sup|h'|<.00044$. Then
$$
 31<m<31.5,\quad C_b\le 5(1+.00044)^2/\delta<2715,\quad
 \|u_c\|_{L^2}<7.30,\qquad \sup\|R'\|<.232 .
$$

For a peak bound retaining the causal order, fix a unit vector a and $z=|a^\dagger R(s)|$. With $B=.232$ the preceding amplitudes are at least $(z-Bt)_+$ at time $s-t$ until this cone reaches zero. The cone fits since R vanishes at the opening. Hence $a^\dagger D(s)a\ge\delta+z^3/(3B)$. Maximizing the quotient in a and then z,
$$
 w=R^\dagger D^{-1}R\le\max_{z\ge0}\frac{z^2}{\delta+z^3/(3B)}
 =\frac{(6B)^{2/3}}{3\delta^{1/3}}<3.4 .
$$
This gives $\|b\|<1.85$ and $\|u_c\|<2.62$ from $\|b'\|\le B/\sqrt\delta+w\|b\|/2$. The bound controls instantaneous escape, beyond the integrated command price.

## GCP5 · PROVED · Leakage across the Fermi edge and the charge law

At the stationary pole the five-level covariance is $B_-+v v^\dagger$, where $v=\int R K f_{\rm in}$ uses the temporal representation of the transmitted input and $B_-$ is the captured filled-sea covariance. Empty initial storage and linear fermionic propagation are required. Write $P_J$ for spectral projection on $J=[.01,1]$. The sum of the negative-band squared norms of the five capture gates is bounded by
$$
 b_-=\mathrm{tr} B_-\le \frac{q}{(1-\epsilon)^2}\|P_- h P_J\|_{\rm HS}^2
 \le\frac{1}{2\pi}\int_{.01}^\infty (t-.01)|\widehat h(t)|^2\,dt .
$$
The first step uses the orthonormal columns of the analysis span and the operator bound on $L^{-1}$. The second uses the frequency kernel $\widehat h(\omega-\nu)/\sqrt{2\pi}$ and integrates over $\nu\in J,\omega<0$ at fixed difference, using reality of h. No independent factor of five is needed.

The first three derivatives match at each seam. The fourth weak derivative has squared integral $201600/5000^7$ by direct polynomial integration over both ramps. On $t\ge a=.01$ the ratio $(t-a)/t^8$ peaks at $8a/7$. One half of the eighth spectral moment lies at positive frequencies. Thus
$$
 b_-\le\frac{201600}{4\pi\,50^7}\frac{7^7}{8^8}<1.01\cdot10^{-9}.
$$
Measure the five occupations simultaneously. Send singleton j to word j, empty and every multiple occupation to word zero. For the reference distribution with no sea send j with probability $|v_j|^2$ and zero otherwise. For a subset of bright labels the actual probability differs from its reference by the trace of the corresponding sea diagonal minus the expected number in the subset on multiple occupations. For total number N and covariance $C=B_-+vv^\dagger$ the multiple-occupation correction is bounded by
$$
 \mathbb E[N(N-1)]=(\mathrm{tr}C)^2-\mathrm{tr}(C^2)
 \le b_-^2+2b_- .
$$
This follows from the two-by-two minors by fermionic Wick expansion and $\|v\|\le1$. Taking complements handles every subset containing word zero. The TV error compared to the vacuum calculation is therefore at most $b_-^2+2b_-$. Adding the finite start of GCP2 costs in total less than $4.2\cdot10^{-9}$ on each control. In particular the sea is neither subtracted shot by shot nor silently discarded. The model requires simultaneous occupations without strong mutual blockade or first-click stopping.

## GCP6 · PROVED · A cost obstruction for any passive storage-only readout

Keep the upstream pole and the gate. Allow any finite number of initially empty storage levels, internal number-preserving rotations, time-varying linear Markov couplings to the observed rail and unused fresh input modes, then a measurement of storage alone. There is no access to the transmitted through field after storage, to the other pole arm or to a side record generated while loading. For any terminal capture map A from the fields into storage with initial storage propagator W, unitarity gives $I-AA^\dagger=WW^\dagger$. For coupling matrix b the generator $-bb^\dagger/2-iH$ with Hermitian H gives
$$
 \det(I-AA^\dagger)=\exp\left(-\int\mathrm{tr}(bb^\dagger)\right)=e^{-m}.
$$
This follows from the real part of the logarithmic determinant derivative. For CD1-type poles with vanishing endpoint couplings, squared joint command price at most four implies $m\le4$. The assertion is also valid if the direct coupling integral alone is capped at four.

The storage vacuum outcome as an effect on the entire input field is at least $e^{-m}I$. Indeed diagonalize A by singular vectors with squared singular values $\eta_i$. The transformed output modes use independent vacuum complements with coefficients $\sqrt{1-\eta_i}$, by orthogonality of the storage rows. On the input modes the empty effect becomes $\prod_i(I-\eta_i n_i)$, where $n_i$ are commuting number projections. This follows by taking the vacuum expectation over the unused complements in the product of output empty projections. Its minimum is $\prod_i(1-\eta_i)$. No assumption of independent occupations in the traveling field is used.

For gauge-invariant inputs storage is block diagonal in number. Any final measurement thus reads its vacuum component as a fixed probability law, apart from any deliberate task dependence in the early case. Equivalently dephase the measurement in number before pulling it back. Subtract $e^{-m}$ times that fixed law times identity from its effects. The remainders are positive and sum to $(1-e^{-m})I$. This yields a **common input-independent fraction** for every allowed measurement. It survives adjoining fixed independent ancillary states. For any input-independent report the best possible GDT6 reward with scores allowed on all labels is $\sum_j r_j^2=(1-p)\Omega$, by completing squares with unit total mass. A signal-independent law does earn a small reward here because the signed preparation factors are unequal.

The remaining normalized POVM on the observed field is bounded by GCP1, even allowing the task choice early. Under the old numerical price cap two, the early total is therefore at most
$$
 (1-.0183)(pX_{\rm early}+\Omega)+.0183(1-p)\Omega
 +56 e^{-20}<2.547 ,
$$
using $e^{-4}>.0183$ and the finite-start allowance below. This comparison carries over the **price convention** only. The GDT sources, clock interval and upstream filter differ from the original phase 005 example. The fixed two-port pole is charged separately and shared. No independent cost-free channel may bypass the storage-only requirement.

## GCP7 · CONDITIONAL · A matched score test

Use the GDT6 bright-word scores and on word zero use $b_{j0}=r_j/(1-p)$ on the early analyzer. In the vacuum calculation the bright contribution is $qpX_{\rm early}$. Both unnormalized signed transmitted amplitudes have squared norm $2p$, so adding equal capture loss changes the zero-word penalty mass to $1-qp$ and leaves the linear coefficient $2r_j$ unchanged. The resulting total is
$$
 qpX_{\rm early}+\Omega-\frac{(1-q)p}{1-p}\Omega>2.587589069 .
$$
For the optimal common five-mode basis and the analogous scores the same expression with $X_{\rm late}$ exceeds 2.511960563 before contamination. All declared scores are fixed in advance. Rejection stays in the data. Both upper comparisons permit a scored vacuum response.

As in [GDT7](CROSS-TANGENTS.md), the eight signed group ranges are at most five each and the two corresponding base-group ranges are at most eight each. The sum of the ranges is 56 and the sum of their squares 328. Hence GCP5 costs less than $56(4.2\cdot10^{-9})$ on the proposed implementation and GCP2 costs at most $56 e^{-20}$ on any common protocol. Even with arbitrary access to the entire observed segment during I, its total is below 2.519 by GCP1–2. The proposed early score exceeds 2.587. Allow an **additional** TV error at most .0001 per group from the respective response models. This includes any unmodeled calibration, preparation, drive and readout errors, and needs independent validation.

| Upper comparator | Cut | Independent incidents per group | Total per protocol | One-sided error below |
|---|---:|---:|---:|---:|
| Any common closed record on the observed rail | 2.553 | 2000000 | 20000000 | .000071 |
| Any early storage-only reader of price at most two | 2.567 | 6000000 | 60000000 | .000769 |

The first margins exceed .028 and the second .014 after the .0056 bias. Apply the GDT7 bounded-range estimate with denominator 328. Conceal the randomized preparation order, signs and group identities except for early task disclosure. Require a fixed protocol per allowed setting, independent launches, charged reset and a matched reference per attempt, no side information or use of unobserved pole outputs, and no tuning to scored records. Extra apparatus checks are separate attempts. A high common score challenges the disclosure, response or calibration model. A high cheap early score challenges the integrated coupling limit, empty initialization, storage-only restriction or other premises. A low proposed score tests the implementation.

**Original zero-score control.** If instead word zero has zero score, the same proposed early capture exceeds 2.551 including GCP5. For a common reader using the GCP3–5 gates, counting and singleton convention with zero reward on empty and multiple occupations, the upper bound is $2.481309+56(4.2\cdot10^{-9})$. Indeed with no sea all pole failures then have zero score, and the one-electron response is covered by GDT6. The original 2.515 test retains margin above .028 after bias on this restricted comparison. Do not extend it to unconstrained translation of vacuum into scored outcomes.

## GCP8 · CONDITIONAL · Physical units, price and limits

Adopt $E_0=h_{\rm Planck}/(100\,{\rm ps})$, $t_0=100\,{\rm ps}/(2\pi)$. The incident excess band is 0.1 to 10 GHz in energy divided by Planck's constant above the edge. The signal pole has time constant $t_0/2$, about 7.96 ps, and half-power frequency 20 GHz. The five capture controls use 112 GHz poles, about 1.42 ps. The gate lasts about 795.8 ns. Including opening, warm-up and closing of the signal couplers, the modeled interval is $50012t_0<796$ ns. These figures exclude pulse generation, stable charge readout and reset. The incident pulses are band limited, so their preparations are not asserted time limited.

Convert the amplitude coefficients to inverse square root seconds by dividing by $\sqrt{t_0}$. The joint capture coupling peak is below 465000 and command peak below 657000 in those units. The corresponding instantaneous total escape rate is below $2.14\cdot10^{11}\,{\rm s}^{-1}$. The five-channel dimensionless drive price is below 7.30 and above $\sqrt{31}$. The **two additional signal couplers** require a separate sustained bias. With the same drive pole their joint dimensionless command peak is at most $2(1+1.5\theta)<2.27$ and integrated squared command below $4(50012+2\theta^2\,6/5)<200049$ including both ramps, since $\int_0^1(\rho')^2=6/5$. No voltage conversion, DAC capability or hidden carrier shift is assumed.

The proposal needs six empty levels in total, isolation of the auxiliary level from the reader, matched coherent rails, a sharp sea, phase-preserving conversion and arbitrary calibrated complex tunneling within the stated response, without interactions or inaccessible extra signals. A physical lower band edge in the CAR, dissimilar reservoirs, a warm source, mutual charging, loss of coherence over the collection interval or phase noise may invalidate the model. This is a conditional control and a converse under specified resources. No capture trace or hardware calibration was observed.

## Reproduction and priority

Run `python3 -I -S -B -W error pole.py` from this folder. The [standalone program](pole.py) uses the rational Gram and support section of [cross.py](cross.py) directly in its source and no external files. The [receipt](pole.txt) gives lower and upper endpoints in billionths except for the indicated contamination ceilings in trillionths. Python 3.9.6, no randomness, exact integers and fractions. The exponential comparisons use the first 101 Taylor terms and, where an upper bound is needed at 4 or 6.2, twice the next term by the geometric ratio. The taper, q and comparison thresholds followed inspection. A preliminary check using 2.482 as the old common ceiling could not certify the .028 margin at 2.515. Using the exact GDT4 ceiling in the check resolves that rounding issue.

Searches for passive multimode capture, fermionic input-output, programmable mode sorters, causal controls and zero dynamics supplement [003](../03-research/phase-003-fermionic-readout/bibliography/), [005 mathematical precedents](../03-research/phase-005-detector-response/bibliography/MATH-REVIEW.md) and [005 device precedents](../03-research/phase-005-detector-response/bibliography/DEVICE-REVIEW.md). The search identified [Yamamoto and James](https://doi.org/10.1088/1367-2630/16/7/073032) on perfect quantum memories and [Nurdin et al.](https://arxiv.org/abs/1609.05643) on tunable one-pulse capture. The comparison concerns the specific filtered electron, its finite window, the filled-sea error and the matched price and disclosure tests. These precedents and the prior project inverses preclude claiming a new general passive capture principle. Optical pulse transfer does not establish the needed electron controls. Full primary historical, citing, patent and device comparisons remain open.
