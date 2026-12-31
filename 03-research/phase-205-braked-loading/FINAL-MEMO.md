# CLOSED · A sufficient tolerance box with an explicit clamp

## Record check

[Detuned rows](../phase-121-detuned-windows/FINAL-MEMO.md), [test](../phase-203-thermal-device-audit/FINAL-MEMO.md), [sources](bibliography/), [exact arithmetic](checks/). Route 204-1 reopens with changed modes and imperfect commands. Priority OPEN.

## BRK1 · NO-GO · Linear closure is not robust

With pole rate a>0 in inverse window units, zero initial state and successive constant commands A and −B of durations d and 1−d, the endpoint is

    x(1)=A(1−exp(−ad)) exp(−a(1−d)) − B(1−exp(−a(1−d))).

For 0<d<1 it vanishes for exactly one B. A zero command afterward only exponentially damps a nonzero endpoint. More generally an open-loop bounded command supported on [0,1] cannot force exact rest from zero for every rate in an open interval except by vanishing almost everywhere. Indeed the terminal condition implies ∫ exp(at)u(t) dt=0 there. Differentiating at an interior rate gives all moments of the bounded weighted command zero, hence it vanishes by polynomial density in L². This does not exclude approximate rest, a measured feedback stop or nonlinear barriers.

## BRK2 · PROVED · Positive-part barrier

Use T=1 ns. In scaled time let x'=a(u−x) with coupling β=max(0,x). This transfer function is an added hardware assumption. Take constant parameters per window in

    a ∈ [2.60,2.95],    A ∈ [7.6,8.4],    B ∈ [2.85,3.15],
    d ∈ [0.48,0.52],    |M| ∈ [38,42] cycles/window.

The commands are A then −B. Preserve the opposite carrier signs. Use two separate controls, each resting under zero command for at least one unit after its active window. All errors may vary according to an external schedule independent of the incoming line, private settings and outcomes. Initial rest is zero. The endpoint is bounded below by −3.15 by the positive averaging kernel. Once shown negative, a unit of rest puts the next initial value in [−0.24,0] since 3.15 exp(−2.6)<0.24. The coupling stays exactly off during this rest.

Write a₀,A₀,B₀ for lower endpoints and a₁,A₁,B₁ for upper endpoints. On rising, zero crossing occurs by 0.013 because A₀(exp(0.013 a₀)−1)>0.24. Let l=0.467. The peak is between P=A₀(1−exp(−a₀ l)) and Q=A₁(1−exp(−0.52 a₁)). The brake crosses zero strictly before the endpoint since exp(0.48 a₀)>1+Q/B₀. This closes the induction. While positive, the slope modulus is bounded by S=a₁ max(A₁,Q+B₁). The continuous zero extension lies in H¹ despite slope changes.

With r=exp(−a₀ l), integrating the lower rising curve and the triangle under the descending amplitude gives

    ∫β² ≥ A₀² [l−(1−r)(3−r)/(2a₀)] + P³/(3S).

For the falling term integrate the square of max(P−St,0) from the switch. Changing variables to β on each active portion gives ∫|β'|²=a(A+B)β_peak since the two quadratic endpoint terms cancel. Hence DTW1 gives carrier-centered spectral second moment ≤a₁(A₁+B₁)Q/(4π²). The [receipt](experiments/brake.txt) certifies peak rate below 44/ns, slew below 29/ns^(3/2) and action above 7.635. The controller state need not reset exactly.

## BRK3 · CONDITIONAL · Risk of missing the diagnostic

Use the TDA3 thermal range through 300 mK, independent gauge-invariant quasifree initial levels, isolation and the same trusted gate and readout assumptions. With V the preceding spectral bound and I the action lower bound, DTW2 gives each defect probability at most

    exp(−I)+exp(−38/6.26)+V/(20·6.26²)+V/(2·38²) < 0.013.

The residual term permits arbitrary initial occupation. Different deterministic profiles leave the full collection quasifree with orthogonal incoming windows. The two determinant tails for 250 defects per type now sum to at most 2(1.013^40/2)^250 < 10^(−15). The good-string mean and gate perturbation bounds in TDA3 are unchanged. The [check](checks/brake.py) uses rational series and a geometric remainder, including the coherent square-root cross term. Thus miss probability remains below 0.000041 and the two conditional nulls retain false issue below 0.000004 at 10000 trials. No experimental waveform or clamp was verified. In particular a physical barrier may have a smooth leakage tail. Next test a smooth response without assuming an exact corner at zero.
