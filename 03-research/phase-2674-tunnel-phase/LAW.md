# A binary signal receiver can generate the four sea words
## Record check
[CB2673](../phase-2673-cascade-budget/LAW.md), [CR2669](../phase-2669-complex-rival/LAW.md), [SQ2668](../phase-2668-sea-quadrature/LAW.md), [GS](bibliography/). Reopen 2673-6 under separate barrier phase control. Priority open.

## TP2674A · CONDITIONAL · Interface
Use the same disk, fixed sea receiver, half-filled resets and loss ports, taper, timing and thermal assumptions as CB2673. Take zero parasitic perturbation and zero hopping. Grant programmable signed coupling magnitude times a continuous phase to both arms, allowing one receiver to leave its second collector idle. The phase resource is explicitly additional to the real-only benchmark. The target is the unchanged SQ2668 four-word channel. The simulation assumes known stable response, while the separate fitted risk uses signed standards.

## TP2674B · PROVED · One collector
For setting j=1,2 use the single test vector √η χ(e₀+i e_j)/√2 with η=4/5, where e_j denotes the real time profile. The capture equation uses the conjugate row w, so that the occupation tests this vector. Put v(t)=exp(Γ(t_end−t)/2)w(t). Program k=v/√(1−∫_t^end |v|²). Differentiating the denominator gives exactly w after damping, with positive denominator by CB2673B. The scalar computation uses |k|² and retains the complex phase. The auxiliary state is half filled, so the bit is exactly the first marginal of CR2669B. The same support and norm estimates as CB2673C give peak below 2.25 and derivative below 19 (the scalar drift factor is 1/2). No coherent storage beyond the aperture.

## TP2674C · PROVED · Phase through zeros
Write a=π/2, k₀=2j+1 and x=t/a. Integrating the band cosines gives temporal profiles proportional to (−1)^j k₀ a cos t/((k₀a)²−t²). Factoring out a real signed scalar leaves, up to conjugation,

    (k₀²−x²) + i (−1)^j k₀(1−x²).

The real scalar contains cos t divided by the product of the two denominators, with removable zeros at the four poles. The displayed complex polynomial never vanishes on the real line. The taper and the loss compensation do not rotate it. Thus no phase jump at a dark instant is needed with signed magnitude. For s=x² the absolute angular derivative in t is

    2√s V / [a((s−U)²+V²)],
    U=2k₀²/(1+k₀²),  V=k₀(k₀²−1)/(1+k₀²).

Bound 2√s by (s+U)/√U and |s−U|V/((s−U)²+V²) by 1/2. The result is at most (2U/V+1/2)/(a√U)<1 for both settings. The line traced by the polynomial as s increases has monotone angle. Its angular change from zero to infinity is π/2+2 arctan(1/k₀), by its endpoint directions and the fact that a line missing the origin sweeps less than π. Thus total variation over the finite aperture is below π+4 arctan(1/3)<4.44 radians. At the illustrative 3 GHz half-bandwidth this gives |phase derivative|/(2π)<3 GHz in physical units. No hardware claim follows.

A local rephasing of the collector removes the coupling phase and adds a level detuning of magnitude |φ′|, leaving final occupation invariant and rephasing the independent half-filled noise. Therefore zero hopping does not mean zero coherent control cost. If this detuning is counted, the former tiny action allowance cannot be silently extended to this program: already the phase swept from t=0 to t=a exceeds 0.1 radians for both settings.

## TP2674D · PROVED · Stochastic simulation
Write the signal click means as μ+Lθ. In the untapered ideal case μ_j=11/30 and L=0.8 I. From CR2669C each intercept differs by at most 2d and each slope by at most d, d=1/50000. Write the desired sea word as p_w+D_w θ. Its intercept is at least 0.13−e with e=16d; its main slope has absolute value at most 0.16+e and the other at most e. Define B_w=D_w L⁻¹. Then ||B_w||₁≤b=(0.16+2e)/(0.8−2d) by the row-sum inverse bound. Its secondary component is at most (e+bd)/0.8 by multiplying back.

For each requested setting choose that signal axis with probability 0.995 and the other with 0.005. With chosen label i of probability q_i and bit n output word w with probability

    p_w + B_wi (n−μ_i)/q_i.

The terms sum to one as the slope sum vanishes. Positivity with margin 0.001 follows from F using |n−μ_i|≤19/30+2d. Averaging gives the exact target law for every θ. Repeat independently conditional on simulated history for adaptive demands. This is an experiment comparison using a randomized label and one observed bit per accepted copy, not deterministic recovery of two individual clicks.

## TP2674E · PROVED · Paid risk and carrier control
Use 2n−1 for the direct fitted estimator. Its symmetric slope floor exceeds 1.599 by D. The same 17999 targets and four groups of 8000 signed standards per axis plus two shared retries as in SQ2668D give RMS below 0.0183. This estimator does not require the stochastic kernel.

In contrast, multiplying all scalar couplings of the undriven real cascade by one common exp(iωt) in retarded time leaves its triangular drift unchanged (the off-diagonal uses k₂ conjugate(k₁)). Each effective field row is then a common frequency translation of a real even temporal row in the undriven signal family. Its spectrum is real. Constant port phases can be removed by independent level rephasings for occupation readout. Thus the off matrix remains real and packet derivatives imaginary antisymmetric after real frequency blocking. Both marginal and coincidence derivatives vanish by EB2670D. The argument covers a common carrier shift with the specified centered real rows, not distinct ramps, asymmetric effective signals or extra coherent output mixing.

## TP2674F · NUMERICAL · Checks
[Controls](checks/), [output](experiments/control.txt). The sign convention for the measured quadrature is fixed in B; conjugating the test reverses its slope. The phase bound is sufficient, not minimal. The hardware availability and physical cost of independent barrier phases remain open.
