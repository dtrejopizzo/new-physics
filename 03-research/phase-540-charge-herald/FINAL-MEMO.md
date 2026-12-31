# CLOSED · Occupancy detection with a finite capacitive profile

## Record check

[539-1](../phase-539-delayed-assignment/FINAL-MEMO.md) reopens for an upstream probe. [Search limits](bibliography/). Priority OPEN. Pulse, footprint and source tolerances selected after design. This is a sufficient bound in an effective model with a common extended meter on each rail. It is not a local circuit construction.

## CHG1 · PROVED · Charge coupling and code leakage

Set ℏ and forward velocity to one. Use the four rails of a PCM1 pair, each vacuum or occupied by one electron. Exclude higher sectors and coherences between rail occupation patterns. On each occupied rail use the physical positive-energy subspace in the full-line Fourier representation with free generator multiplication by energy on its maximal square-integrable domain. Write P for positive-energy projection. Couple to a two-state pointer with Pauli Y, initially |0〉, using the interaction

    g(t) (P χ P) ⊗ Y,     g(t)=π sin²(πt),     0≤t≤1,

zero otherwise, extended by zero on vacuum. The real profile 0≤χ≤1 equals one on [−L−1,L+1] and tapers linearly to zero over one unit on either side. L=5·10¹¹. Use synchronized coordinates about each nominal packet center. The interaction is bounded and self-adjoint. In the interaction picture its Dyson series converges strongly by the integrated norm exponential bound. Charge sectors are invariant. PχP is a compressed spatial profile, not a sharp position projection. Positive-energy compression and the common meter preclude any claim of strictly local spacetime implementation.

Replacing χ by one gives a rotation by π/2 on occupancy and zero on vacuum. For an incident unit vector ψ the actual and ideal joint vectors differ by at most (π/2) times the norm outside [−L,L] at pulse start. Indeed integrate the Duhamel difference along the ideal trajectory. Free motion translates by at most one, the ideal pointer rotation does not affect spatial norms and P is contractive. This comparison holds with purifying spectators.

The signal has cells of width w=1/8388608 with centers on the lattice of step δ/d, δ=1/4096, d=256. Write F for the common normalized Fourier envelope of the cosine cell in MAR1. The second distributional derivative of the cell has total variation 8π√π/w^(3/2), including both endpoint jumps. With measure dx/(2π), two integrations by parts give

    |F(z)| ≤ 4√π/(w^(3/2) z²).

For any normalized superposition the remaining carrier-stripped amplitude is a trigonometric polynomial, possibly vector valued, with mean square one on every interval of length T=2πd/δ by orthogonality. Partition each tail into such intervals. Bounding z⁻⁴ by its value at the nearer endpoint and comparing the decreasing sum with the integral starting at L−T gives

    Pr(|z|>L) ≤ 32π/[3 w³ (L−T)³] < (4.1·10⁻⁷)².

The reference rms is below one by the ramp derivative estimate of WEX2 including the allowed reference offset. Its tail norm is at most 1/L. Clock errors are readout variables, not unbounded translations of the incident packets relative to the probe. Known propagation phases must be compensated. The two signals and two references therefore give joint vector error e≤π(4.1·10⁻⁷+1/L) by telescoping. The footprint is sufficient, not optimized.

## CHG2 · PROVED · Conditional admission and wrong reports

Apply a fixed residual Y rotation on each pointer by angle ε_i with |ε_i|≤0.001, then admit exactly on four |1〉 results. These biases are independent of hidden preparation within a trial, though they may vary predictably with history. For a fully occupied attempt the ideal accepted vector is a common scalar times the undisturbed state, with scalar ∏ cos ε_i≥A=(1−0.001²/2)⁴. A projection onto the actual acceptance outcome keeps the vector error ≤e. Thus acceptance is at least (A−e)². The distance of normalized accepted vectors is at most 2e/(A−e) by the triangle and reverse triangle inequalities. This bounds trace distance (half trace norm) after discarding spectators. Applying the estimate to a purification including classical preparation labels accounts for reweighting on success.

Assume before each attempt, conditional on past history, probability at least 0.71 of four valid occupants, whose conditional ensemble satisfies the DAQ hypotheses before probing. The remaining patterns have at least one vacuum, with vacuum click probability at most 10⁻⁶ from the residual rotation. No unrelated dark-count or multiparticle channel is included. Hence

    H ≥ 0.71(A−e)² > 0.70,
    Pr(invalid | admitted) ≤ 0.29·10⁻⁶/H < 0.00000041.

Even charging arbitrary behavior on invalid admissions gives total conditional trace distance to the intended valid ensemble below 4·10⁻⁶. The [rational check](checks/probe.py) verifies the constants. This is a bias per admitted event. We use it in the one-trial inequalities rather than adding it to the final confidence error 80 times.

In DAQ1 replace E=0.000638 by E+4·10⁻⁶ for each event. Then 1/2+E+4·10⁻⁶<0.501 and 1+2(E+4·10⁻⁶)<1.0013. The RNG3 near and far bounds still imply the four WNE2 comparison inequalities by the [receipt](experiments/probe.txt). With quota 80 the [DAQ2 calculation](../phase-539-delayed-assignment/experiments/quota.txt) therefore still gives availability above 0.5370 on its unequal-phase benchmark for at most 2 percent downstream deletion per admitted pair. This deletion cap must hold on the actual admitted ensemble. For safety under arbitrary deletion one still needs no efficiency lower bound downstream. Wrong-report risk stays ≤0.005. At most 260 individual preparations and 61200 phase layers are requested, plus four probe interactions for each of up to 130 attempted pairs. Upstream admission alone does not certify the 0.71 occupancy hypothesis.

## CHG3 · NO-GO · Charge conservation alone does not protect phase

On two orthogonal occupied modes let an isometry leave each mode unchanged, always issue the same occupied flag, and leave orthogonal hidden pointer states. Extend it to a unitary with an ancilla by controlled rotations. The equal plus and minus superpositions then have identical reduced outputs because their off-diagonal terms are multiplied by the pointer overlap zero. Perfect occupancy classification and conserved charge thus allow complete loss of the relative phase. The common rotation approximation in CHG1 controls precisely what this example violates.

## OPEN · Physical price

The profile spans over 10¹² envelope length units with a single coherent pointer per rail during a one-unit pulse. The model grants this distributed interaction, storage, reset and synchronization. The bound does not establish that a detector can communicate across this region in that time. It also excludes a fluctuating many-body sea inside the monitored charge. Next test a propagating meter or sequential local coupling with explicit propagation time, and charge the acquisition latency before randomization.
