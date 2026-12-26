# Calibrating a pure orbital at the communication cut

## Record check

12 December 2026. Read [entry](../../README.md), [rules](../../GUIDELINES.md), [brief](../../01-context/RESEARCH-BRIEF.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [status](../../05-meta-and-planning/02-STATUS.md), [routes through 026-22](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [design](DESIGN.md), [026 decision](../phase-026-shared-standard/FINAL-MEMO.md), [ZE2–ZE5](../../02-foundations/INTERNAL-RECORDS.md), [oscillator assumptions](../phase-025-coherent-record/TEST.md) and [ZT1–ZT7](../phase-026-shared-standard/TEMPORAL.md). Project and context searches covered the swap test, orbital leakage, Hong–Ou–Mandel interference, electron coherence, energy witnesses, ground state fidelity, clocks and timing channels. The intervention reopening 026-20 and 026-22 tests a particular pure external state, even when it is entangled with other degrees of freedom. The packet, reference class, interference alternatives, timing allowance and tolerance are choices after inspecting this extension.

**CITED.** Same-date arXiv and journal searches grouped one-sided state comparison, programmable projections, symmetry and Fourier multiports, quantum reference frames, conservation laws for measurements, energy gaps and ground state certification. See the [comparison sources and locators](../../00-references/orbital-comparison/README.md). [Buhrman et al., pp. 3–4](../../00-references/orbital-comparison/quant-ph-0102001v1.pdf) give the controlled swap test. [Chabaud et al., p. 4, Corollary 1](../../00-references/orbital-comparison/1805.02546v4.pdf) give the coefficient for multiple identical program copies with a universal one-sided requirement. We hold one target fixed and impose energy conservation instead. [Kuramochi and Tajima, v3, Theorem 1](../../00-references/orbital-comparison/2208.13494v3.pdf) give the general obstruction for sharp measurements with a conserved quantity and compatible pointer. [Hangleiter et al., p. 5, Lemma 2](../../00-references/orbital-comparison/1602.00703v4.pdf) discuss the gap bound for bounded Hamiltonians. For the electron comparison see [J12, p. 2, (5)–(8)](../../00-references/electron-coherence/1204.6205v2.pdf) on delayed packets and [the earlier device review](../phase-005-detector-response/bibliography/DEVICE-REVIEW.md) on timing and noise measurements. These references cover ingredients. No priority claim for their combination, no patent or device proposal and no verified microscopic interaction implementing the orbital swap. A systematic citation-chain search for the fixed-target variance bound remains open.

## WM1 · PROVED · An internal-state-independent test

Use an independent private choice **after** preparation between reading the message and testing the state at the same cut. Calibration consumes the incident. Never keep only messages whose calibration passed. The tested degree of freedom is the complete single-particle traveling orbital in one specified channel. All spin and other internal labels are retained as an unrestricted factor K. Other external records, e.g. an accessible preparation clock, must be controlled separately. Use inner products linear on the right.

Take the first [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex) rail, now common to all messages. Use one excess electron over the zero-temperature filled sea, with linear chiral dispersion and no holes or additional excitations. The orbital space is $\mathcal H=L^2((0,\infty),du)$ with $u=\nu T$ and frequencies in cycles per second above the edge. Set
$$
 \mu=21/20,\qquad \mathcal B=[1/20,41/20],\qquad
 \phi(u)=\mathbf1_{\mathcal B}(u)\cos\big(\pi(u-\mu)/2\big),
 \qquad P=|\phi\rangle\langle\phi|.
$$
The spectrum in $d\nu$ is $\sqrt T\,\phi(\nu T)$ in the positive Fourier convention. Normalization and moments follow by integrating $(1+\cos(\pi q))/2$ on $|q|\le1$, $q=u-\mu$,
$$
 \|\phi\|=1,\qquad \langle u\rangle=\mu,\qquad
 \sigma^2=\langle (u-\mu)^2\rangle=1/3-2/\pi^2>0 .
$$
The Hamiltonian is multiplication by u times $h_{\rm P}/T$, with Planck constant $h_{\rm P}$ and maximal domain $u\psi\in L^2$. The internal Hamiltonian may be any separate self-adjoint operator. Use spectral sums on maximal domains. Separability of the free orbital energy from every internal label and a common dispersion are physical assumptions. They allow more than two labels. Spin-dependent dispersion or untested extra paths can invalidate this description.

Let $\rho_x$ be any incident density operator for message x, including any correlations with K and the rest. With reduced orbital state $\rho_{x,O}$ define
$$
 \epsilon_x=1-\operatorname{tr}(P\rho_{x,O}).
$$
Supply a **fresh distinguishable** reference with the same orbital energy representation and pure state $\phi$, independent of the message and the entire input. This is an energy-bearing continuous standard. It carries no unknown label. On the two energy variables let $S\Psi(u,v)=\Psi(v,u)$ acting as the identity on every other factor. Measure the projections $(I\pm S)/2$, rejecting for minus. They are positive, normalized and commute with every total-energy projection since interchanging u and v preserves $u+v$. For an explicit ideal instrument use a degenerate binary pointer in state zero, apply $(I+S)/2$ tensored with pointer identity plus $(I-S)/2$ tensored with pointer flip and read the pointer. This unitary conserves the electron and total energy. Exchange of energy coordinates here differs from permutation of identical fermions.

For a pure orbital $\psi$ the expectation of S on $\psi\otimes\phi$ is $|\langle\phi,\psi\rangle|^2$. By spectral expansion and tracing all spectators, the effective rejection effect and probability are exactly
$$
 \boxed{\quad F=\tfrac12(I-P)\otimes I_{\rm rest},\qquad
 p_{{\rm reject}|x}=\epsilon_x/2 .\quad} \tag{1}
$$
The proof covers a classical seed by conditioning, then averaging. A third perfectly orthogonal internal label on the target orbital passes with certainty. A spin entangled with an orthogonal orbital component contributes the full weight of that component to $\epsilon_x$. No assumption about spin purity or dimension enters the calibration.

**Bounded reference spectrum.** Only $L^2(\mathcal B)$ is needed for the reference. Split the signal by the energy projections inside and outside $\mathcal B$. Run the exchange comparison inside. For every outside result reject with probability $1/2$. The target is in the band, so (1) is unchanged including for coherent superpositions across the boundaries. There is no postselection. If additional sectors such as vacuum or multiple excitations occur, the same extension works only with a trusted orthogonal sector check and the same coin. Unresolved sectors are a missing control. For several tested external factors having commuting target projections $P_j$, the joint departure satisfies $I-\prod_j P_j\le\sum_j(I-P_j)$ by their joint spectral decomposition. This allows separate calibrations on independent random branches even under arbitrary correlations, at the cost of adding bounds. A single orbital test certifies nothing about an unexamined factor.

## WM2 · PROVED · How much a single clock can certify

Consider any fixed normalized target $\phi$ with finite energy variance $\sigma^2>0$ in the units above. Grant any independent reference state of total energy variance $V<\infty$ in the same units, counting **all** phase-bearing resources. Consider any rejection effect $0\le E\le I$ on orbital and reference commuting with every spectral projection of their total energy. This includes pullbacks of conserving readouts with neutral pointers. Internal factors left untouched can be omitted. If other inputs can supply an energy standard they must instead be counted. Let d be the rejection probability on the target. Define the guaranteed power $\lambda$ as the infimum of rejection probabilities on unit vectors orthogonal to $\phi$. Then
$$
 d=0\quad\Longrightarrow\quad
 \boxed{\ \lambda\le \frac{V}{V+\sigma^2}\ }. \tag{2}
$$
Thus a perfect pass on the prescribed target alone imposes a restriction even if the analyzer knows its shape. In this case the effective orbital effect annihilates the target by positivity, so the guaranteed power is precisely the largest coefficient in a lower bound by $\lambda(I-P)$.

**Proof.** Purify the reference using a passive factor, obtaining $\omega$. Write U for the orbital energy, R for the reference energy, $G=(U-\mu)+(R-\langle R\rangle)$ on the product, with $\mu$ the target mean. Put
$$
 \Phi=\phi\otimes\omega,\qquad
 \xi=(U-\mu)\phi/\sigma,\qquad \Xi=\xi\otimes\omega.
$$
Then $\xi\perp\phi$, $\|G\Phi\|^2=\sigma^2+V$ and $\langle G\Phi,\Xi\rangle=\sigma$. All these expressions require only finite second moments. If $d=0$, $\sqrt E\,\Phi=0$. By strong commutation $\sqrt E\,G\Phi=G\sqrt E\,\Phi=0$. Subtract the projection of $\Xi$ onto $G\Phi$. Its remainder has squared norm $V/(\sigma^2+V)$ and $\sqrt E$ is a contraction. This proves (2). In particular a uniform power at least $\lambda<1$ costs variance at least $\sigma^2\lambda/(1-\lambda)$. If the centered total energy on $\Phi$ is supported in $[-D,D]$, a nonzero d gives
$$
 \lambda\le\min\left\{1,
 \left(\sqrt{\frac{V}{\sigma^2+V}}+
 \frac{D\sigma\sqrt d}{\sigma^2+V}\right)^2\right\}.
$$
Indeed $\sqrt E\,\Phi$ has the same support restriction and norm $\sqrt d$. Bound the discarded component by the triangle inequality. A small rejection probability d alone gives no lower bound on power. An analyzer that always passes has zero power.

**Sharpness for matched copies.** With k independent copies of $\phi$, $V=k\sigma^2$. Reject outside the permutation-symmetric subspace of the $k+1$ distinguishable orbital coordinates. This preserves total energy. In the permutation average, a fraction $1/(k+1)$ of terms fix the input coordinate and all others contribute $|\langle\phi,\psi\rangle|^2$ on $\psi\otimes\phi^{\otimes k}$. Hence rejection equals $k\epsilon_x/(k+1)$ on arbitrary inputs by linearity. This attains (2), with WM1 the one-copy optimum. The reference can be restricted to the target band by the same outside coin with the new rejection probability. The coefficient agrees with the known universal comparison coefficient. The upper bound here follows from conservation for a **single fixed** target, without requiring operation on all possible target programs.

Even allowing unbounded variance, exact power one with $d=0$ is impossible for any independent normal reference. Every time translate of $\Phi$ lies in the kernel of E, while E must fix every $\psi\otimes\omega$ with $\psi\perp\phi$. Their inner product vanishes. Since $\langle\omega,e^{-itR}\omega\rangle$ is nonzero near zero by continuity, $e^{-itU}\phi$ must lie on the target ray there. Differentiation at zero contradicts $\sigma>0$. This is a special case of the sharp measurement obstruction cited above.

## WM3 · CONDITIONAL · Timing, energy and trust at the cut

For the WM1 test set $T=100$ ps. One energy unit is $h_{\rm P}$ times 10 GHz. The signal target and the fresh reference each have mean $h_{\rm P}$ times 10.5 GHz and support from $h_{\rm P}$ times 0.5 GHz to $h_{\rm P}$ times 20.5 GHz. This source costs continuous energy coherence even with bounded support. With the localized electron and unique ground level of ZT2–ZT3, use a charged source of amplitude $\phi$ and transfer each occupied fiber to the traveling electron with the source in its ground state. This supplies the target at the indicated minimum mean and upper edge. A separate fresh copy of the continuous standard must be allocated to calibration. The latter is never a correlated remnant supplied by the sender. Both calibration and the reference alignment must be trusted independently of the message. The protocol can supply an identical fresh resource on the guessing branch. A fixed independent ancillary state can always be absorbed into an unrestricted guessing POVM.

**Error budget.** Use the undiluted law (1). The stipulated absolute systematic error on the **rejection probability** is .0005, separate from sampling. Thus if p is the actual mean rejection rate before sampling,
$$
 \max(0,2p-.001)\le \bar\epsilon\le\min(1,2p+.001)
$$
for the same incident distribution. Each incident must yield a binary calibration record. Any erasure applied to a message score is separate. If calibration itself has a loss flag, counting all such events as rejections is conservative for the upper bound on leakage provided actual rejections cannot be converted to passes. A two-sided comparison or a prediction of passing still requires loss to be priced.

On the tested band a fresh reference state $\tau$ gives the effective effect $(I-\tau)/2$, by linearity in the reference, with the same outside coin. A sufficient uniform systematic bound is
$$
 \tfrac12\|\tau-P\|_{\rm op}+\delta_{\rm read}\le .0005,
$$
where $\delta_{\rm read}$ bounds the remaining effect error in operator norm, including sector identification and misclassification. For a timing offset $\Delta t$ alone, remove the carrier phase in the positive Fourier convention. The pure reference projector changes in operator norm by at most the norm of the vector change, bounded by $2\pi\sigma|\Delta t|/T$ using $|e^{iy}-1|\le|y|$. Thus a relative offset at most 20 fs contributes less than .00023 to rejection, since $\sigma<.362$. This leaves .00027 for other errors. A common shift of signal and reference changes no statistic. It must also change the target convention, or else a correlated label-dependent delay can escape the comparison. A reference secretly prepared in the same wrong orbital as the signal passes perfectly.

Use matched targets and known orthogonal delayed inputs as zero and one-half rejection controls. Check both spin labels and mixtures. These tests can falsify a calibration. Finitely many probes alone cannot establish the operator-norm promise in a continuum. The exact waveforms have full-line tails. T sets the spectral scale and the 20 fs allowance concerns alignment, with no implication of a 20 fs detector response. The exchange interaction would have to couple two continuous spectra coherently and preserve every internal label. Its ideal unitary specifies a conserving mathematical measurement. No local coupling, duration, thermal tolerance, power or demonstrated apparatus is inferred.

## WM4 · PROVED · A false alarm with an exact energy histogram

For every integer n let $\phi_n(u)=e^{2\pi i n u}\phi(u)$, a temporal translation by $nT$. All energy laws are identical, yet the orbitals are orthonormal. Indeed $\cos^2(\pi q/2)=(1+\cos(\pi q))/2$ on $[-1,1]$ has only Fourier indices $0,\pm1$ on that interval. Distinct integer delays use a nonzero even difference index. These alternatives even have the same full-line temporal width about their own centers. Any calibration using only functions of energy misses every delay. A finite collection of ideal energy bins cannot improve this, and neither can unbounded resolution. A reference-free stationary effect on a single nondegenerate orbital is such a multiplier by [ZT4](../phase-026-shared-standard/TEMPORAL.md).

For a concrete false positive let spin be degenerate and send the equiprobable states
$$
 |\uparrow\rangle\phi_0,\qquad
 |\downarrow\rangle\phi_0,\qquad
 |\uparrow\rangle\phi_1 .
$$
A delay is a spectral phase and commutes with energy. The reader with just the fresh WM1 resource measures spin, answers two on down, and on up uses the comparison, answering three on rejection and one otherwise. The conditional successes are $1,1,1/2$. Thus $5/6$ is achieved using ordinary spin and an uncontrolled orbital, even though an energy-only calibration would pass with certainty. With independent $4/5$ retention and uniform guessing on erasure this becomes $11/15$. The honest comparison instead finds mean rejection $1/6$ and mean leakage $1/3$. The delay is precisely an accessible timing record. With neither phase-sensitive control nor phase-sensitive readout this particular gain would disappear.

**Fermionic alternative and limitation.** Suppose both ports have the same filled sea below zero and matched internal dispersion. Bring an independent pair of excess electrons in orthogonal states $\phi\uparrow,\phi\downarrow$ into the second port of an energy-independent balanced splitter. Count all positive-energy occupations by port. This static port rotation leaves both filled seas intact. For a pure incoming state $\psi$ in the first port, the probability of all three emerging in one *specified* port is $2^{-3}$ times the Gram determinant of $\psi,\phi\uparrow,\phi\downarrow$. This follows by projecting their normalized exterior product onto that port, where each single-particle amplitude is multiplied by a scalar of modulus $1/\sqrt2$. Summing the two disjoint ports and extending by linearity gives
$$
 p_{\rm together}=\tfrac14\left[1-
 \operatorname{tr}\left(\rho_x
 (P\otimes\Pi_{\uparrow,\downarrow}\otimes I_{\rm other})\right)\right].
$$
Here $\Pi_{\uparrow,\downarrow}$ spans the two reference labels in the interfering particle's internal space. This event has probability $\epsilon_x/4$ for a complete doublet. The two extra electrons each cost the WM3 target energy. An independent noninterfering spectator factors out. A **third internal label participating in the exchange** orthogonal to the two reference labels gives probability $1/4$ even on the exact target orbital. Such a test conflates internal distinguishability with motion and cannot replace (1) for the proposed comparison across dimensions. The model requires ideal excess counts, much more than an ensemble noise dip.

## WM5 · PROVED · Alternative control for a trapped electron

For a different cut take the isolated transverse harmonic mode of [phase 025](../phase-025-coherent-record/TEST.md) and reset its orbital to the ground state. Set the orbital ground energy to zero. With $L=100$ nm, $\omega=\hbar/(m_{\rm eff}L^2)$ and $\Delta=\hbar\omega$, the orbital Hamiltonian is $H_O=\Delta N$ on the domain $\sum_n n^2|\psi_n|^2<\infty$ in its number basis. Its form domain uses one power of n. One period is $2\pi m_{\rm eff}L^2/\hbar$. The effective mass, gap, isolation and absence of other active modes require measurement. For any correlations with internal labels, spectral order gives
$$
 I-|0\rangle\langle0|\ \le\ H_O/\Delta,\qquad
 \epsilon_x\le\operatorname{tr}(\rho_{x,O} H_O)/\Delta .
$$
This uses the **orbital** energy and an identity on all other factors. Equality holds exactly for support on levels zero and one. The same one-sided estimate uses any isolated simple orbital ground state and positive lower spectral gap, with equality requiring excited weight only at the gap. For a degenerate ground space the gap controls departure from the entire space and its rank enters the dimension test. A bounded test avoiding unbounded mean estimation is the spectral indicator of positive orbital excitation. It gives leakage exactly, commutes with the free sum Hamiltonian and passes all internal states on the ground orbital. A threshold anywhere inside the gap works with perfect resolution. The number test requires its own trusted detector. No uniform finite-sample estimate of the unbounded mean follows just from finitely many readings, since arbitrarily rare high levels can change it without bound.

A traveling positive-energy continuum has no isolated ground orbital. Even for a Hamiltonian with a ground vector but gapless excitations, orthogonal vectors arbitrarily close in energy defeat a uniform gap bound. For the actual traveling packet WM4 already defeats every spectral-moment calibration. This is why the continuous cut pays for a phase reference and why neither cut establishes the location of any additional accessible memory.
