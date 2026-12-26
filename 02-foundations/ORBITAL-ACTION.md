# From orbital information to tunnel action

## Record check

13 December 2026. [Design and extension](../03-research/phase-039-training-cost/DESIGN.md#resource-law-for-the-two-orbital-analyzer), [literature screen](../03-research/phase-039-training-cost/bibliography/), [routes](../05-meta-and-planning/ROUTES-INDEX.md) through 039-515. Keep the [Z2 packets](../03-research/phase-006-modular-reconstruction/RECONSTRUCTION.md) and [GOO3 six coarse effects](EXACT-REFINEMENT.md). The extra bit can be redesigned. Keep independent erasure $\eta=4/5$ with one unsplit null. The [earlier orbital interface](../03-research/phase-030-local-readout/MODEL.md) also distinguished routing from analyzer control. This is a separate vacuum one-electron experiment from the Fermi-sea occupation detector.

## Apparatus and accounting

On the two adjacent cells fold the first and second half of each cell into separate tracks with common local coordinate $u\in(0,L/2)$. The operation on the two-cell subspace is a norm-preserving change of coordinates to four tracks. Both lobes have shape $2\sin(2\pi u/L)/\sqrt L$. On the first cell the track amplitudes are $(s_+,s_-)$ and on the second they are $(s_-,-s_+)$ with $s_\pm=\sqrt{(1\pm a)/2}$ and $a=\sqrt{27/(8\pi^2+27)}$. Change the sign of the last track and exchange the two second-cell tracks. The half-cell label now factors out of every input, leaving the cell qubit. This uses the zero boundary traces at the cuts. No discontinuity is introduced into the specified packet by the phase step. No claim about a different continuous input follows.

Mix the two cell rails identically on each half-cell track and sum counts with the same output rail. Assume coherent routing, aligned longitudinal packets and identical propagation of the spectator coordinate. In a comoving or stored model the bounded one-particle Hamiltonian on the tracks is identity on the spectator tensored with
$$
 H(t)=\frac{\hbar}{2}[\Omega_x(t)\sigma_x+\Omega_y(t)\sigma_y+\delta(t)\sigma_z].
$$
It is self-adjoint on the full track Hilbert space for real bounded piecewise continuous controls. It preserves particle number. The packet kinetic energy bound is the Z2 preparation constraint. No additional excitation, dispersion mismatch, leakage into other transverse modes or reservoir is included in H. The routing, phase setting, preparation, reset, charge readout and independent loss require separate calibration and time. No device presently in the record is asserted to realize this transfer.

A setting selects a unitary followed by a binary output-rail count. Allow classical random settings and postprocessing to $(j,k,t)$, with $j,t=\pm1$ and $k=0,1,2$. No free retained setting beyond that record. No coherent ancilla or intermediate count. The six effects after forgetting t must be exactly
$$
 E_{jk}=\frac{\eta}{6}(I+j b\,e_k\cdot\sigma),\qquad
 b=\sqrt3 a,\quad
 e_k=\sqrt{2/3}\,u_k+\hat z/\sqrt3 ,
$$
where $u_k$ are the three transverse unit vectors with azimuths $2\pi k/3$. The $e_k$ are orthonormal. Optimize the least Fisher eigenvalue per incident electron, at the center or in the worst case over the open Bloch ball. A single electron yields one report. Reconstruction requires repeated preparations.

## GOP1 · PROVED · Sharp information law for a bounded rotation

Write A for the maximum available transverse action $\int\|\Omega_\perp\|dt$, with all fixed-axis areas up to A available. For the ideal rail measurement, the angle from z of the *unlabelled* measured axis is at most $\min(A,\pi/2)$. In fact the derivative of $U^\dagger\sigma_z U$ is $iU^\dagger[H,\sigma_z]U/\hbar$, of Bloch speed $\|\Omega_\perp\|$. A constant transverse direction at zero detuning attains the required shortest rotation. To measure azimuth $\phi$, use the drive vector $(\sin\phi,-\cos\phi,0)$ times the envelope.

Assume independent unobserved azimuth error with real first harmonic $\gamma\in[0,1]$ after correcting any mean phase. Symmetric rail decision errors with probability p give $m=1-2p\in[0,1]$. Thus a polar angle $\theta$ produces effective Bloch vector
$$
 m(\gamma\sin\theta\,u+\cos\theta\,\hat z).
$$
This model describes a shotwise misalignment. Continuous dephasing is treated separately below. Put
$$
 \theta_*=\arctan(\sqrt2/\gamma),\qquad
 \theta=\min(A,\theta_*),\quad
 X=m\gamma\sin\theta,\quad Z=m\cos\theta .
$$
If $m\gamma=0$ the target is impossible. Otherwise the exact condition and optimum are
$$
 \boxed{X\ge\sqrt2 a,\qquad J_{\min}^{\rm opt}=\eta X^2/2.}
$$
Strict gain over the six original effects requires strict inequality. Equivalently a plateau at least as good as the original needs $m>a$ and $\gamma\ge\sqrt2 a/\sqrt{m^2-a^2}$. When feasible the first admissible angle is $\arcsin(\sqrt2 a/(m\gamma))$. The plateau is $\eta m^2\gamma^2/(2+\gamma^2)$.

**Converse.** Grant the full setting and count. At the center their Fisher matrix is $\eta$ times the mean outer product of the effective vectors. Merging labels averages score vectors and cannot increase this matrix by conditional variance. If $w$ is mean squared ideal axial component then $w\ge\cos^2(\min(A,\pi/2))$. The least eigenvalue is bounded by
$$
 \eta m^2\min\{w,\gamma^2(1-w)/2\}
$$
using the axial entry and half the transverse trace. Optimizing w gives the stated ceiling. The required merged effects already give $\eta a^2 I$ at the center, so the inequality is necessary even for reproducing the six effects.

**Attainment.** Use two azimuths per k at the same polar angle. Let $p_\pm=(1\pm a/Z)/2$. Choose transverse unit vectors $u_+,u_-$ with
$$
 p_+u_+ - p_-u_-=(\sqrt2 a/X)u_k .
$$
Their possible resultant lengths fill $[a/Z,1]$ by the cosine law. This contains the target since $X\le\sqrt2 Z$. Rotate the same construction by 120 degrees for successive k. Select k uniformly and branch d with probabilities $p_d$. Record the rail count t and let $j=dt$. Summing t leaves exactly the six required effects. Because $(j,t)$ determines d the full record retains the setting. The rotation average gives transverse eigenvalues $\eta X^2/2$ and axial eigenvalue $\eta Z^2$. At any interior state r each antipodal count pair multiplies its central contribution by $1/[1-(v\cdot r)^2]$ for its effective vector v. Hence the center is a worst case.

**Plateau shortcut.** At $\theta_*$ take both azimuths equal to $u_k$. Only three programmed axes are needed. Write $y=m\gamma/\sqrt{2+\gamma^2}$. The analyzer measures the noisy axes $\sqrt3 y\,e_k$. Keep the count t and report j as t flipped with probability $(1-a/y)/2$, independently of the input. The coarse law is preserved on every promised state. Three projective settings are minimal for a positive least eigenvalue in this model since each supplies at most one rank-one central Fisher contribution. In the ideal case the extra bit simply keeps the rail sign before the randomized relabelling. This construction changes the physical analyzer upstream. Reversing a randomization of old Zak data would not implement it.

## GOP2 · PROVED · Drive limits in physical units

Assume a causal first-order line $\tau\dot\Omega+\Omega=b_c$, $\|b_c\|\le\Omega_{\max}$ with zero envelope at both ends and no command slew constraint. Permit an opposite signed command for active reset. The maximum usable action in duration T is
$$
 A(T)=2\tau\Omega_{\max}\log\cosh(T/(2\tau)),\qquad
 T_{\min}(\alpha)=2\tau\operatorname{arcosh}\big(\exp[\alpha/(2\tau\Omega_{\max})]\big).
$$
Forward integration bounds the amplitude by $\Omega_{\max}(1-e^{-t/\tau})$ and backward integration bounds it by $\Omega_{\max}(e^{(T-t)/\tau}-1)$. Their minimum is attained along a fixed direction by switching the command from maximum forward to maximum reverse at $t_s=\tau\log[(1+e^{T/\tau})/2]$. Integrating the differential equation yields area $\Omega_{\max}(2t_s-T)$. Scale both commands to obtain any smaller area. The field never reverses during reset. A positive-only command or finite command slew invalidates the attaining schedule.

For the full ideal information ceiling $\eta/3$, GOP1 needs $\theta_*=\arccos(1/\sqrt3)$. If one insists on the exact [GOO3 twelve effects](EXACT-REFINEMENT.md), the largest polar angle instead equals $\arccos(a-\sqrt{1/3-a^2})$. Each nonzero contribution to a rank-one effect is on that same ray, so no mixture of smaller polar angles can supply the most tilted effect. GOO3 attains the larger bound. Both records have identical coarse effects and information floor. Their extra bits have different laws.

## GOP3 · NUMERICAL · Transparent parameter choices

Assume $\Omega_{\max}/(2\pi)=2$ GHz and $\tau=10$ ps. The off-diagonal energy ceiling in frequency units is $|H_{12}|/h=1$ GHz. The one-pole small-signal bandwidth is $1/(2\pi\tau)\simeq15.92$ GHz from the transfer modulus $1/\sqrt{1+\omega^2\tau^2}$. The maximum 100 ps action is between 1.082441 and 1.082442 radians. These specifications concern a **mixing segment**, not an arrival window or count duration.

| Model | First feasible time, ps | Plateau time, ps | Plateau minimum Fisher | Relative gain |
|---|---:|---:|---:|---:|
| Ideal registered rails | 77.1213 | 89.8821 | .266667 | 30.81% |
| 1% symmetric count flips and harmonic .95 | 83.3963 | 91.7896 | .238901 | 17.19% |
| Phase corrected, second half swap omitted | 91.3484 | 95.2505 | .217160 | 6.53% |

These are rounded thresholds, not recommended settings at strict equality. The exact old GOO3 labels require about 120.8362 ps in the ideal line. The comparison holds the line and control capabilities fixed. The six merged effects have minimum information about .203857 throughout. An ideal 100 ps command for the three settings uses scale $\theta_*/A(100\,\mathrm{ps})$ on both command segments and relabelling probability about .062832. Count flips here refer to additional unintended mistakes before relabelling.

The last row follows by tracing the unresolved half-cell track. With sign correction only, its two states have inner product $2s_+s_-=\sqrt{1-a^2}$. This multiplies the transverse components by that factor. Without either correction or exchange the inner product is zero and the uniform rail analyzer cannot realize the six effects at any time. The obstruction presumes no later measurement of the unresolved half-cell tracks.

## GOP4 · PROVED · Continuous dephasing during control

Replace the shotwise errors by the generator $\Gamma(\sigma_z\rho\sigma_z-\rho)/2$ in addition to Hamiltonian evolution, with perfect registration and count. Use $T_2=1/\Gamma$ in the absence of drive. Start with instantaneous command response and bounded $\|\Omega_\perp\|\le\Omega_{\max}$. In backward time evolve the measured z observable under the adjoint equation. Measure time in units $1/\Omega_{\max}$, put $r=\Gamma/\Omega_{\max}$, and write X for the transverse length and Z for the axial component, initially 0 and 1. A fixed resonant drive gives
$$
 X'=Z-rX,\quad Z'=-X,\qquad
 X(s)=e^{-rs/2}\sin(ws)/w,\quad
 Z(s)=e^{-rs/2}[\cos(ws)+(r/2)\sin(ws)/w],\quad w=\sqrt{1-r^2/4}.
$$
For $0\le r\le1/\sqrt2$ define $s_*$ as the first solution of
$$
 w\cot(ws_*)=1/\sqrt2-r/2 .
$$
At this point $X_*=\sqrt2 Z_*$. Over all durations, waveforms and randomized settings, the highest possible least information is $\eta Z_*^2$. Requiring the six effects is feasible precisely when $Z_*\ge a$ in this range. The three-setting recipe with $y=Z_*$ attains it.

**Converse.** For general controls let $\theta$ be the acute polar angle and R the length. Away from the axes, and almost everywhere throughout by continuity of the polar motion,
$$
 (\log R)'=-r\sin^2\theta,\qquad
 \theta'\le 1-r\sin\theta\cos\theta .
$$
The Hamiltonian contributes at most unit angular speed toward the equator, and detuning has no polar component. For finite time R is positive. Integrating the derivative of the following exponent gives
$$
 R\le R_*(\theta)=\exp\left[-\int_0^\theta
 \frac{r\sin^2 u}{1-r\sin u\cos u}\,du\right].
$$
The bound holds also after reversals. The fixed resonant trajectory attains it through the first equator. In the squared coordinates $(Z^2,X^2)$ its slope is $-1+2r\tan\theta$, increasing as the horizontal coordinate decreases. At $\theta=\arctan\sqrt2$ the slope is nonpositive for the stipulated range. Put $k=1-\sqrt2 r$. The supporting line gives $X^2+k Z^2\le(2+k)Z_*^2$ for the trajectory and every radial contraction. It persists under mixing, so the transverse trace plus k times the axial entry bounds $(2+k)$ times the minimum eigenvalue. This establishes the ceiling for all settings and all subsequent classical processing.

The integral strictly decreases the attainable radius at a fixed positive angle as r increases. For $r>1/\sqrt2$ even the reachable radius at $r=1/\sqrt2$ is an upper bound at each angle. This follows by using that smaller rate in the integrated inequality. It already precludes the six effects. Thus no larger rate can restore feasibility. This check avoids extrapolating the underdamped formulas into an overdamped regime.

## GOP5 · NUMERICAL · Damping thresholds and a finite-pole bracket

The ratio at which $Z_*=a$ lies between .441864 and .441865. At 2 GHz drive this means $T_2$ between 180.0945 and 180.0950 ps at the boundary. Shorter coherence below that interval excludes the target even without the pole, hence also with it. The instantaneous-response threshold is not asserted sufficient for a finite pole.

For the 10 ps pole and 100 ps segment, take $T_2=1$ ns as an example. Use the same fixed-axis waveform scaled between zero and full amplitude. In backward time the signed polar angle obeys $\dot\theta=\Omega(T-t)-\Gamma\sin\theta\cos\theta$. At full scale it cannot cross below zero or reach the equator since its total applied area is below $\pi/2$. Its final value is at least $A(100\,\mathrm{ps})-.05>1$ radian. At zero scale it is zero. Continuous dependence on amplitude therefore supplies the desired angle $\arctan\sqrt2$. The radius is at least $e^{-.1}$. Calibrate the flip using the attained $y=R/\sqrt3$. The guaranteed fractional gain is at least $e^{-.2}/(3a^2)-1>.07098$. The instantaneous ceiling gives a gain below .25686. This leaves a genuine finite-response optimization gap. The shotwise error example in GOP3 is separate.

## GOP6 · PROVED · Exact simulation distance on the entire orbital qubit

For the plateau analyzer at $y\ge a$, ask for the smallest worst-state total variation distance from any classical processing of the original continuous Zak parent, with the same independent erasure. The answer is
$$
 \boxed{d=\eta(y-a)/2 .}
$$
For the lower bound choose equiprobable z basis preparations with hidden label s. The full Zak hit has posterior mean $a j_0$ for the half-cell sign $j_0$. Every classical reported sign t satisfies $\mathbb E st\le\eta a$ with zero on erasure. The new retained sign has $\mathbb E st=\eta y$ since $e_k$ has z component $1/\sqrt3$. The statistic has range two. For the upper bound take the Z2 sign and bin as t and k, then generate j by the same independent relabelling as in the target. On any Bloch vector u the distance is
$$
 \eta\sqrt3(y-a)\sum_k|u\cdot e_k|/6\le\eta(y-a)/2 .
$$
Equality holds at either z basis state by orthonormality and equal z components. This simulator need not keep the old merged record exactly. The full-ball result concerns the three-setting design. The different [GOO4 simulation distance](EXACT-REFINEMENT.md) concerned the older twelve labels on two states only. Minimum time, information and distinguishability from classical processing are distinct objectives.

## GOP7 · CONDITIONAL · A direct sign test

Hold the full recorded laws on each hidden preparation within .0001 TV of their respective models, including independent erasure, preparation error, bit retention and analyzer effects. Take independent balanced z preparations. Blind the device to s. Score $st$ after unblinding, including misses as zero. The cut $\eta(a+y)/2$ leaves margin $\eta(y-a)/2-.0002$ on either side. The variable has width two, so Hoeffding gives error below $\exp(-7)<.001$ per tested hypothesis at the following sufficient counts.

| Model | Ideal cut (approximate) | Incident count |
|---|---:|---:|
| Registered | .432859 | 17,000 |
| 1% flips and .95 harmonic | .420506 | 52,000 |

Use the formula for the cut. A simulator cannot access hidden preparation labels. Test preservation of the six effects separately on a tomographically complete calibration set, and estimate the three-axis information from those data. The sign test alone does not certify the Fisher floor. As a matched control, erase t and check that the six retained outcomes agree with the Z2 predictions. No experimental run, device readiness or priority clearance is claimed.

## Reproduction

Run `python3 -I -S -B 02-foundations/orbital-action.py` at the root. [Interval checker](orbital-action.py) and [receipt](orbital-action.txt). Endpoints are reported in millionths of each indicated unit. The script brackets pi by the alternating Machin expansion, uses outward rational arithmetic at $10^{-28}$ resolution, integer square roots and degree-72 Taylor polynomials with a common exponential remainder on $[-7,7]$. Time comparisons use the exponential and hyperbolic cosine relation without taking numerical inverse functions. Each monotone crossing is bracketed by opposite signs. The first pilot stopped when a nested interval overlapped zero. The final version keeps the last proven bracket if its width is below $10^{-7}$ and otherwise fails. The decreasing critical-radius test uses both endpoints.

**OPEN.** Close the continuous-dephasing finite-pole gap, and test whether the four-track interface and controls can be approximated within a measured error budget. Keep these distinct from the unrestricted mask game and from any universal reformulation.
