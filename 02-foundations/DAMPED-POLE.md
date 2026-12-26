# Finite response and continuous dephasing in one orbital analyzer

## Record check

13 December 2026. [Frozen question](../03-research/phase-039-training-cost/DESIGN.md#finite-pole-dephasing-frontier), [screen](../03-research/phase-039-training-cost/bibliography/), [routes](../05-meta-and-planning/ROUTES-INDEX.md) through 039-522. Reopen 039-520 with a time-dependent supporting curve. Retain the [GOP apparatus](ORBITAL-ACTION.md), the exact merged [Z2 effects](../03-research/phase-006-modular-reconstruction/RECONSTRUCTION.md), one extra bit, state-blind erasure $\eta=4/5$ and no coherent ancilla. The aperture here is the time available to drive an already registered orbital qubit. It is separate from the temporal window for the filled-sea capture detector.

## Decision

**NUMERICAL GOQ3.** For $T=100$ ps, $\tau=10$ ps, $\Omega_{\max}/(2\pi)=2$ GHz and $T_2=1$ ns, the supremal relative improvement in the minimum Fisher eigenvalue lies between **24.09973979% and 24.09974025%**. A resonant pulse lasting approximately 92.4648474 ps, with zero drive for the rest, gives **24.09964590% to 24.09964820%**. These are bounds in a specified Markov model. The gap is under .0001 percentage points. The earlier 7.09%–25.69% bracket was conservative. Both designs retain the same six coarse effects. The information is per incident particle, for reconstruction on the specified two-orbital span.

**NUMERICAL GOQ4.** With the same drive and line, strict gain at 100 ps requires coherence time above a critical value in (240.43129, 240.43132) ps. At the threshold only the old information floor is attainable. At 1 ns coherence the minimum segment duration for that floor is in (80.738336, 80.738337) ps. Strict gain requires more. These thresholds charge the causal reset of the transverse field. They exclude routing, phase preparation, count and reset of the charge sensor.

## GOQ1 · PROVED · The outer response curve

Write $\Gamma=1/T_2$ in inverse ps and $\Omega_{\max}=\pi/250$ radians per ps. A transverse two-component drive obeys $\tau\dot\Omega+\Omega=b_c$, $\|b_c\|\le\Omega_{\max}$, with $\Omega(0)=\Omega(T)=0$. Detuning along z may be any bounded piecewise continuous waveform, with no common bound across designs. The dephasing term is $\Gamma(\sigma_z\rho\sigma_z-\rho)/2$ during the entire segment. The clock, sign conventions and loss are those of GOP4. We first treat $0<T\le100$ ps and $0<\Gamma\le .005$ per ps. Larger rates will be excluded by comparison. The undamped case is GOP1–2.

By GOP2 the following physical-time envelope bounds the field norm and is itself attainable along any fixed transverse axis,
$$
 f(t)=\Omega_{\max}\min\{1-e^{-t/\tau},\, e^{(T-t)/\tau}-1\}.
$$
Its area is below 1.083 radians. Work in the real transverse–axial plane for a resonant field. Define
$$
 \Phi(0)=I,\qquad
 \Phi'(c)=\Phi(c)
 \begin{pmatrix}-\Gamma&f(c)\\-f(c)&0\end{pmatrix},
 \qquad
 \Phi(c)=\begin{pmatrix}V&X\\ W&Z\end{pmatrix}.
$$
Right multiplication matters. The second column is the final observable when propagated backwards from z through the physical prefix $[0,c]$. Equivalently, as c grows the newly included slice acts first on that observable. A prefix ending before reset serves initially as a bound, not an allowed stand-alone pulse.

**Angular comparison.** Propagate any allowed observable backwards from the count. Its length R and acute angle $\theta$ from z obey
$$
 \dot\theta\le f(T-s)-\Gamma\sin\theta\cos\theta,\qquad
 (\log R)'=-\Gamma\sin^2\theta ,
$$
in elapsed backward time s. There is no equator crossing since the total area is below $\pi/2$. Detuning contributes no polar speed. These inequalities follow directly by resolving the adjoint Bloch equation, including at the pole almost everywhere. For a fixed final angle, its smallest possible polar history in this relaxation waits at zero and then uses equality until the end. Indeed a history dipping below that equality solution during its positive part cannot catch up by scalar comparison with a Lipschitz right hand side. Before departure it is already bounded below by zero. An equality trajectory starting at zero at $s=T-c$ has final vector $(X(c),Z(c))$ and positive angle thereafter. Increasing c strictly increases the final angle by strict comparison. This covers every possible angle from zero to the response at c=T. The least history minimizes integrated squared transverse fraction and therefore maximizes final radius. Every allowed vector is radially inside this curve at its angle.

**Signs and curvature.** We have $Z,V>0$ and $X>0>W$ for $c>0$. To see the first-column signs propagate the transverse unit vector backwards through a prefix. Its angle toward negative z travels by at most $1.083+\Gamma T/2<\pi/2$ since the dephasing drift toward the axis is at most $\Gamma/2$. It moves strictly inside that quadrant. The second-column signs follow from the angular comparison. The determinant is $e^{-\Gamma c}$. The squared-coordinate slope is
$$
 \frac{dX^2}{dZ^2}=-k(c),\qquad
 k(c)=\frac{X V}{-Z W}>0 .
$$
Indeed $X'=fV$, $Z'=fW$, $V'=-fX-\Gamma V$, $W'=-fZ-\Gamma W$. The off-diagonal entry of $\Phi\Phi^\top$ satisfies
$$
 XZ+VW=-2\Gamma\int_0^c V(t)W(t)\,dt>0 .
$$
Consequently
$$
 (\log k)'=f\det\Phi\left(\frac1{XZ}+\frac1{VW}\right)<0
$$
in the interior. Thus $X^2$ is strictly concave as a function of $Z^2$. Its supporting line at any interior point bounds **all** physical settings, including nonresonant pulses, since both weights in $X^2+kZ^2$ are positive and radial contraction can only decrease this sum.

## GOQ2 · PROVED · Exact supremum and the attainment distinction

If $X(T)\le\sqrt2 Z(T)$ use $c_*=T$. Otherwise let $c_*$ be the unique interior solution $X(c_*)=\sqrt2 Z(c_*)$. Write $X_*,Z_*$ for the corresponding components. The ideal design upper bound for the weakest central direction is
$$
 B=\eta X_*^2/2 .
$$
For an endpoint solution X increases throughout, so half the transverse trace proves this. For the interior solution use the support inequality on every setting. The transverse trace plus k times the axial entry is at most $\eta(X_*^2+k Z_*^2)=(2+k)B$. Even granting the complete setting and count cannot evade this constraint. Postprocessing takes conditional means of the score and cannot increase its covariance. The open-ball worst case cannot exceed the central bound.

If $X_*<\sqrt2 a$ with $a=\sqrt{27/(8\pi^2+27)}$, the six required effects are impossible since alone they give $\eta a^2 I$ at the center. At an endpoint with $X_*\ge\sqrt2 a$ the resonant envelope attains B. Use the GOP1 two-azimuth construction with these actual X and Z. Its only geometric requirements are $X\ge\sqrt2 a$ and $X\le\sqrt2 Z$. Antipodal outcomes ensure the center is a worst case.

At an interior point the bound is a **supremum** when $Z_*>a$. Use full f throughout with fixed drive direction, zero detuning on $[0,c]$ and constant detuning D on $(c,T]$. The latter part acts first in the backward equation. For an initially axial vector let u denote the complex transverse coordinate on that part. Its equation is $\dot u=(-\Gamma\pm iD)u+f(T-s)z$ up to a constant phase. Integrating by parts against the oscillatory exponential gives the uniform bound
$$
 |u|\le (4\Omega_{\max}+\Gamma T\Omega_{\max}+T\Omega_{\max}^2)/|D|.
$$
Here the boundary terms cost at most twice the peak, the variation of the unimodal f at most twice the peak, and $|\dot z|\le\Omega_{\max}$. The axial deviation is at most $T\Omega_{\max}\sup|u|$. The remaining prefix is contractive in Euclidean norm, so convergence to the curve is uniform in c. For sufficiently large finite D, continuity in c brackets an exact isotropic angle on opposite sides of $c_*$. Any such roots approach $c_*$ by uniqueness. Correct the azimuth by rotating the command direction. Use the three-axis relabelling of GOP1 with the actual attained axial component. It restores the six effects exactly and approaches B.

For $\Gamma>0$ no admissible bounded waveform attains an interior support equality. The supporting point is unique by strict concavity, and radius equality would require the observable to remain exactly axial for the initial backward wait. Its transverse drive must then vanish there. Equality on the positive part requires norm f almost everywhere there. This contradicts continuity at the junction since $f(c_*)>0$. Randomization cannot average strictly suboptimal supporting values to equality. If an interior solution had $Z_*=a$, even the merged effects would be infeasible. None of the reported feasible boundary thresholds uses that exceptional case. The detuning limit is used only to identify a supremum. The close finite witness below never uses detuning.

## GOQ3–4 · Numerical audit and thresholds

Run `python3 -I -S -B 02-foundations/damped-pole.py` at the root. The [interval program](damped-pole.py) and [receipt](damped-pole.txt) use ps, deterministic inputs and outward endpoints in units of $10^{-10}$.

* At 1 ns the 100 ps upper curve crosses isotropy at prefix c between 88.6004600 and 88.6004601 ps. This is **not** a command cutoff. It omits the unavoidable trailing field from the propagation on the relaxed curve. Monotonicity of Z gives the enclosure.
* For a realizable resonant design use the entire envelope for a shorter segment L, then stay off. The terminal idle period leaves the z observable unchanged. The sign of $X_L(L)-\sqrt2 Z_L(L)$ changes across 92.4648473 and 92.4648475 ps. Pick a root by continuity. To enclose the unknown root's radius, extend both envelopes by zero. They are ordered as L increases and their integrated difference is at most $\Omega_{\max}\Delta L$ by GOP2. Variation of constants with contractive propagators therefore costs less than $2.6\cdot10^{-9}$ in the endpoint vector across this bracket. The resulting information is in [.2529853167,.2529853215] versus the upper [.2529855081,.2529855091].
* At 1 ns the shorter-duration feasibility bracket uses $X_T(T)-\sqrt2 a$. For fixed rate the backward envelope $f_T(T-s)$ increases pointwise as T increases, as does the physical-time envelope after padding. The angular comparison gives a strictly increasing terminal angle. The transverse endpoint also increases in the stated range. To see this interpolate the padded fields pointwise. The first variation of X at a slice is the row $(V,X)$ for its prefix applied to $(z,-x)$ of its remaining tail, integrated against the field change. This is positive because the prefix row angle plus tail angle is below $\pi/2$. The row angle follows the clockwise two-coordinate rotation with damping drift of magnitude at most $\Gamma/2$, and the tail angle is bounded by its area. Their sum is at most $1.083+\Gamma T/2$. Idle before a shorter backward trajectory contributes no angular motion from z. Thus all shorter durations fail. Longer available intervals can keep the first strictly successful design and idle after it.
* For fixed T=100 ps the rate comparison uses the same scalar inequality. At a larger rate a positive-angle path is a strict subsolution of the smaller-rate equation whenever the angle is positive. Every such terminal angle is reachable on the smaller-rate relaxed curve with a no-larger polar history and strictly larger radius. Hence the maximum X strictly decreases with rate on the checked range, since X increases along each curve. The threshold bracket uses $T_2=240.43129$ and 240.43132 ps, where the full envelope ends below the isotropic angle on both sides. Higher rates, even outside the range, are excluded by the smaller-rate bound at the failing endpoint. Lower rates can strictly improve by the endpoint construction or by approaching an interior optimum. At the crossing itself full resonant action just reproduces the old floor.

### Validated integration

The [checker](damped-pole.py) brackets pi by the alternating Machin series. Integer interval arithmetic uses scale $10^{32}$. The filter switch is bracketed by testing the sign of $2-e^{-t/\tau}-e^{(T-t)/\tau}$ on both sides. Exponentials are computed on arguments divided by 16, using degree 32 with remainder below $10^{-34}$ for absolute arguments at most .625, then squaring four times. On each analytic branch use Taylor steps of at most 2.5 ps in each row of $\Phi$, with the coefficients of f generated by the exponential recurrence. For step size h and Taylor variable equal to elapsed fraction of the step, row coefficients obey
$$
 u_{n+1}=\frac h{n+1}\sum_{j=0}^n f_j v_{n-j},\qquad
 v_{n+1}=-\frac h{n+1}\left(\sum_{j=0}^n f_j u_{n-j}+\Gamma v_n\right).
$$
On a complex disk of radius 10 ps the analytic extension of either branch is bounded in modulus by $\Omega_{\max}(1+2e)$, using $e^{(T-t)/\tau}\le2$ on the physical falling branch. Starting from the true contractive real propagator, straight-line continuation gives norm below 9 by the integrated matrix norm bound. Cauchy's estimate then bounds the degree-28 discarded tail by $12/4^{29}$ per coordinate. No differentiability across the command switch is assumed. The initial floating Runge–Kutta estimates only selected the brackets.

## GOQ5 · CONDITIONAL · Direct test of the attainable design

For L in the certified short-pulse bracket use the forward maximum command until $L-10\log(2/(1+e^{-L/10}))$ ps (about 85.53434 ps), then the reverse command until L, then zero. Use three directions as in GOP1, choose k uniformly and retain the count t. Flip it to form j with probability about .05116705, calibrated by $(1-a/Z_L(L))/2$. This is a population relabelling after readout. Check the merged effects independently. The exact formulas target the mathematical isotropic root. Pulse and calibration errors belong in the report-law budget.

For the [GOP6–7 sign test](ORBITAL-ACTION.md) the worst-state classical simulation distance is about .023019, compared with .029021 without damping. Blind the hidden z preparation sign s, score $st$ with zero for misses and use the midpoint $\eta(a+Z_L(L))/2$ near .426857. Require the stipulated .0001 TV accuracy per input under each model including erasure. At 27,000 independent balanced random launches the signed margin m after calibration satisfies $27000m^2>14$, so the wrong crossing probability is below $\exp(-7)<.001$ per hypothesis. This distinguishes the recording architectures. The experiment is not powered to distinguish the nearly equal ideal upper and lower information values. It does not demonstrate a fabricated device or universal uncertainty law.

**OPEN.** Determine which routing, spectator mismatch and switching tolerances can be certified together on an electronic interface. The finite common detuning cap is a separate control question. The unrestricted mask game is unchanged.
