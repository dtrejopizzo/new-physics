# CLOSED · A continuously running two-pole chain

## Record check

[348-1](../phase-348-slew-bank/FINAL-MEMO.md) reopens by removing endpoint reset and changing both the drive class and tap shapes. [Search](bibliography/). Priority OPEN. Parameters were selected for separation. No attribution of novelty to beam eigenvalues or RC dynamics.

## CDR1 · PROVED · No intershot reset in the analog model

Normalize time in units of one aperture T and amplitudes as in SLB1. Over [0,n], n=50000, use two isolated first-order stages

    τ x′ + x = u,       y′/3 + y = x.

These are buffered capacitor voltages with physical RC products τT and T/3 (current balance C dV/dt=(V_in−V)/R). Take fixed unknown τ in [.04,.06]. The accessible leakage signal is y. Require |x(0)|,|y(0)|≤P=.09, and absolutely continuous command u with |u|≤P and |u′|≤S=.16 almost everywhere. Across all boundaries retain both states and command continuity. These command bounds hold for exact linear interpolation of voltage knots within the rails with increments bounded by S times knot spacing, including across trials. Angular half-power frequencies of the individual stages are 1/(τT) and 3/T. No lower bound on T in seconds is inferred.

Variation of constants gives |x|,|y|≤P by convex averaging. The differential equations imply x,y in H². For a constant a>0 and z in H²,

    ∫ |(z+a z′)′|² = ∫ (|z′|²+a²|z″|²) + a(|z′(n)|²−|z′(0)|²).

Apply first with z=x and a=τ, then z=y and a=1/3. The initial slopes are bounded by 2P/τ and 6P respectively. Consequently

    ∫ |x′|² ≤ n S² + 4P²/.04,
    ∫ |y″|² ≤ 9(n S² + 4P²/.04 + 12P²).

Only the two startup terms remain. Interior boundary terms cancel because the first derivatives are continuous. A discontinuous switch of command between trials would invalidate the first estimate.

On each unit interval measure y against 1 and √12(t−1/2) in local time. These are orthonormal and can be integrated while the circuit runs. Write r for the projection residual. Then

    ||r||₂ ≤ ||y″||₂ / (3π/2)².

To see this, take f(t)=∫₀ᵗ(t−s)r(s)ds. Both f and f′ vanish at both ends by the two zero moments. For any such clamped function, ||f″||₂² ≥ (3π/2)⁴ ||f||₂². Here is a variational proof. Minimize the squared curvature at unit norm. Bounded curvature bounds f′ and f uniformly by integration from zero and gives a common square-root modulus for f′ by Cauchy–Schwarz. A uniformly convergent subsequence of functions and first derivatives with weakly convergent second derivatives therefore gives a minimizer by lower semicontinuity. The minimum is positive since an affine clamped function vanishes. Testing the first variation against compactly supported smooth functions gives f''''=k⁴ f with k⁴ the minimum. Integrating four times yields a classical solution. The left conditions leave a linear combination of cosh(kt)−cos(kt) and sinh(kt)−sin(kt). The right conditions give determinant 2k(1−cosh k cos k). On (0,π/2) the product decreases from one since tan k>tanh k by differentiation. On [π/2,3π/2] it is nonpositive. Hence k>3π/2. Finally ||r||₂²=∫ y f″=∫ y″ f, giving the estimate, including r=0.

Summing gives aggregate residual half-energy below 11.689 by the [check](checks/drive.py). Total output half-energy is at most 202.5. The analog stages run for nT without reset gaps. This does not price an electronic integrator handoff, commitment latency or setting distribution.

## CDR2 · PROVED · A single repeated tap fails the residual target

Fix any one bounded linear reading of y repeated in local aperture coordinates. Take u=(S/π) sin(πt+θ) with both stages initially in periodic steady state. This is an allowed initial condition by the peak bound and causal averaging over the prehistory. Substitution of complex exponentials gives output amplitude

    D=(S/π)/√[(1+τ²π²)(1+π²/9)].

The output phase ranges over the circle. Choose it to annul the first reading, possible because that reading is a linear combination of sine and cosine of the phase. Each next interval flips the sign of the entire waveform, so every reading vanishes. The opposite command gives the same data. The total half-energy nD²/4 exceeds 14.933 even at τ=.06 by the [receipt](experiments/drive.txt). Thus two is the minimum for residual ≤13 among repeated fixed linear banks. A prescribed finite knot grid, varying tap directions or a forced zero initial condition need separate converses. This periodic witness concerns energy observability only. It does not transmit independent settings.

## CDR3 · CONDITIONAL · Transfer to the audit

Keep the SEN1 fresh settings, isolation and post-commitment audit assumptions and the CPL3 Gaussian leakage noise on each aperture with independent fresh noise. Conditional on past states and the current setting, the source must select the current command segment before observing the current noise. The per-shot divergence from a zero-mean reference is at most the full y half-energy for that segment, including inherited response. No independence between signal segments is required. No extra leakage during control handoff is allowed.

Feed the two current moments to the SLB3 tap electronics under exactly its memory, calibration and innovation assumptions. The orthogonal energy decomposition holds pathwise across the complete sequence. CDR1 supplies residual ≤13 and measured ideal energy ≤225, now both consequences of the drive conditions. Thus the [SLB3 gate](../phase-348-slew-bank/FINAL-MEMO.md) at 323 preserves size ≤10⁻⁹ and power above .626432 under its independent truthful isotropic alternative. This requires 100000 monitor samples and the 3350 trusted read cap. The modeled RC stages concern setting leakage, not the microscopic electron measurement or its speed. No hardware validation or thermal power transfer is asserted.

## Question raised by the residual witness

Can causal estimation subtract the inherited predictable response before charging divergence, so that a large periodic blind signal need not force a second tap?

## CDR4 · CONDITIONAL · Zero tap samples for setting leakage under trusted continuity

Post-design consequence of the preceding question. Condition SEN1 on the full pretrial past, including the command value u₀ immediately before the fresh draw and both stage states. As reference channel use the Gaussian receiver output for continuing the old command at u₀ throughout this aperture. This reference need not be known to the observer. It is independent of the fresh setting conditional on the past. The actual segment may depend arbitrarily on that setting within the envelope.

The two responses start at the same states. Their command difference at local time t is bounded by St. For either positive unit-DC-gain pole the difference is the causal convolution of the upstream difference with a nonnegative kernel of mass at most one on [0,t]. Thus the final deviation is at most St even for very large inherited common offsets. The Gaussian shift divergence on this aperture is at most

    (1/2) ∫₀¹ S² t² dt = S²/6 = 8/1875 < .005622.

Here S=.16. Conditional output information is at most the average reference divergence by subtracting the nonnegative divergence of the mixture to the same reference. Equivalently SEN1 directly yields conditional mean of the ordinary MLG2 factor ≤exp(λ(S²/6−k))≤1. This suffices for the unmodified [MLG2](../phase-344-matched-leakage/FINAL-MEMO.md) size and power bounds (≤10⁻⁹ and >.626433 under its honest alternative) with **no analog tap readings**. The 3350 trusted local-read cap remains. Neither peak nor periodic residual energy enters this argument.

This answers the preceding question within the stated trusted model. CDR2 is a lower bound for energy reconstruction, not for information certification. The new conclusion requires command continuity with a trusted slope limit, known conditional noise floor, no other informative path, setting-independent past, and commitment before any later leakage can influence the local outputs. If a future setting has already influenced u₀, or if the drive can jump or the noise is predictable, the proof does not apply. Neither drive enforcement nor detector timing is certified by the output data themselves.

## Next dependency

Quantify the maximum pre-exposure or commitment delay before this monitor-free bound ceases to certify size.
