# CLOSED · A delay witness without envelope matching

## Record check

[489-1](../phase-489-phase-shielding/FINAL-MEMO.md) reopens with a different measurement. [Search](bibliography/). Priority OPEN. The short support, gain interval, phase cycling and delay grid are post-design choices. This is a separate witness experiment, not a replacement for the CTS tag supply.

## RDW1 · PROVED · A sign-definite continuum coherence

Use [CAB1](../phase-484-cascade-action/FINAL-MEMO.md) with just two ordered modes and empty input field. Take nominal action-time rates 2 and separate unknown amplitude multipliers in [.99,1.01], constant during a pulse, so actual rates a,b are in [1.96,2.05]. Total integrated coupling action is 2(a+b)≤8.2. Use real nonnegative HTC1 capture shape g of unit norm, zero endpoints, peak ≤4.111, Lipschitz constant ≤15000, supported in an unknown interval of length W=.1 inside the unit aperture. For example the positive nominal NIC1 profile qualifies. Write s for the cumulative action coordinate and w=dF/ds as in CGF1 (the weak parameter remains .0001). Then R=√s′=g/√w, with R²≤18. The observed emitted amplitude in physical time is ψ(t)=R(t) f(s(t)), with survival treated as no count. No pulse matching or measurement of s is used.

Prepare the fixed initial vector (1,i)/√2 in the real stage convention. In action time write f=(f₁+i f₂)/√2. Solving the triangular evolution gives

    f₂(s)=√(2b) exp(−bs),
    f₁(s)=√(2a) exp(−bs) [exp((b−a)s)−2b∫₀ˢ exp((b−a)x) dx].

The derivative of the bracket is −(a+b) exp((b−a)s). Thus for 0≤v<s≤1,

    Im(conj(f(v)) f(s)) = √(ab)(a+b) ∫ᵥˢ exp(−b(s+v−x)−ax) dx
                         ≥ 2·1.96² (s−v) exp(−2.05(s+v)).

In particular the sign is independent of both gains and of the envelope. A real mixture in this same basis and with real dynamics has identically zero imaginary two-time kernel by linearity. This null hypothesis also includes arbitrary mixtures of real emitted waveforms with at most one electron.

## RDW2 · PROVED · One interferometer and a uniform delay

Use a balanced split into two paths with the second input empty, delay one path by d, and recombine with relative phase σπ/2+φ, where σ is a fresh fair sign. Record σ times the output occupation difference integrated over both pulses, oriented to read the positive quadrature. Include no-click outcomes as zero. In the ideal case the output amplitudes are (ψ(t)±exp(i(σπ/2+φ))ψ(t−d))/2. Subtracting their integrated intensities and averaging the signed score yields

    cos(φ) C(d),    C(d)=Im ∫ conj(ψ(t−d)) ψ(t) dt.

There is no second copy. If the two detectors independently retain an occupied port with respective efficiencies, the score mean gains their arithmetic mean η. The imbalance term cancels under the sign average. Require η≥.8, |φ|≤.2 radians, no dark counts and a shared offset, actual delay and port efficiencies independent of the fresh sign. The interferometer supplies a complex phase standard. The time gate includes the full delayed output.

For d uniform on [0,W] the mean of C equals the ordered double integral over physical times divided by W, since the pulse spans at most W. On the positive support R≥R²/√18. Apply this twice to the nonnegative RDW1 integrand, then substitute action coordinates using R²dt=ds. This substitution remains valid through plateaus by the cumulative distribution transform. Hence

    E C ≥ 2·1.96²/(18W) ∫₀¹ ∫₀ˢ (s−v) exp(−M(s+v)) dv ds
        = 2·1.96²/(18W) · (1−2M exp(−M)−exp(−2M))/(2M³),

where M=2.05. The lower bound exceeds .112869. A single fixed nonzero delay need not give overlap for all support configurations.

## RDW3 · PROVED · Finite settings, timing error and decision

Choose uniformly among 10^6 midpoint delays over [0,W] with actual error ≤10^−7 in aperture units, requiring nonnegative physical delay. The output is zero-extended. Since w≥.9999 and its logarithmic derivative is H≤1/9999, differentiation gives |R′|≤15017 almost everywhere. The generator has norm below 9 by its Frobenius norm, the output row norm is below 3 and the state norm is ≤1 by flux. Thus |f|≤3, |f′|≤27, and ‖ψ′‖₂≤15017·3+5·27·18<50000. Translation and Cauchy–Schwarz with ‖ψ‖₂≤1 imply a Lipschitz constant 50000 for C. Midpoint rounding and actual delay error together cost ≤.0075 in the average. Since C is nonnegative at every nonnegative delay, the efficiency and phase lower factors .8 and .98 apply even if they depend on the chosen delay. The [check](checks/delay.py) and [receipt](experiments/delay.txt) certify conditional mean above .082609 for the target and exactly zero under the real null.

Use 6000 fresh attempts. Declare the complex target when the sample mean exceeds .04. Select the delay independently after preparation, with the sign randomized independently of all nuisance choices. Pulse and gain parameters may depend on past records within the bounds. Each score lies in [−1,1]. For a centered conditional score the logarithmic moment generating function is ≤t²/2 because its second derivative is a tilted variance ≤1 and the value and slope vanish at zero. Iterating and optimizing Markov gives each one-sided error ≤exp(−6000·.04²/2)<.01. This is a worst-case testing guarantee, not an observed frequency. The control cost includes 6000 preparations and resets, two paths, a phase switch and one selected delay per trial. The resolution and low dispersion assumptions have no laboratory validation here.

## RDW4 · NO-GO · A phase reference is necessary for this claim

If an untrusted relative π/2 phase can be added to the second stage at preparation, the real vector (1,1)/√2 can generate exactly the target at the input to the real cascade. No downstream statistics identify which preparation occurred. Likewise unsigned direct timestamps obey PHS4. This witness excludes mixtures real in a specified calibrated basis. It is not a contextuality test, a refutation of classical wave interference, or a demonstration of detector-independent complex quantum mechanics.

## OPEN

Unknown internal sign reversals invalidate the positivity step. The phase-sensitive result uses two rates near 2 and does not impose the high-release, near-flat tag envelope of PHS3. Can the same device both supply the required tags and certify the phase resource without prior knowledge of the envelope?
