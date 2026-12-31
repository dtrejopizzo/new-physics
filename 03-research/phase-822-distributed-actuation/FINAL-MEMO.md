# CLOSED · A finite quantum control model for private phase cycling

## Record check

[821 SSC1–4](../phase-821-same-source/FINAL-MEMO.md) requires signed, private commands. [820](../phase-820-calibration-transfer/FINAL-MEMO.md) treats nuisance distinguishability outside the input. Here the receiver can process the leaked bosonic outputs jointly with the electrons. [Sources](bibliography/README.md), [checks](checks/actuator.py), [receipt](experiments/actuator.txt). The tapped output model and the correlated failure control were developed during analysis. Priority OPEN.

## DAC1 · PROVED · Averaging a sequence of commuting controls

Use a rail occupation projection P on the target with opposite eigenvalues 0 and 1 on the two code words. Choose the orientation so exp(iφP) implements the SSC1 shift. Write R(φ) for conjugation by this unitary. Let L be even. To implement command k in {0,1,2,3}, choose L residues j_l uniformly subject to their sum being k modulo four. Each nominal pulse angle θ_lj represents jπ/2 plus a fixed origin alternating between π/4 and −π/4, reduced to [−π,π]. Thus the magnitudes are π/4 or 3π/4 and the origins sum to zero.

A pulse is a channel from the electron to the electron and an emitted register, extending by identity on earlier registers. Factor out R(θ_lj). Suppose the residual channels F_lj commute with phase rotations on the electron (intertwine input and output actions), depend only on the local command and predetermined parameters and have fresh environments. For every l assume a common reference channel F_l satisfies

    ||F_lj−F_l||₁,complete ≤ ρ_l.

The norm is the induced trace norm with arbitrary ancillary extension, without the factor one half. The complete record includes the emitted modes. No direct access to control settings or a persistent controller register is permitted. All later processing may be arbitrary and common to the four commands.

The actual channel averaged at fixed k is within half trace distance

    ξ = (3/2) ∏ ρ_l

on every joint input of a fixed channel applied after R(kπ/2). Indeed pull the rotations to the input. Expand four times the indicator of the modular sum in four characters. The zero frequency gives composition of the mean residual channels. Each of the other three gives an ordered composition of the Fourier averages (1/4)Σ_j exp(2πirj/4) F_lj times a unit scalar. Subtract F_l inside each nonzero average to bound its norm by ρ_l. Complete norms multiply as upper bounds under composition, including earlier outputs. The triangle inequality proves the assertion. The mean channel can attenuate or rotate the signal substantially. The bound only controls dependence on the requested setting.

## DAC2 · PROVED · Transfer to the same-source certificate

Keep all resource and isolation assumptions of SSC1 except the ideal shift. With 4ξ≤0.002 the SSC2 tests, gain and risk certificate remain valid. Indeed individual signed expectations differ from the common-channel model by at most 2ξ and second moments by ξ. For each command the response is still affine in the original angle because the map acts linearly on one target copy. Under field sign cycling the effective sine coefficient is half the difference of the signed means at ±π/2, so it changes by at most 2ξ. Under calibration the spatial average is within 2ξ of C times the reference sine coefficient, where C≥0.947 is the SSC1 cosine average. Therefore the true held-out field coefficient lies between 0.062−4ξ and (0.159+4ξ)/0.947 on the SSC2 coverage event. The two second moments differ by at most 2ξ. Even terms still cancel by antipodal sampling. This proves the same conditional loss below 0.01 and unconditional false issuance probability below 0.05. The test may withhold. Any additional command-specific errors must share this tolerance.

## DAC3 · CONDITIONAL · A tapped electronic phase gate

For each pulse use an independent oscillator in a real coherent amplitude α_j=(θ_lj+e_lj)/(2q), with |e_lj|≤e. In an interaction picture take

    H(t)=−ℏ f(t) P ⊗ (a+a†),      ∫ f(t) dt = q>0.

Use the Schrödinger representation with a+a†=√2 x on the maximal multiplication domain {ψ:xψ in L²}. The generator acts on that domain in the occupied branch, freely on the other branch (zero generator there). It is self-adjoint by real multiplication and direct sum. Its propagator is identity or displacement D(iq) by the integrated pulse. There is no bound on the full oscillator operator norm. The caps below apply to the coupling coefficient, not an unrestricted operator norm budget.

After the interaction mix the oscillator with vacuum by a passive splitter. A fraction ℓ of the intensity goes to the receiver and the rest to an inaccessible dump. This models leakage **after** interaction. In the two P branches, commuting D(α_j) past the controlled displacement extracts the phase 2qα_j and displaces both splitter outputs independently of the branch. For real α this follows directly by translating x by √2α in the multiplication exponential. The dump displacement disappears under partial trace. The residual channel is the zero-input-amplitude actuator followed by R(e_lj) and displacement D(√ℓ α_j) on the tap. It intertwines all rail phases.

For clarity, coherent vectors in the number basis have coefficients exp(−|z|²/2) z^n/√(n!). The passive splitter maps the creation operator of the occupied port to the normalized linear combination with amplitudes √ℓ and √(1−ℓ), yielding the product coherent output by the binomial formula. In the zero-amplitude dilation the tap is vacuum or |i√ℓ q〉. For real b the expectation of D(b) in these branches is exp(−b²/2) times 1 or exp(−2ib√ℓ q), by the Gaussian overlap or displacement multiplication. Thus the squared vector change is ≤ b²(1+4ℓq²). The branch vectors have orthogonal electron factors, giving the same bound for the isometry norm with arbitrary ancilla. The trace norm change of a channel is at most twice the isometry difference by expanding the two products before tracing. For R(e_lj) center the unitary by a global half phase to bound its channel difference by e. Consequently the sufficient complete norm cap is

    ρ = e + 2√ℓ max_j |α_j| √(1+4ℓ q²).

These assumptions exclude a second accessible drive line, correlations between fresh baths, backaction on later commands and unmodelled phases. They do not establish that a real electronic device realizes this interaction picture.

## DAC4 · NUMERICAL · A sufficient control box and power example

Take L=6, q=9/50, e=1/20 rad and ℓ≤1/5000. Then |α_j|<7, the sum of incident mean boson numbers is below 294 per cycled target and ρ≤1/4. This gives ξ≤3/8192 and 4ξ≤3/2048. The occupation budget excludes oscillator preparation, dump reset and the classical controller. At frequency ω the incident excitation energy is below 294ℏω per train. Only the 6250 active targets require the train if discarded outer packets are isolated. One can run dummy trains on the outer targets by doubling this charge.

Use six successive symmetric triangular envelopes over total time g, the SFR3 timing unit. Peak coefficient is 12q/g=2.16/g and slope cap 144q/g²=25.92/g². This consumes g of the 11g/4 remaining after SFR3's gate and aperture allocations. It leaves 7g/4 for reset and other operations, assuming independent parallel modules and negligible additional electron decoherence during this stage. The pulses vanish at joins. This is finite slew, not a hard frequency cutoff.

As a power check only, take zero area errors, no accessible tap, ideal capture, aligned axes, and no other degradation. Tracing the drives multiplies the electron coherence by exp(−Lq²/2), by the vacuum overlap in each branch. The SFR2 quadrature product therefore has gain exp(−Lq²/2)/8>0.113 and second moment 1/4. Independent sign randomization with probability (1−0.904 exp(Lq²/2))/2 gives exactly the SSC3 example, preserving its issuance probability above 0.53. This is an existence example at one point in the box, not a lower power bound throughout. The receipt checks rational inequalities and Fourier convolution on a finite arithmetic example. The channel proof covers arbitrary joint measurements.

## DAC5 · NO-GO · Marginal leakage audits can fail

Add an accessible classical residue tag to each emitted register. For local command j_l let the tag be j_l+r_l modulo four, with fresh uniform joint masks constrained to sum to zero. Each local tag alone is independent of its command. For ideal electron rotations and no other emissions every local residual channel with its tag alone agrees with a common reference. Yet the sum of the tags reveals k. A detector can return X with SSC3's favorable standard distribution by using the known calibration sign, and zero on all field settings. Issuance is unchanged while the triangle field cannot be recovered. The shared masks violate precisely the fresh-environment assumption. Thus an audit of each output in isolation cannot validate DAC1.

## OPEN

Bound the effect of a physical common bath or persistent controller using an end-to-end noise test. No actuator, response curve or electronics experiment has been validated. All four gates remain open.
