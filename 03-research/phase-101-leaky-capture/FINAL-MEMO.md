# CLOSED · A leaky register for the single delayed bit

## Record check

[Design](DESIGN.md), [prior work](bibliography/), [CACT1](../phase-085-capture-action/FINAL-MEMO.md), [SC1–3](../phase-086-smooth-converter/FINAL-MEMO.md), [SBC1–3](../phase-100-single-bath-counter/FINAL-MEMO.md). This prices capture after the controlled interaction. The interaction itself still needs a realization.

## LCP1 · PROVED · Exact scalar feasibility

In dimensionless time x measured in spectator apertures let the register obey

    z' = −(β²+γ)z/2 + β y + sqrt(γ) e

with real programmable β, constant leakage rate γ≥0, independent parasitic input e and desired stream y. The register is read at 1+d with d≥0 and β zero outside [0,1]. As in CACT1 the outputs subtract the corresponding coupling times z from each input. Differentiating |z|² gives incoming minus outgoing squared amplitudes, so the terminal row is normalized including the initial register. The map preserves CAR on that row.

For a prescribed real normalized waveform v vanishing at both ends, Lipschitz on the unit interval, demand terminal amplitude sqrt(η)v(x) from y. Let q(x) be the squared propagator from x to readout. Then q(1)=exp(−γd), q'=γq+ηv² and β=sqrt(η)v/sqrt(q). Hence

    q(x)=exp(γx)[exp(−γ(1+d))−η∫_x^1 exp(−γs)v(s)² ds].

A finite-action solution exists exactly when

    η ∫_0^1 exp(γ(1+d−s)) v(s)² ds < 1.

Necessity follows from positive q(0) for finite integrated β². Sufficiency follows by substitution and the positive lower bound. The coupling is unique almost everywhere. Therefore any peak and first-derivative limits can be tested on this formula. With a first-order pole β+τβ'=u and zero initial coupling, a drive bound is exactly the essential supremum test on u, with no impulse at the ends. Strict inequality excludes unit transmission even for zero leakage. For γ>0 the weighted integral also prices idle delay.

## LCP2 · PROVED · Sufficient controls and arbitrary port filling

Use SBC2's v, η=0.98, γ=1/200, d=1/2. Then q≥1−γ(1+d)−η=1/80. The SBC2 bounds give |v|≤(a/b₀)/(1−0.044)<1.25 and |v'|<625 a.e. Thus |β|<12 and |β'|≤625/sqrt(q)+6(144+γ)<6600 since q'/q=β²+γ. A pole time T/1000 requires drive amplitude below 19 in these units. Physical coupling and drive scale by T^(−1/2), derivative by T^(−3/2), leakage rate by T^(−1). Charge sensing at readout is ideal.

The terminal annihilator is sqrt(η) times the v field plus sqrt(1−η) times a normalized independent noise field combining e and the initial register. For an even ancillary state independent of signal and spectator, its mean occupation p lies in [0,1] and cross terms vanish. The click effect is η n_v+(1−η)p I. Thus the weighted coherence equals

    η h_perfect + (1−η)(1−p+p exp(iθ))D.

The unknown filling can be fully occupied. The modulus is at least η[1−0.272²/2]−(1−η)|D| by SBC2 before thinning. This also explains why substituting a vacuum click law for a hot port would be unjustified.

## LCP3 · CONDITIONAL · Combined experiment

Adopt SC1–3 for the signal receiver with half-sine rails, signal bandwidth W_s and capture duration 100/W_s, independent exterior replacement, converter phase reference, stable common phase error, equal bit errors, loss and control bounds as specified there. The spectator bandwidth is separately 0.75/T. Assume independent outgoing streams available after the interaction, independent receiver ancillas, and a trusted random source rotation by zero or π on rail one. Multiply the signal sign by the corresponding ±1. This tag commutes with the controlled interaction and reverses w. No signal storage waiting for the spectator result is needed.

More explicitly, for each word the unnormalized disk cross term is linear in w and all diagonal terms are independent of w. Lower signal degrees cannot link complementary occupation words. Thus tag averaging cancels every offset even when it depends on the spectator result. The four-field term of SC2 is the same scalar times a common rotation on both parity axes. Its modulus exceeds 0.99 by SC3. The two-axis delayed moment therefore has gain modulus at least 0.99 times the LCP2 lower bound, without requiring the unknown phase or filling to be supplied to the estimator. Assume fresh stationary repetitions and an accurately tagged unit standard.

The [exact check](checks/) uses the SBC3 discarded bound and gives gain above 0.91. Set cutoff 0.81, keeping 12000 calibration and 88000 inference shots. SBC3's reciprocal bound gives worst risk below 62 per million. The comparator still has every adaptive single-copy signal POVM with perfect control and known bath law, with worst risk above 72 per million. It can also implement the source sign rotations by absorbing them into its measurement.

## Remaining obstacle

This conditional point combines register models. It does not establish experimentally attainable peak rates or simultaneous phase stability. The largest unpriced step is access to the outgoing fields after a nonlocal band-filter interaction conditioned on the incident rail number. A strictly time-ordered traveling-wave implementation must confront that dependence before this can count as a hardware protocol.
