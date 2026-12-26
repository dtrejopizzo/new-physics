# One excess electron with a spent energy standard

## Record check

12 December 2026. Read [entry](../../README.md), [rules](../../GUIDELINES.md), [brief](../../01-context/RESEARCH-BRIEF.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [status](../../05-meta-and-planning/02-STATUS.md), [routes through 025-21](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [025 decision](../phase-025-coherent-record/FINAL-MEMO.md), [design](DESIGN.md), [DT1](../phase-024-delayed-axis/TEMPORAL.md), [WT1–WT5](../phase-025-coherent-record/TEMPORAL.md) and the [original modes](../../04-papers/02-optimal-capture-modes/main.tex). Project and context searches covered excess electrons, energy conservation, phase standards, reference consumption, occupation readout and spectral support. This takes up the source cost in 025-8 and 025-15. WT1 supplied both preparation and a timed aperture. Here the only source of energy coherence available to our preparation and receiver together is specified at input. We replace the aperture by a stationary analyzer. This separate question changes neither the occupation calculation nor Paper 02. The continuous source, hard ceiling, filter boundaries and tolerances below were chosen after opening and inspecting this extension.

**CITED.** Same-date arXiv, journal and Nature searches grouped pure state transformations under asymmetry, energy conservation with point and absolutely continuous spectra, time-covariant operations, energy filters and single-electron tomography. [Janzing v2, p. 18 before Lemma 2](../../00-references/shared-standard/quant-ph-0407144v2.pdf) explicitly treats the discrete versus continuous obstruction for energy shifts. Compare [Marvian and Spekkens v2, Theorem 11](../../00-references/shared-standard/1104.0018v2.pdf) on invariant unitary equivalence by characteristic functions. We prove the required spectral claims directly for real time, without a compact-group average. See the [catalogue and journal links](../../00-references/shared-standard/README.md), [phase review](bibliography/) and [WT references](../phase-025-coherent-record/TEMPORAL.md) for conditional discrimination and the device background. [Continuous-variable tomography of solitary electrons](https://www.nature.com/articles/s41467-019-13222-1) uses synchronized barrier control in a different measurement, checked at search-excerpt level with article access unsuccessful. Neither priority for the combined restrictions nor experimental realization of the proposed apparatus is established.

## ZT1 · Model and price of the unknown operation

Work with one spin-resolved chiral channel of linear dispersion over an inert zero-temperature sea. Energies above the Fermi edge are in units $h_{\rm P}/T$ with Planck constant $h_{\rm P}$. In the positive Fourier convention of Paper 02 write
$$
 u=\nu T,\qquad \mu=21/20,\qquad q=u-\mu,\qquad
 \mathcal B=[1/20,41/20],\qquad
 A_j(q)=\mathbf1_{[-1,1]}(q)\cos(\pi j q/2),\quad j=1,3.
$$
The spectra in $d\nu$ are $\sqrt T\, A_j(q)$. In $du$ the functions $A_j$ are orthonormal. Use these rails in order, inner products linear on the right and $(\sigma_Y)_{12}=-i$. Denote their projector by $P$. Every rail state has mean energy $\mu$ by parity.

Assume the excess electron is initially in a discrete localized state $|b\rangle$ of energy zero, with signal space
$$
 \mathbb C|b\rangle\oplus L^2((0,\infty),du).
$$
This extra bound level at the continuum threshold is an idealization. No traveling energy eigenket is used. The free Hamiltonian $H$ vanishes on b and multiplies by u on its maximal domain $uf\in L^2$. All sums on separate systems are spectral sums on their maximal domains. The one initially independent standard carries nonnegative energy and no electron. All other initially independent systems are neutral under time translation. Preparation preserves the electron and intertwines **every** projection of total energy, including in a dilation of a strategy with private flags or discards. The unconditioned orbital marginal just before the challenge must be $P/2$. Keep the entire remaining standard and either arbitrary classical preparation information or an additional neutral qubit. Trace out inaccessible systems. There is no conditioning of the score on preparation success.

The setter supplies one use of the WT1 operation
$$
 U_{i,s}=\exp(-i s\pi\sigma_i/4),\qquad
 i=X,Y,\qquad s=\pm1,
$$
extended by identity off the rails, with independent fair axis and sign. It acts on the electron alone, aligned to the initial source and blind to all preparation data. The challenge is the sign of this operation. Neither its axis nor any timing, work or control record is available to the analyzer. Before axis disclosure, perform an arbitrary invariant measurement and retain at most four common classical answers, with no later access to anything else. Score the sign on every incident, with independent whole-answer retention $\eta=4/5$ and a fair guess on erasure. This loss convention differs from a per-level transmission in WT1.

**PROVED · External resource.** Charge the setter with an ideal phase-sensitive drive of angle $\pi/2$ on the Bloch sphere. Its kernel mixes frequencies separated by up to $2/T$ within $\mathcal B$. That span characterizes the transformation. Pump work remains unspecified. Zero mean energy change on every promised state does not make the drive stationary. In fact **no independent pump in a normal state** can implement the exact unitary on every rail input by a total-energy-preserving isometry. Purify the pump with a passive spectator if necessary. Purity of both output basis states and preservation of their superpositions force the same final environment vector for every input. Write $D(\tau)=P\exp(-i\tau H)P$ restricted to the code. Conservation and polarization give
$$
 \gamma_{\rm in}(\tau)D(\tau)=
 \gamma_{\rm out}(\tau)U_{i,s}^*D(\tau)U_{i,s}
$$
for the initial and final environment energy characteristic functions. Taking the trace gives equality of the functions near zero, where both and the trace are nonzero by continuity. Thus $D(\tau)$ must commute with the rotation there. Yet the diagonal second moments differ, since
$$
 \int_{-1}^1 q^2 A_j(q)^2\,dq=1/3-2/(\pi^2j^2).
$$
The second derivative at zero exists by bounded support and has a nonzero Z component, incompatible with either rotation. This excludes exact autonomous implementation even for an independent pump of unbounded support. It leaves approximate drives and a more limited source promise open. The following values price the operation as the **one external nonconserving query**. They do not describe an autonomous experiment including the setter.

## ZT2 · PROVED · Why a finite ladder fails

With this bound input a standard with pure point spectrum cannot produce even a nonzero probability of a traveling electron. More generally a singular input total-energy law suffices for the obstruction. On the traveling sector with any residual representation, a vector is square integrable in u with values in the residual space. Resolve residual energy y by the spectral theorem. The projection of the sum onto a Lebesgue null set N multiplies by $\mathbf1_N(u+y)$, zero almost everywhere by integration first in u. Thus the entire traveling sector has absolutely continuous total spectral measures, including for entangled and mixed states. The projection onto the sector commutes with total energy. Conservation proves the claim, also for preparation with neutral flags. A continuum electron already supplied at input would change this argument.

For a quantitative version let the incoming total energy fall in a measurable set S of length $\ell$ with probability at least $1-\epsilon$. At every residual energy y the S component of the traveling wave function is supported in $S-y$. The squared norm of its projection onto the two rails is bounded, relative to its squared norm, by
$$
 \int_{S-y}(A_1^2+A_3^2)\,du\ \le\ 2\ell
$$
by Cauchy–Schwarz, also with multiplicities. Apply the triangle inequality to the S component and its complement in a purification. The outgoing code probability is at most
$$
 \min\{1,(\sqrt{2\ell}+\sqrt{\epsilon})^2\}.
$$
This tests preparation fidelity and does not assume availability of the generally noninvariant projector P at readout. Narrowing finitely many source lines at fixed number of lines cannot approach the required marginal.

## ZT3 · PROVED · Least mean energy and exact exhaustion

Write $m=(A_1^2+A_3^2)/2$. Any admissible preparation needs mean at least $\mu$ and essential upper energy at least $41/20$ by nonnegativity of the residual energy, the joint spectral sum and the required electron law $m(q)\,du$. Both bounds are attained by a single standard
$$
 \mathcal H_R=\mathbb C|g\rangle\oplus L^2(\mathcal B,du),
 \qquad |\Omega\rangle=0\oplus\sqrt{m(u-\mu)}.
$$
Energy vanishes on the unique ground state g and is multiplication by u on the band. This is a finite energy supply of **infinite dimension**. At the minimum mean every residual state has energy zero in expectation, hence is supported on g. A pure marginal factors from the rest, even when flags and discarded neutral systems are included. The initial total energy distribution must therefore be exactly m. No other remnant can improve the classical ceiling below. Ground degeneracy available to the rival would give additional neutral memory and must be charged separately.

To see attainability, take neutral orthonormal states $|0\rangle_A,|1\rangle_A$. At each u swap the bound-electron, source-u fiber with the traveling-u, source-ground fiber whose neutral unit vector is
$$
 \frac{A_1(q)|0\rangle_A+A_3(q)|1\rangle_A}{\sqrt{2m(q)}} .
$$
Use a fixed initial neutral vector in the first fiber. The swaps on these two orthogonal summands are measurable and extend by identity elsewhere, including null endpoints. They commute with every total-energy projection and give
$$
 |\Phi\rangle=\frac{|1\rangle|0\rangle_A+|3\rangle|1\rangle_A}{\sqrt2}
$$
times g. Every extension of $P/2$ can be obtained by a channel on A, by purifying it and identifying the two Schmidt partners with an isometric image of the displayed pair. Neutral action suffices. In particular every ensemble $\sum_j w_j\rho_j=P/2$ is available as a dephased preparation flag by the neutral POVM $2w_j\rho_j^\top$ in the rail basis, with integration for general ensembles. This can be included directly in the preparation dilation, with no quantum partner kept on the classical side. The upper bound below even grants perfect flags for every decomposition. Both sides use the same initial standard.

## ZT4 · PROVED · Stationary measurement and the two optima

Compress any invariant answer effect to the spent ground of the standard and the traveling electron, allowing the remaining neutral memory. It must commute with every interval projection of u. Consequently it is multiplication by a measurable effect field on the neutral space. For example each scalar matrix entry on a bounded interval is fixed by its action on the constant function there, since commutation gives its action on every step function. Boundedness gives an essentially bounded multiplier by testing measurable subsets. Exhaust the half-line by such intervals. Conversely any such POVM can be applied within the energy fibers, by the isometry formed from the square roots of its effects and a neutral pointer. The same applies with preparation flags. Thus an exact energy analysis followed by a neutral measurement and immediate merging into the answer suffices, without requiring physical recording of a continuous label.

For a scalar energy filter the compressed rail effect density is
$$
 m I+X\sigma_X+Z\sigma_Z,\qquad
 X=A_1A_3=(1+x)(x-1/2),\qquad
 Z=(A_1^2-A_3^2)/2=x(1-x^2),\qquad x=\cos(\pi q).
$$
Here $d=(X,0,Z)$ and $|d|=m$. The real spectra force zero Y response. In particular the energy analyzer cannot simulate the timed occupation effects on the code, even with classical randomization. The [calibrated C example](../phase-009-information-disturbance/experiments/plane.txt) has $d_{11,Y}$ about $-0.02262$ in direct coordinates. An apparatus clock to drive that capture remains an extra resource. A common change of time origin applied to both source and challenge leaves the invariant probabilities unchanged. Independently randomizing their relative phase need not do so.

Define the following integrals on $[-1,1]$ in $dq$,
$$
 A=\int |Z|,\qquad
 B=\max_{a^2+b^2=1}\int |aX+bZ|,\qquad
 Q=\int\sqrt{X^2+2Z^2}.
$$
For a fixed finite partition and analyzer constant on each bin, first integrate X and Z separately within each bin, then take the same formulas with sums over the integrated rows. In both settings the exact success probabilities are
$$
 \boxed{\quad
 P_{\rm cl,4}=\frac12+\frac{\eta}{4}\sqrt{A^2+B^2},
 \qquad
 P_{\rm coh,2}=P_{\rm coh,4}=\frac12+\frac{\eta}{4}Q .
 \quad}
$$

**Proof.** Given a flag with rail Bloch vector r, the sign half-difference on axis i is $r\cdot(d\times e_i)$, from the rotation formula. The four reports are the two possible guesses for each of two axes taken jointly. Their optimization gives the conditional gain
$$
 \frac{\eta}{4}\left(A|r_Y|+\int|Xr_Z-Zr_X|\right).
$$
This is bounded by the claimed gain for $|r|\le1$. Use maximizing $(a,b)$ and the equal mixture of antipodes along $(-bB,A,aB)$, normalized when nonzero, to attain it. Flip the decisions for the opposite flag. Neither a continuous classical flag nor a separable retained state can do better, since a product component can be flagged and its neutral measurements simulated. The no-record success is $1/2$ because the orbital marginal never changes.

For the coherent case pull the neutral measurement back through the channel in ZT3. The unnormalized state at the analyzer on the partner of $|\Phi\rangle$ is $(U_{i,s}^* E U_{i,s})^\top/2$ for each row E. Its sign half-difference is $[(d\times e_i)\cdot\sigma]^\top/2$. For answer $(s_X,s_Y)$ the operator contributing to the gain before erasure is therefore
$$
 \frac18\left[\{d\times(s_X e_X+s_Y e_Y)\}\cdot\sigma\right]^\top .
$$
Each has largest eigenvalue $\sqrt{X^2+2Z^2}/8$. Summing against effects of total trace two proves the ceiling. Attain it with the positive and negative eigenspaces for $(+,+)$, reporting $(+,+)$ and $(-,-)$ respectively. The measurement direction before transposition is $(-Z,Z,X)$, normalized, with ties immaterial. Transposition reverses the Y coordinate of the programmed direction. These choices are measurable and the decoder only needs the binary answer. No quantum memory survives the answer. The analyzer never receives the axis. A different experiment with early disclosure would allow other measurements.

For exact energy, $B\le\int m=1$ and
$$
 Q=\int\sqrt{m^2+Z^2}>\sqrt{1+A^2}.
$$
The inequality is strict by the triangle inequality with nonconstant $|Z|/m$. At the other extreme one or two bins cannot give a strict advantage with the same partition on both sides. Two integrated vectors sum to zero and one maximizing direction works for both. Measuring the partner once in a fixed basis independently of the row also reduces to a classical preparation flag.

## ZT5 · PROVED · Continuous classical ceiling

Put $r\in[0,1]$, $s=\sin(\pi r)$ and $x=\cos(\pi r)$. Integration over $|q|\le r$ gives the successive primitives
$$
 M(r)=r+\frac{s}{2\pi}+\frac{\sin(3\pi r)}{6\pi},
 \qquad X_c(r)=\frac{s(1+x)}{\pi},
 \qquad Z_c(r)=\frac{2s^3}{3\pi}.
$$
Both vector components have zero integral on the entire band. Splitting at $x=0$ and $x=1/2$, respectively, gives $A=4/(3\pi)$ and $D_X=\int|X|=3\sqrt3/(2\pi)$.

Choose $a\ge0$ in B by reversing both coefficients if needed. For $b<0$, on $x\le0$ both components are nonpositive and $|X|\ge3|Z|/4$. This region contributes $A/2$ to the absolute Z integral. Hence
$$
 \int|aX+bZ|\le aD_X+|b|A-A\min(3a/4,|b|).
$$
For $|b|\le3a/4$ the result is at most $D_X$, and otherwise it is at most $\sqrt{(D_X-3A/4)^2+A^2}<D_X$. For $a,b\ge0$ the sign is that of $a(x-1/2)+bx(1-x)$, up to null sets. There is only one interior change from negative to positive as x grows, at a threshold $x\in[0,1/2]$. The signed integral thus uses twice the central primitive. Conversely any such threshold gives the corresponding vector norm times two as a lower bound on B by aligning the direction and allowing the optimal sign mask. Therefore
$$
 B=\frac2\pi\max_{0\le x\le1/2}
 \sqrt{(1+x)^2(1-x^2)+\frac49(1-x^2)^3}.
$$
The derivative of the radicand is $\frac23(1+x)^2(3-10x+8x^2-4x^3)$. The cubic decreases strictly through zero on the indicated interval. This is an attainable continuum classical control using only the signs of Z and the optimizing threshold mask on X and Z, as specified in ZT4. For fixed bins one may instead compute B as the largest length of a signed sum of the integrated vectors by interchanging two maxima.

## ZT6 · NUMERICAL · Four filters and a count test

Use one stationary device class throughout. For the finite version, route by $k/4\le |q|<(k+1)/4$, $k=0,1,2,3$, with endpoints assigned arbitrarily. Control the qubit analyzer by the bin and erase the bin before disclosure. Both sides may use exactly these filters. The stronger classical comparison allows arbitrary stationary filters, including the threshold at the cubic root in ZT5. At $T=100$ ps, $h_{\rm P}/T$ is $h_{\rm P}$ times 10 GHz, so the carrier is 10.5 GHz and the largest separation is 20 GHz. Frequencies below are excess energies divided by $h_{\rm P}$. They use cycles per second. Each row is one union of two intervals. The mass is the unconditional bin probability, common to both protocols for every setting.

| k | Lower interval in GHz | Upper interval in GHz | Mass | X | Z |
|---|---|---|---:|---:|---:|
| 0 | 8–10.5 | 10.5–13 | .400053 | .384234 | .075026 |
| 1 | 5.5–8 | 13–15.5 | .206051 | −.065924 | .137180 |
| 2 | 3–5.5 | 15.5–18 | .293949 | −.252386 | −.137180 |
| 3 | .5–3 | 18–20.5 | .099947 | −.065924 | −.075026 |

The table rounds for readability. The analyzer uses differences of the exact ZT5 primitives. The [certificate](checks/temporal.py) and [receipt](experiments/temporal.txt) enclose the following successes. Each displayed lower endpoint has width $10^{-13}$.

| Analyzer | Classical, four reports | Coherent, two reports |
|---|---:|---:|
| Four symmetric bins | 0.6781219247972 | 0.7093519222690 |
| Unrestricted stationary | 0.6953639470665 | 0.7242947974819 |

The four-bin coherent advantage exceeds 0.03122 for matched filters and **0.01398 even over unrestricted stationary classical readout**. All four integrated effects have strictly positive smaller eigenvalue. There is no expansion in small bins.

**Error control.** The script uses rational endpoints, 31 terms and the next alternating remainder for both arctangents in Machin's formula, 80 cubic bisections, dyadic cosine half angles and integer square roots outward to $10^{-40}$. It checks all 16 signed sums for the four-bin classical optimum. To certify the unrestricted coherent value, at $\theta=\pi q$ write
$$
 f(\theta)=(1+\cos\theta)
 \sqrt{\frac{1+(2\cos\theta-1)^4}{8}},
 \qquad Q=\frac1\pi\int_{-\pi}^{\pi} f(\theta)\,d\theta.
$$
The positive square root on the real line extends holomorphically and periodically through the closed strip $|\operatorname{Im}\theta|\le1/4$. Indeed $|\operatorname{Im}(2\cos\theta)|\le2\sinh(1/4)<0.51$ while the fourth roots of $-1$ have imaginary magnitude $1/\sqrt2$. The strip is simply connected and the translated branch agrees on the real line. Since $|\cos\theta|\le\cosh(1/4)<1.04$, $|f|<10$. Shifting the Fourier coefficient contour bounds coefficient j by $10e^{-|j|/4}$. Twice the 256-point equispaced mean keeps only multiples of 256, so its error in Q is at most $40/(e^{64}-1)<40/(2^{64}-1)$. The finite-bin comparison to the continuum classical ceiling needs no quadrature.

**ZT7 · CONDITIONAL · Prediction under stated tolerances.** Use fresh independent incidents, fair private settings, blind the setting records until answers are fixed, and count all erasures as fair guesses. Use the specified four-bin rule, the ZT5 classical control and a dephased-partner control in separate runs. For a single primary coherent run of 200000 incidents a two-sided Hoeffding error of .004 has failure probability at most $2\exp(-6.4)<.0034$ (positive exponential series through degree 30 suffices). For several tests add their failure bounds. Assume separate calibration bounds systematic error in the mean by .0015 for this protocol and uniformly for the allowed classical rival, including imperfections in preparation, alignment, drive, measurement and losses. A primary frequency above $0.695364+.0015+.004$ excludes that calibrated classical model at the stated error level. Even subtracting .0015 and .004 from the coherent prediction leaves over .00298 margin above this cutoff. A coherent rate below $0.7093519-.0015-.004$ challenges the predicted implementation. A dephasing control above the classical cutoff challenges the assumptions or calibration. A selected winner over several tuned tests needs a separate error analysis.

For example, a frequency error bounded by $5\cdot10^{-5}/T$ (0.5 MHz) moves labels only within that distance of six internal boundaries if overflow is assigned to the nearest outer bin. The total probability there is at most .0006 because $m\le1$. A relative timing offset of at most 10 fs at the input of the ideal drive changes success by at most $2\pi\,10^{-4}$, by removing the common carrier phase and bounding the vector displacement on $|q|\le1$ before the common unitary, also in a purification. These are illustrative partial budgets. They do not establish the uniform calibration assumption, which includes absence of side information, extra charged inputs and surviving unpriced memories. A failure of these checks prevents attributing a rate difference to the specified neutral memory.

The device is an ideal energy-conserving spectral measurement with a degenerate pointer. Exact sharp filters need no switched occupation clock in this model but impose no guarantee of a finite response time. T fixes a spectral scale. The waves have temporal tails on the full line. Neither the fiber swap nor the joint stationary analyzer has been derived from a local scattering Hamiltonian with specified speed, noise or electrical power. This is a prediction for one excess electron and a charged continuous source under exact conservation at preparation and readout.
