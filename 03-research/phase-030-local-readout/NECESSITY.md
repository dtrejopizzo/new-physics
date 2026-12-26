# A necessary local depth from two incident tilts

## Record check

13 December 2026. Consulted the [entry](../../README.md), [rules](../../GUIDELINES.md), [brief](../../01-context/RESEARCH-BRIEF.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [routes through 029-24](../../05-meta-and-planning/ROUTES-INDEX.md), [design](DESIGN.md), [NP1–NP5](../phase-029-finite-collection/PASSIVE.md), [NI3](../phase-029-finite-collection/INTERFACE.md), [NC3](../phase-029-finite-collection/CAPTURE.md) and the [029 decision](../phase-029-finite-collection/DECISION.md). Project and context searches included site masks, free counters, affine phases, propagation cones, local depth, Bernstein and Chebyshev. Adding the folded geometry reopens 029-17 and 029-18. Retain the absolute throughput requirement of 029-24.

**CITED.** Searched arXiv, journal and web records for nearest-neighbor light cones in linear optics, single-particle verification and shallow circuits, and for finite differences, Bernstein inequalities, Chebyshev extrema and Riesz interpolation. For the classical sharp sup-norm derivative comparison see [Queffélec and Zarouf](../../00-references/local-necessity/1903.10801v1.pdf), pp. 3–5, Theorems 1.1–1.2, including the historical pointers in §1.2. See the [source record](../../00-references/local-necessity/) for the journal correction checked in follow-up. The derivative bound applied twice to a probability minus one half gives the weaker increment $n^2t^2/4$ below. We give the finite-increment proof directly. A [noisy optical circuit paper](https://doi.org/10.1038/s41534-025-01041-w) matched light cones in an indexed excerpt on propagation between modes. Full text there was inaccessible. For propagation, meshes, timed readout and the hardware and citation screens see [JP1–JP5](../phase-029-finite-collection/bibliography/PRIORITY.md) and [phase sources](bibliography/). No new hardware or patent claim. This is a calculation for the specified detector, with priority and a comprehensive citing-paper comparison left open.

**Selection.** After fixing the [design](DESIGN.md), a deterministic floating-point exploration over signed tilts of magnitudes .001 through .04 used momentum quadrature and the actual masks. Displacements of order .1 to .6 were also screened as possible additional constraints at higher interpolation nodes. For example near .2 the negative-shift residual exceeded .5 in norm, making the elementary triangle test ineffective there. A common root-mean-square residual bound on the small tilts sufficed for the integer exclusions. Separate weights gave larger margins. The two magnitudes, weights and action tests below are post-inspection choices. Only the final inequalities use the fixed-point check. No global optimization over incident probes is presumed.

## LN1 · PROVED · A shallow counter cannot resolve both signs arbitrarily well

Use the [NP1 contraction](../phase-029-finite-collection/PASSIVE.md) $C$ on the positive-direction orbital space. Put $z=Cf$, $s=\|z\|^2>0$ and $X|x\rangle=|x|\,|x\rangle$ on the collected sites $41\le|x|\le384$. The independent mirrored reference succeeds with probability s. Count all load and collection failures as rejections. With inner product linear on the right, for every incident vector h the unnormalized rejection is
$$
 \langle h,Qh\rangle
 = \|h\|^2-s\|Ch\|^2+s\langle Ch,RCh\rangle,\qquad 0\le R\le I .
$$
Here R acts on **collected** signal modes. Given the setting, average the classical rejection rule over the reference law conditional on its success. The remaining effect is $U^\dagger D U$, with D a diagonal contraction between zero and identity and U the one-signal unitary. Average these effects over the independent settings. Vacuum tracks local to columns just require compression back to the initially occupied modes. Internal labels are spectators throughout. This argument uses neither factorization of the classical decision rule nor any lower bound on the number of outputs.

For depth at most $d\ge1$, a row of U traced backwards first meets at most two adjacent columns. Each further layer extends the two ends by at most one apiece. Thus R vanishes at column separations greater than
$$
 n=2d-1 .
$$
This includes shallower settings by padding identities. Column-local mixers can be absorbed at the input. Mixing two different arriving rows **after** the circuit counts as an additional gate layer if required by the design. Extra nonlocal routing, uncharged coherent processing at the counters, or a second carrier interacting with the signal would change the argument.

Let $D_t=e^{itX}$ and $b(t)=\langle D_t z,RD_t z\rangle/s$. This bounded real trigonometric polynomial lies in $[0,1]$ and has degree at most n. For $0\le t\le\pi/n$,
$$
 \frac{b(t)+b(-t)}2 \le b(0)+\sin^2(nt/2).
 \tag{1}
$$
Indeed its even part is a polynomial of degree at most n in $y=\cos t$. Interpolate at $y_j=\cos(j\pi/n)$, $0\le j\le n$. For $y_1<y<1$ the cardinal weights at $j\ge1$ have signs $(-1)^{j+1}$ by counting negative factors. The weight at zero lies in $[0,1]$ by its product formula. Substituting one at odd j and zero at positive even j can only increase the value. With the zeroth datum also set to zero the resulting interpolant is $(1-T_n(y))/2$ by the defining cosine formula for $T_n$. Restore the zeroth datum with its weight and use continuity at both ends. Depth zero gives constant b. This extremal argument for the polynomial alone need not be tight for a physical R.

## LN2 · PROVED · An incident mixture with known loss

Use $u=\epsilon(p)=4(1-\cos p)$, $v=4\sin p$ and $I=[p_0,p_1]$ corresponding to $.05\le u\le2.05$ on $0<p<\pi$. The unit incident target is $f(u)=\cos(\pi(u-1.05)/2)$ on that interval, zero elsewhere, in energy measure $du$. For a signed tilt $\theta=\pm t$ define the unnormalized incident packet
$$
 h_\theta(u)=
 {\bf1}_{I\cap(I+\theta)}(p)
 \sqrt{\frac{4\sin(p-\theta)}{v}}\,
 f(\epsilon(p-\theta))\,
 e^{80i(u-\epsilon(p-\theta))}.
 \tag{2}
$$
In momentum measure the wavefunction is multiplied by $\sqrt v$. On an infinite lead at time 80 this prescription shifts its freely propagated momentum amplitude by $\theta$, then clips to I. Without clipping, the spatial multiplier there would be $e^{i\theta x}$ with **signed** x. It would be incorrect to impose either this identity on the finite apparatus or an exact ramp in the folded coordinate. The following norms include clipping, both signs of the outgoing position, the launch mask, the open ends and the collection mask.

Write $m_\theta=\|h_\theta\|^2$, $o_\theta=|\langle f,h_\theta\rangle|^2$ and
$$
 l_\theta=m_\theta-s\|Ch_\theta\|^2,\qquad
 r_\theta=\sqrt{s}\,\|Ch_\theta-D_\theta z\|.
$$
Use bars for the arithmetic mean over signs. Choose $0<\lambda_\theta<1$. Put
$$
 M=\overline{\lambda m},\quad O=\overline{\lambda o},\quad
 K=\overline{\lambda l}+
 \overline{\frac{\lambda}{1-\lambda} r^2}
 +s^2-1+s^2\sin^2(nt/2).
$$
Prepare $h_\theta/\sqrt{m_\theta}$ with probability $\lambda_\theta m_\theta/(2M)$, withholding the sign from the detector. Its mean rejection $q_{\rm mix}$ and aligned rejection $q_f$ obey
$$
 M q_{\rm mix}\le q_f+K,\qquad
 q_f\ge (M-O)/4-aM-K
 \quad\text{if}\quad Q\succeq (I-|f\rangle\langle f|)/4-aI .
 \tag{3}
$$
For the first bound the triangle inequality gives $\sqrt s\|R^{1/2}Ch_\theta\|\le s\sqrt{b(\theta)}+r_\theta$. Apply $\lambda(x+r)^2\le x^2+\lambda r^2/(1-\lambda)$ and average using (1) and $q_f=1-s^2+s^2b(0)$. The stipulated operator guarantee then requires $M q_{\rm mix}\ge (M-O)/4-aM$. Equivalently, one can test both normalized packets separately and form the weighted mean afterwards. The mixture does not presume a classical promise on unknown inputs. A violation on even one sign already disproves the all-input guarantee. Every wider model agreeing on these incident packets and the reference inherits the obstruction.

## LN3 · NUMERICAL · Continuum exclusions and control

The [reviewed calculation](checks/necessary.py) and [receipt](experiments/necessary.txt) give $s\simeq .999985935$ and aligned pair loss about .00002813. Use $(\lambda_+,\lambda_-)=(.969,.990)$ at $t=.014$ and $(.984,.989)$ at $t=.006$ radians per site. The bounds below are rounded outwards. The two rightmost columns compare the maximum allowed by the cap and locality with the minimum required by quarter leakage, both at $a=0$.

| Maximum d | t | Necessary $q_f$ exceeds | Tested cap | $q_{\rm mix}$ below | Required $q_{\rm mix}$ above |
|---:|---:|---:|---:|---:|---:|
| 15 | .014 | .008363 | .005 | .047670 | .051102 |
| 16 | .014 | .002654 | .000141 | .048537 | .051102 |
| 17 | .006 | .000274 | .000141 | .010194 | .010329 |
| 17 | .006 | .000274 | .000043 | .010095 | .010329 |

Consequently at least **16 layers** are necessary for .005 and **18 layers** for either tighter ideal cap. These numbers concern maximum depth across settings. For instance at depth 15 compare $q_{\rm mix}$ against $(1-O/M)/4$ on the first mixture. Its gap exceeds .003432 if $q_f\le.005$. This is an absolute test with the same fresh reference and loss defaults. Agreement on this pair alone cannot certify a universal lower effect. Preparing (2) requires control of the indicated amplitudes and phases, in addition to the reference and readout clock. Any preparation error must enter the experimental probability budget.

**Robustness.** Even allowing $a=.001$ and increasing each cap by .001, (3) requires $q_f>.007383$ at depth 15 and $q_f>.001675$ at depth 16. Thus at least 16, 17 and 17 layers, respectively, survive this relaxation. In particular a uniform .0005 systematic budget per mean cannot rescue these shallower circuits, even if the observed requirements themselves allow .0005 slack on each side and one first transfers them back to the ideal circuit by another .0005. This is a sensitivity calculation. The monitored trial still has only the stated .0005 total systematic allowance. The last two rows of the table have smaller margins and give no such robust exclusion of depth 17.

**Error check.** From this phase run

    python3 -I -S -B -W error checks/necessary.py

No external inputs or random samples are used. As in [NP5](../phase-029-finite-collection/PASSIVE.md), the launch amplitudes on sites $-j$ are integrals of $h_\theta(u)e^{32iu-ijp}/\sqrt{2\pi v}$ for $1\le j\le384$. The script integrates on the intersection in (2), using 400 equal panels with 21 equally spaced nodes per panel, including endpoints evaluated from inside. Write $w=\epsilon(p-\theta)$ and $v_0=4\sin(p-\theta)$. Then
$$
 w=4-(4-u)\cos\theta-v\sin\theta,\qquad
 v_0=v\cos\theta-(4-u)\sin\theta .
$$
The shifted endpoint uses the opposite angle. The same rule integrates $m_\theta$ and the complex overlap before taking its absolute square.

On a complex disk of radius .008 around any real point of integration, $|v|\ge\sqrt{.042(8-2.058)}>.499$, $|v'|<8$, $|p'|<1/.499$ and $|(u-w)'|<.113$. The positive real branches continue on each disk, since v and $v_0$ start above .63 at the center and vary by less than .065. The flux ratio $|v_0/v|<1.12$ and both cosines have modulus below 1.01. The launch phase has imaginary part bounded by $.008(32+384/.499+80\cdot .113)<6.5$. Thus 4000 bounds all integrands, continuing squared real amplitudes by their analytic formulas. By the real interpolation remainder applied after rotation to the direction of the error, Cauchy's estimate and the NP5 nodal product bound $20!$ on $[0,20]$, the integrated error per entry is below
$$
 8000\,\frac{20!}{20^{21}}(.005/.008)^{21}<5\cdot10^{-10}.
$$

Arithmetic uses units $h=10^{-32}$, integer square-root floors and exact rational weights before final scaling. Machin's formula checks the value of $\pi$ within h. As in NP5 the reduced exponential series through degree 56 costs less than $10^4 h$ for fixed reduced input, with less than $10^3 h$ additional error from phase reduction. The new endpoint formulas therefore cost below $10^5 h$, and rounded nodes below $2\cdot10^5 h$. On real nodes the velocity derivative bound 8 and the displayed formulas give errors below $10^7 h$ for $v,w,v_0$. Ratios use $v>.63$ and $v_0/v>.9$ on the integration segment. Allowing the multipliers 80 and 32, errors in the amplitude and initial phase factors are below $10^{10}h$. The unit orbital factor $(4-u-iv)/4$ is iterated at most 384 times, giving the same loose bound for its powers by telescoping. Even allowing $10^{13}h$ for a full unweighted integrand, total absolute weight below 2000 and rounding each of 8001 scaled weights by h relative to the computed interval, the arithmetic error per integrated entry is below $10^{-12}$. The rounded interval length itself contributes at most $2\cdot10^5 h$ times the weight norm on a unit interval times the integrand bound.

The [NP5](../phase-029-finite-collection/PASSIVE.md) open-chain sine transform and phase multiplication are unchanged. Their arithmetic contribution is below $10^{-12}$ in vector norm from the same entrywise bounds. Thus the norm error per collected vector is below $2\cdot 10^{-8}$ by summing the 384 squared launch errors and using contraction. The error of s is below $5\cdot10^{-8}$. The two vector errors, the phase multiplier and the error of $\sqrt s$ cost less than $10^{-7}$ in each residual norm, using $s>.99$ and distance at most two. The script adds this allowance **before** squaring the residual and applying its potentially large multiplier. It uses $10^{-6}$ absolute error each on $M,O,\overline{\lambda l}$ and $s^2-1+s^2\sin^2(nt/2)$, sufficient by the quadratic norm bound and $|\lambda|\le1$. These allowances also cover the action calculation below. Rational inequalities use unprinted values. The receipt truncates positive lower bounds and rounds up the tested mixture upper bounds to nine decimal places.

## LN4 · PROVED · A clock bound even with variable pulse lengths

At [NI3](../phase-029-finite-collection/INTERFACE.md) prices a full disjoint layer occupies $2\pi/200$ dimensionless time, or .5 ps at $T=100$ ps and $E_0=h/T$. Hence LN3 requires 8 or 9 ps of slots within the [NC3](../phase-029-finite-collection/CAPTURE.md) 300 ps allowance after the 112 time units of free flight. This charges only the local layers. Storage, fixed routing, counting, synchronization and reporting share the remaining allowance. The depth statement itself gives no speed limit for arbitrarily short pulses.

For a separate bound, allow piecewise continuous Hamiltonians H on the stored modes, block diagonal in singletons and disjoint allowed pairs at each instant. Include all changes of neighbors. Put
$$
 A=\int \max_{|j-k|=1}|H_{jk}(\tau)|\,d\tau
$$
in the same dimensionless units, maximizing over modes in adjacent columns and taking zero when no such pair is active. Both $[X,H]$ and $[X,[X,H]]$ have norm at most this instantaneous maximum by the direct sum of two-site blocks. Evolve D backwards to R and denote by $A_u$ the accumulated integral after u units of backwards evolution. Then
$$
 \|[X,R_u]\|\le A_u,\qquad
 \|[X,[X,R_u]]\|\le A_u+2A_u^2.
$$
Indeed the initial commutators vanish. In the first commutator equation remove homogeneous unitary conjugation. The remaining source has norm at most $2\|[X,H]\|\|R_u-I/2\|\le A'_u$. In the second, the source from the double commutator of H is bounded the same way, and the two cross terms together by $4A'_u A_u$. Integration proves both inequalities. The argument permits a final column-local count effect commuting with X. All operators are finite matrices.

Since $|b''(t)|\le \|[X,[X,R]]\|$, a common action bound A across settings replaces $\sin^2(nt/2)$ in (1)–(3) by $t^2(A^2+A/2)$ without a degree restriction. For randomized costs the mean of $A^2+A/2$ also suffices. A bound on the mean action alone does not control this second moment.

**NUMERICAL consequence of LN3.** Bounding the positive increment with $s^2\le1$, $A\le14.6$ would require $q_f>.005797$ by the first mixture. With the second mixture $A\le16.3$ would require $q_f>.000185$. For spectrum in $[0,200]$, subtract $100I$ on each pair to see that the instantaneous maximum is at most 100. Thus at $T=100$ ps the maximum duration must exceed **2.32 ps** or **2.59 ps**, respectively, at the three ideal caps in their two groups. A norm bound 200 alone, allowing negative energies relative to the controller zero, gives half those time bounds. This accounts for bounded local hopping during the stored signal readout only. Unrestricted collective controls, long links and extra signal-dependent postprocessing are outside the result.
