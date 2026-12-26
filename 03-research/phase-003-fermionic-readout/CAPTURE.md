# A test with two storage levels in one chiral channel

2026-12-12 · Routes 003-5 and 003-6

## Record check

Read [003-1 through 003-4](../../05-meta-and-planning/ROUTES-INDEX.md) and searched the full record including context for passive capture, edge transfer, delays, calibration, reservoir, beam splitters and interferometry. The brief proposes a perturbative pulse gate. The [literature](bibliography/) includes established chiral transfer, fermionic input-output theory, optical temporal-mode transfer and wave-packet counting. The model below is a post-calculation implementation and error analysis for [M7–M12](ELECTRON-TEST.md). It carries no hardware priority claim.

## Physical hypothesis

Assume one spin-resolved chiral edge, linear dispersion, a time-normalized wide-band field, no return path, negligible interactions and memoryless tunnel coupling. Frequency is measured relative to the Fermi level. Assume phase-coherent complex tunnel amplitudes, a tunable Hermitian two-level Hamiltonian, a common clock, empty independent storage modes at the start and separate, simultaneous charge readouts after closing the barriers. Both dots may be occupied. Strong mutual Coulomb blockade would invalidate the experiment. No condition on the field being empty enters the capture equations. The model treats the **coupling** as broadband. Occupations in the incoming sea retain their frequency dependence.

## Proposition M13 — PROVED within the passive channel

For time $l<t<r$ let $y(t)$ and $z(t)$ be scalar incoming and outgoing one-particle amplitudes and $x(t)\in\mathbb C^2$ the storage amplitudes. Assume the passive equations
$$
 x'=A x+B y,\qquad z=y-B^\dagger x,\qquad
 A=-BB^\dagger/2-iH_d,\quad H_d=H_d^\dagger .
$$
Here $B$ has units of inverse square root of time and $\hbar H_d$ is a one-particle energy matrix. These are bounded matrix controls. Equations for amplitudes avoid unsmeared field products.

For any two bounded orthonormal gate profiles $g_1,g_2$ on the aperture and $0<\eta<1$, prescribe
$$
 R(t)=\sqrt\eta\,(\overline{g_1(t)},\overline{g_2(t)})^T,\quad
 D(t)=I-\int_t^r R(s)R(s)^\dagger ds,\quad V(t)=D(t)^{1/2}.
$$
Use $B=V^{-1}R$, $A=-V^{-1}V'$ and $H_d=i(A-A^\dagger)/2$. Indeed $D(l)=(1-\eta)I$, $D(r)=I$, and $D'=RR^\dagger$. Differentiating $V^2=D$ gives $VV'+V'V=D'$. The positive square root is continuously differentiable on positive definite matrices by the implicit function theorem, since the derivative of squaring has inverse
$$
 Y\longmapsto \int_0^\infty e^{-sV}Y e^{-sV}\,ds
$$
as verified by integrating the derivative. Thus V is absolutely continuous, with the displayed identities holding almost everywhere. Multiplication by $V^{-1}$ on both sides yields $A+A^\dagger=-BB^\dagger$. The equations integrate exactly since $(Vx)'=Ry$. Hence
$$
 x(r)=\sqrt{1-\eta}\,x(l)+\sqrt\eta\,
 (\langle g_1,y\rangle,\langle g_2,y\rangle)^T .
$$

The joint map from incoming to outgoing storage and line is unitary on $\mathbb C^2\oplus L^2(I)$. Its norm identity follows from $(\|x\|^2)'=|y|^2-|z|^2$. It is onto by solving the bounded linear equation backwards with given $z,x(r)$ and $y=z+B^\dagger x$. Thus it defines a linear CAR transformation by smearing, without requiring an infinite filled sea to have a vacuum Fock vector. With empty initial dots the final matrix is exactly $\eta[\langle g_i,K g_j\rangle]_{ij}$. A unitary followed by the two commuting number projections and tracing the initialized storage produces a normalized four-effect POVM on the input. No weak-coupling approximation or first-click stopping rule is used.

For a common ceiling $F=\max_{\rm settings}\,\operatorname{ess\,sup}_t (|g_1|^2+|g_2|^2)$, both settings can use $\|B\|^2\le\eta F/(1-\eta)$ and $\|H_d\|\le\eta F/[2(1-\eta)]$ by the inverse above. Fix the ceiling before randomization. For M7–M9 the same ceiling follows by bounding the sum by $|e|^2+|v|^2+|w|^2$. Equal admissible controls need not expend identical integrated power. The comparison is per prepared copy with matched aperture, efficiency, phase reference, bandwidth allowance, two storage levels and the same maximum control resources. Unrestricted processing on the captured signal modes only strengthens the benchmark.

The formula does not implement perfect efficiency with bounded controls. At $\eta=1$ the theoretical bound is the continuous limit of M2. Smooth compact profiles suffice for strict separation at any fixed positive efficiency below one. Approximate a chosen orthonormal pair in $L^2$ by smooth interior profiles and orthonormalize by the inverse square root of their Gram matrix, continuous near I. For column isometries $G,\widetilde G$, contraction of K gives a covariance error at most $2\eta\|G-\widetilde G\|$ by telescoping. For M7 the profiles have bounded interior derivatives and smoothing can be confined to endpoint strips of width $\delta T$. The norm error before orthonormalization is at most $\sqrt{2\delta T F}$. Sharp switching and an unlimited physical band are idealizations. Required switching rates and the accuracy at a given available bandwidth must be checked separately.

## Proposition M14 — CONDITIONAL source approximation

Assume lossless programmable rail mixing, identical velocities, adjustable finite delays and equilibrium auxiliary reservoirs. The inference problem starts with calibrated inputs. The following in-model preparation shows how to approach both inputs without announcing the label to the receiver, discarding failed captures or assuming a packet simultaneously compact in time and frequency. Auxiliary rails belong to the source, are identical resources for both measurements and are inaccessible at readout.

1. Start with one occupied upstream level on a rail filled below frequency $-M<0$. Approximate either target $f$ in line norm by a smooth normalized finite-duration $f_J$ with $\|f_J-f\|\le\delta$. Use the same duration and a common emission probability $0<p<1$. Put $D_s(t)=1-p\int_{-\infty}^t |f_J|^2$ and choose the scalar analogue of the passive equations with $B_s=-\sqrt p\,\overline{f_J}/\sqrt{D_s}$ and $H_d=0$. The initial level propagates as $\sqrt{D_s}$ and emits exactly $\sqrt p f_J$. The outgoing rail covariance is $L P_{<-M}L^\dagger+p|f_J\rangle\langle f_J|$, where L is the field-to-field contraction of this unitary and $P_{<-M}$ is the frequency projector. This includes scattering of the occupied background. It does not add a particle to a filled orbital by fiat. The outer-product error compared with $|f\rangle\langle f|$ is at most $1-p+2\delta$.
2. In a static unitary frequency filter feed this rail to the detector band and an ordinary sea $P_{<0}$ elsewhere. Here is a finite approximation. Use N arms, equal split, delays $j\Delta t$, $0\le j<N$, and a discrete Fourier transform. In port k the amplitude for the designated input is $a_k=N^{-1}\sum_j e^{2\pi i j(\nu\Delta t-k/N)}$. Use two copies of this network, the auxiliary set and an ordinary set. Swap the ports corresponding to a band strictly containing $[0.05/T,2.05/T]$ inside the positive half of one frequency period. Undo the ordinary transform and delays with complementary delays $(N-1-j)\Delta t$, recovering the common delay $(N-1)\Delta t$. In the designated ordinary output the auxiliary transfer after that delay is $W=\sum_{\rm swapped}|a_k|^2$. Feed every other input port from independent ordinary seas. Unitarity gives $0\le W\le1$ and covariance
$$
 (1-|W|^2)P_{<0}+W(L P_{<-M}L^\dagger+p|f_J\rangle\langle f_J|)W^\dagger .
$$
   For distance at least b from a selection boundary in normalized circular frequency, the wrong-port weight is at most $1/[N\sin^2(\pi b)]$ for $0<b<1/2$, by the geometric sum and $\sum|a_k|^2=1$. Take the period $1/\Delta t$ large enough to exclude aliases on any chosen compact range. Then N can be made large enough on that range. Other outputs are discarded, with no herald.
3. To bound errors for the finite list of detector settings let G be one of their two-column isometries extended by zero to the line. The difference of compressed covariances from the target has norm bounded by
$$
 1-p+2\delta+2\|(W-I)f\|+
 \|P_{<0} W^\dagger G\|^2+\|P_{<-M} L^\dagger W^\dagger G\|^2 .
$$
   This follows by the outer-product estimate and factoring each positive error term. Choose p and the truncation first, then the compact range covering the signal and the Fourier tails of the finite gate list to any prescribed tolerance. Use the port estimate on the signal and the compact negative range. Finally enlarge M for both preparations at fixed filters, since each of the finitely many transformed columns has an $L^2$ Fourier tail tending to zero. This proves finite approximability in the stated order for the observables used. It is not uniform approximation on the whole field or a cost estimate for fabrication.

Preparation requires a synchronized source, finite bias, coherence through all paths and cancellation of any source-dependent delay. The ideal approximation may be costly. Calibrate the actually incident pair by ensemble coherence tomography in separate runs before scoring, including distortions and unwanted holes. [F19 and G11](../../00-references/electron-coherence/) motivate such calibration. They do not certify these specific programmable controls. Leakage of a label via a side port, different clocks, heating or a class-dependent detector setting invalidates the test.

## Prediction M15 — CONDITIONAL on the channel, calibrated sources and count model

Blind the detector to the randomized balanced input. Reset both levels, program the pair, open one aperture, close, then record both charges on **every** trial, including 00 and 11. Compare the two prescribed decoders of [M9](ELECTRON-TEST.md) on disjoint equal-size samples. Retain raw rates by input and setting. The ideal success increment at 0.80 is about 0.00142023, with coincidence difference $p_-(11)-p_+(11)$ about 0.00284046. Repeating at 0.40 divides the increment by four. For scale only, at $T=100$ ps the input frequencies above the edge are 0.5 to 20.5 GHz. All predictions are theoretical. See the [rational enclosure](ENCLOSURE.md).

- Reverse the second rotation. Its optimized gain vanishes in the numerical example. Randomizing the v–w phase also erases the linear contribution. Indeed averaging the second-mode diagonal removes the cross term in (1) at the level of signed word probabilities. In this example $L=\eta c\sin^2\theta$ then lies between 0 and $1-k$. The e marginal is unchanged. A persistent increase under such scrambling challenges the mechanism.
- Test M11 with the individual connected rates, using separately calibrated charge confusion matrices. Collect source-off data to fit the sea independently. A background treated as a flat mode-independent population predicts no gain by M6. Verify equal marginal profiles, clock and loss in independent calibration. An intensity-only difference of the prepared signals, or a change of efficiency, can mimic a small label contrast.
- Test a finite occupied band using its own kernel and recomputed gates. M5 ensures existence of some improvement. It does not fix the sign for the particular odd test mode. A physical band edge in the **field anticommutator**, fractionalization, decoherence, unknown phases or non-Markov scattering requires a revised model.

## Proposition M16 — PROVED. Error budget

Let each actual two-mode state in each class and setting be within trace distance $\epsilon$ of its ideal state. Then any fixed success changes by at most $\epsilon$ because each decision is an effect and the trace-zero difference has positive part of trace at most $\epsilon$. Taking suprema preserves this bound, even for the full signal benchmark. A strict advantage survives a nominal gap above $2\epsilon$. Bounds only on word laws certify the two fixed decoders. Certifying a comparison with every POVM also needs the benchmark state bound.

For quasifree outputs a covariance operator-norm error $b$ implies trace distance at most $5b$. In two dimensions each determinant of M or $I-M$ changes by at most $2b$ by telescoping columns of contractions. The one-particle block in M2 changes in trace norm by at most $2b+4b$. Summing the three blocks and halving proves the estimate. Gate alignment, source and efficiency errors add by the triangle inequality. A wrong classical word with probability at most r costs a further r in success. For non-Gaussian states the covariance test alone is insufficient. For example, the equal mixture of 00 and 11 and the equal mixture of 10 and 01 have identical half-filled covariances and disjoint count supports.

For the equilibrium component alone, replacing a sharp step by the Fermi function at absolute temperature $\Theta$ changes the compressed covariance by at most $2\ln(2)k_B\Theta T/h$ before loss. Each normalized aperture waveform has squared Fourier amplitude at most T by Cauchy–Schwarz and the integrated absolute difference is twice $\int_0^\infty(1+e^{h\nu/(k_B\Theta)})^{-1}d\nu$. This conservative bound does not validate adding a pure orbital to a partially occupied band. Recalibrate the entire state including blocking. No operating temperature or charge precision has been demonstrated.

## Sampling rule fixed after simulation, before any data

**CONDITIONAL M17.** Assume independent preparations within each of four class-by-setting cells for the primary comparison. With $n=28\,195\,411$ trials per cell, all four empirical success rates are within 0.00030 of their expectations with probability at least 0.95. Indeed the centered Bernoulli log moment generating function has value and derivative zero at zero and second derivative equal to a tilted Bernoulli variance at most $1/4$. Integrating gives an upper bound $s^2/8$. Exponential Markov bounds at $s=\pm4a$ give two tails totaling at most $2e^{-2na^2}$ per cell. A union bound gives $8e^{-2na^2}\le0.05$ at $a=0.00030$. The empirical balanced gap then has sampling error at most 0.00060.

For example a total systematic allowance of 0.00025 per setting, including state and charge errors, leaves about 0.00032 positive margin after these sampling and systematic allowances. Reject the calibrated model at this test level if the empirical primary gap differs from its predicted value by more than 0.00110 plus any certified numerical tolerance. Use the unrounded prediction with a validated quadrature bound for an actual rejection decision. Secondary diagnostics require their own sample and multiplicity control. Slow drift or correlated trials invalidate the independent bound. The large sample and stringent calibration are limitations. No measurement has been made.
