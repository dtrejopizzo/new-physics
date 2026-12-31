# CLOSED · Identification and rates at a phase jump

## Record check

[494-1](../phase-494-affine-gate-phase/FINAL-MEMO.md) reopens with full timestamps. [Search](bibliography/). Priority OPEN. Band widths, constants and the modulus formulation are post-design. This phase studies phase estimation alone, not the joint witness guarantee of AGP3.

## CDR1 · PROVED · The population jump

Use [CPR1](../phase-492-conjugate-phase-readout/FINAL-MEMO.md) and [SDR1](../phase-493-single-delay-phase/FINAL-MEMO.md) including their shape promises, 96-stage auxiliary, real envelope, two conjugate settings, fixed common gain, phase cycling, delay d in [.01695,.01705] and constant mean port efficiency ≥.8. The unknown start y is fixed, L=.03, join z=y+L, ramp length ρ=.0003. Require exact common timestamps without jitter or unknown registration error between direct and interferometric runs. Replace the affine phase by an arbitrary repeated continuous instrumental offset δ(x) in output time. The receiver is fixed to direct tags or this one balanced delay with both port times retained, including all failures. There is no independent phase standard observing δ.

The direct tag density is positive on both open lobes by STW1, so its support identifies y. Write B(x)=1 on (z,z+d) and zero elsewhere. This indicates that x and x−d lie in different blocks wherever both amplitudes are nonzero. Averaging the two conjugate quadrature settings as in SDR1 gives complex signed density

    a(x) exp(iφ B(x)−iδ(x)).

For 0<|x−z|≤.01125 the pair stays inside the support and the delayed endpoint is on the first plateau. The intervening segment contains at most .0006 of ramp. Thus the same derotated carrier bound as SDR1 holds. At x the modulus floor is reduced at most by min(1,|x−z|/ρ). Consequently a(x)≥11 min(1,|x−z|/ρ), with the numeric factor checked below. The unconditioned port sum density is at most 17 by SDR2. These local bounds need no smoothness beyond the inherited shape class.

The complex density divided by its modulus has continuous representatives on each open side. The ratio of right to left limits is exp(iφ). Thus equal full laws imply equal phase modulo 2π. The density at the join itself vanishes. This recovers the information lost when AGP4 discarded a neighborhood of the join.

## CDR2 · PROVED · Finite upper bound including localization

Assume a known continuous nondecreasing concave modulus ω with ω(0)=0, so |δ(x)−δ(x′)|≤ω(|x−x′|) for a real lift. Set D(h)=h min(1,h/ρ)². For N=5m attempts use m direct trials and m per conjugate and quadrature combination. Estimate z by L plus the earliest registered direct time, declaring failure if none. The probability of missing the first h/4 of the support is ≤exp(−4mD(h/4)): the unconditioned density is at least .8·.996 times the squared modulus, whose first strip integral is ≥.96 A² D(h/4)/3 by the ramp floor (A²=1/.0592). Take 0<h≤.005.

Use the two strips at distances h through 2h to the left and right of the estimated join. On localization success each strip stays on the correct side, between .75h and 2.25h from z. The averaged population phasor on each side differs in angle from its limiting direction by at most b=ω(2.25h), for b<π/2. Its magnitude is at least

    M_h=11 h min(1,.75h/ρ) cos b.

Report the argument of the right sample phasor times the conjugated left one, counting a zero phasor as failure. By the two supporting lines per sector and the [AGP2](../phase-494-affine-gate-phase/FINAL-MEMO.md) Bernstein argument, for 0<θ<π/2 with u=M_h sin θ the probability of circular error above 2(b+θ), including localization failure, is bounded by

    exp(−4m D(h/4)) + 4 exp(−m u²/(17h+2u/3)).

Condition on direct data before applying concentration. No independent-strip assumption is used. The [check](checks/jump.py) and [receipt](experiments/jump.txt) use m=20000, h=.0035, ω(h)=6.5h and θ=.1. Here .75h>ρ. Radius .302375 radians has failure below .034658. This covers nonlinear Lipschitz profiles but assumes sharper timing than AGP.

## CDR3 · NO-GO · Continuity without quantitative control

Fix the nominal trapezoids, the start, d and gain. Compare φ=0, δ=0 against φ=Δ, δ=Δ B_h. Here B_h ramps linearly from zero to one over [z,z+h] and from one to zero over [z+d,z+d+h], agreeing with B elsewhere up to endpoints. Direct laws are identical. On the two strips a single interfering arm is close to the lobe zero, the undelayed arm on the first and delayed arm on the second. Elsewhere the relative phase agrees exactly.

Use squared Hellinger distance defined by the integral of squared root-density differences. At each output time remove a global phase from the second pair of path amplitudes to match the stronger reference arm (choose the arm away from the join). This is legitimate for time-resolved counting, not arbitrary coherent postprocessing across times. Only the near-zero arm incurs amplitude discrepancy, at most Δ times its modulus for 0≤Δ≤π. Balanced mixing preserves squared norm and taking absolute values contracts it. Each near-zero arm before splitting has squared amplitude ≤17 min(1,(h/ρ)²) by the nominal ramp and STW1. No-emission probability is unchanged and detection loss is a common stochastic postprocessing. Hence per trial squared Hellinger distance is ≤34 Δ²D(h), even ignoring the splitting factor. This holds uniformly for either auxiliary and all commanded quadratures. Multiplication of conditional affinity bounds gives transcript TV ≤√(34N Δ²D(h)) including classical adaptation among these settings.

For any fixed N take Δ=π and send h to zero. Worst failure for any radius below π/2 is at least 1/2 by two-point testing in the limit. Unrestricted smooth offsets also suffice by replacing linear ramps with the smooth steps of AGP4 within the same strips. Population identification therefore does not imply uniform finite-shot identification.

## CDR4 · PROVED · Sharp fixed-confidence order

For a fixed nonzero modulus as in CDR2, choose h_N solving N D(h_N) ω(h_N)²=1 for sufficiently large N. Then h_N tends to zero. In CDR3 use h=h_N and Δ=ω(h_N)/12. The ramp is admissible since its increments are bounded by Δ min(1,|x−x′|/h) and ω is concave. TV is below 1/2, giving worst failure at least 1/4 for radii strictly below ω(h_N)/24. The lower bound grants exact knowledge of the envelope and location.

For the upper bound choose h=h_N and θ=Kω(h_N). Concavity gives b≤2.25ω(h_N). For any fixed K and all large N the cosine exceeds 1/2 and sin θ≥θ/2. Thus the second exponent is bounded below by a positive constant times K², using u≤11h. Localization failure vanishes since D(h/4)≥D(h)/64. Choosing K large proves matching order at any fixed failure level in (0,1/4), with integer rounding handled by discarding fewer than five trials. For ω(h)=C h^α, 0<α≤1, the asymptotic radius is

    Θ(C^(3/(2α+3)) (ρ²/N)^(α/(2α+3))).

In particular the Lipschitz exponent is 1/5. This is an asymptotic statement after h_N enters the ramp, not a fit to the 100000-trial example. The extra two powers of h arise because the interfering amplitude vanishes linearly while the other path still carries counts. The earlier root-N argument used a smaller nuisance class.

## OPEN

The lower bound covers this one delay with direct and conjugate records. It need not survive a second independent observation of the same instrumental phase. Does simultaneous access to two delays sharing a time-dependent nuisance restore root-N recovery without resolving a vanishing-amplitude jump?
