# A latency window for the five-mode switched record

## Record check

[Design](DESIGN.md), [HF–HI](SWITCHED-COUNTS.md), [GZ](FIVE-RISK.md), [screen](bibliography/). Reopen HI with a separate physical channel on the delayed rails. The two survival thresholds, prior radius and calibration tolerance were selected after rational screening. The intervening interval is undecided. Priority OPEN.

Use the full-disk squared error and the same n=50000 independent pairs, fixed five modes per pair and no inter-pair quantum memory as HI. Write η for common base transmission in [.7999,.8001] and s for additional survival on the three retained partners only. Assume identical independent vacuum loss there, stationary parameters, preserved labels and relative phases, no dark counts, no thermal injection and no setting-dependent delay. Independent competitors need no added storage. Fix HF's signed permutation randomization, flags and passive counting rules. Every record includes all outcomes. These assumptions do not describe a validated device.

## AP1827HJ · PROVED · Sufficient survival with a fixed score table

For any actual s in [.961,.963], use the nominal score table at (.8,.962). Then n times worst-case risk is below 3.975. The independent lower bound from HH is 10125/2546 > 3.975. This is a strict separation, smaller than the zero-delay margin. It also applies at known s≥.962 by independently keeping each detected partner click with probability .962/s in postprocessing. This simulates the target loss because uniform attenuation commutes with the conditional passive rotations and occupation readout after vacuum attenuation independently deletes occupied bits. No flag bit is deleted. The guarantee for larger survival with this table requires the thinning ratio to be known sufficiently well to reach the certified interval.

### Calculation

Conditional on the flag bits, keep HF's two coefficients v,t with detection probability f=η/2. Replace the partner one-body scale u by ηs/2, and the two-body scale j by u². The [rational replay](checks/latency.py) uses HF's sector likelihood, including the unequal-bit coordinate scaling. Let T be the nominal center trace. Let A,B,C be the three sums of HG using the nominal scores and the actual probabilities. Thus A,C equal T at nominal parameters. For every disk point the projected sample mean of the rotated nominal scores times 2/T satisfies

    n risk ≤ 4A/T² + ||θ||² [4B/T² − (C/T)² + n(C/T−1)²].

This follows by the signed permutation average, squared bias and independent variance as in HG. All three sums have degree at most four in η and two in s. Each probability uses at most two detected flags and two surviving partners. Multiplying by the two flag probabilities cancels conditional denominators since each conditional state enters linearly. Interpolate by finite differences at coordinates 0 through 4 and 0 through 2 respectively in (η−.8)/.0001 and (s−.962)/.001. The absolute sums of nonconstant coefficients bound deviations on the whole square. Substitution gives a negative bracket and intercept below 3.975. [Transcript](experiments/latency.txt).

## AP1827HK · PROVED · A loss regime where even the optimal estimator loses

For s≤.918 every estimator of the specified switched count record has n times worst-case risk above 4.11. An independent passive protocol has n times worst-case risk below 4.10 on the same calibration interval. This comparison covers arbitrary use of the classical record, including biased inference. It does not optimize over different switched measurements.

### Independent upper bound

Use the two independent sign statistics of [GZ](FIVE-RISK.md), with the same fixed centering q=.8. Form the report

    Y = 2 [a h₃ e_i + (1−a) h₂ e_l] / q²,    a=6/11,

and project its sample average onto the disk. The random axes i,l are independent. By GZ, E Y=(η/q)²θ. With m=η(2−η)+(η−q)² the intercept of n risk before projection is

    4[a² η m + (1−a)² m²]/q⁴.

The radial coefficient is n[(η/q)²−1]²−{a²+(1−a)²}(η/q)⁴ by independence. Outward endpoint bounds give the stated result without knowing η.

### Switched lower bound

Grant η=.8 and s=.918 exactly. For any lower survival one can simulate its record by thinning, so the same lower bound applies. One outcome with positive center mass h has probability

    h(1+b·θ+θᵀQθ),    Q real symmetric.

Condition on the recorded signed rotation, which preserves all norms below. If r=||θ|| then this probability divided by h lies between (1−r)² and (1+r)² by multiplying the two logical input state orders and applying the fixed channel. Hence ||b||≤2 by differentiation and |θᵀQθ|≤r² by averaging opposite upper bounds and by nonnegativity at opposite unit points. Zero center cells vanish identically.

Set d=b·θ, l=1+θᵀQθ. The average trace contribution at opposite points, divided by h, is exactly

    ||b||²/l + l ||2Qθ−db/l||²/(l²−d²).

This is obtained by putting the two gradient fractions over one denominator. Use HH's disk prior of radius R=.17. Its second moment matrix is R² I/8. Put e=R²/(1−R²), T₁=Σ h||b||² and K=Σ h||2Q−bbᵀ||²_F. Then prior-mean one-pair Fisher trace is at most

    T₁(1+e/4) + (R²/8)(1+R²)/(1−R)^4
        × [(1+e)K + 4(e+e²)T₁].

Indeed 1/l≤1+r²/(1−R²). For the second term both factors l±d are at least (1−R)². Split the vector into (2Q−bbᵀ)θ and db(1−1/l). Use the weighted squared triangle inequality with weights 1+e and 1+1/e, |1−1/l|≤e and ||b||⁴≤4||b||². The replay extracts the full Hessian including its mixed entry by six polynomial evaluations for each outcome. All input samples for this algebra are rational in the scaled coordinates. By HH's integration by parts, divide four by the displayed upper bound plus 24/(nR²) to obtain the certified lower bound on n risk.

## AP1827HL · CONDITIONAL · Timing and slew in a three-rail store

Assume a synchronously loaded three-mode fermionic store. After loading, a rail-independent Markov vacuum loss rate Γ>0 acts throughout the wait and control slot. In a rotating frame the available one-body generators are arbitrary real antisymmetric 3 by 3 matrices K(t), so the number-preserving Hamiltonian is iℏ Σ K_ij(t) a_i†a_j on the finite Fock space. Its Hermiticity follows from Kᵀ=−K. Assume operator norm speed ≤Ω and slew ||dK/dt||≤S almost everywhere for absolutely continuous controls starting and ending at zero. Ω has units of inverse seconds and S inverse seconds squared. No ideal hard frequency cutoff is asserted.

For the loss dynamics use independent amplitude attenuation exp(−Γ dt/2) on each mode in a time step dt, completed by vacuum ports. The channel is covariant under all passive rail rotations by rotating the three vacuum inputs together. Successive steps compose by multiplying amplitudes. Therefore even during the rotation, total extra transmission is exactly

    s = exp[−Γ(τ_read + τ_switch + τ_other)].

Here read includes flag detection and decision after common loading. Other includes uncompensated storage and routing time. Use a common slot for every branch. Extra attenuation during capture or release must be included in the base model or the delay, never both.

### Explicit control

Implement the equal-bit setting with a signed π/4 rotation in the c,r plane followed by one in the s,p plane (s here denotes the shared orbital of HF). A sign on the unused difference output is immaterial. The unequal-bit branch needs only a π/4 rotation between the shared orbital and the chosen private orbital. Relabel counts classically. The equal-bit rotation product has trace 2 cos(π/4)+cos²(π/4), hence angle

    φ = arccos[(√2−1/2)/2].

Choose its real antisymmetric unit axis generator J, obtained as (U−Uᵀ)/(2 sin φ) for the product U. In the unequal branch use its own axis and angle π/4. In a slot of duration D apply K(t)=J min(St, Ω, S(D−t)), scaling down to the required angle when necessary. Integration gives maximum area SD²/4 before the peak cap and ΩD−Ω²/S thereafter. A sufficient common duration is

    D = 2√(φ/S)          if φ≤Ω²/S,
        φ/Ω + Ω/S        otherwise.

For the specified signed rotation this also minimizes duration under these controls. Any path must move a unit vector perpendicular to its final axis through spherical distance φ, while its path length is bounded by the speed integral. Endpoint and slew constraints give exactly the same triangular or trapezoidal upper envelope. This need not minimize over all phase choices, output permutations, fixed pre-rotations or hardware architectures.

### Engineering decision

With calibrated thinning or certified effective survival as in HJ, a sufficient bound on the readout time is

    τ_read ≤ −log(.962)/Γ − D − τ_other.

A negative right side means this sufficient test fails even with instantaneous readout. At total time ≥−log(.918)/Γ the HK comparison rules out an advantage for these switched counts in this loss model. In units of the occupation lifetime 1/Γ the two boundaries lie in (.03874,.03875) and (.08555,.08556), respectively. The replay sums six terms of −log(1−x) and bounds the tail by x⁷/[7(1−x)]. The intermediate regime remains OPEN. No absolute time in seconds follows without measured lifetime, control rates and latency. The construction does not establish positive-band capture fidelity, independent vacuum loss in an interacting conductor, temperature tolerance or a laboratory-ready switch.

Next test whether phase damping during storage can be separated experimentally from attenuation using only the retained records, and price the resulting calibration.
