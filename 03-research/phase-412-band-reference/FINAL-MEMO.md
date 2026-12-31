# CLOSED · Absolute and relative band phase

## Record check

[411-1](../phase-411-matched-calibration/FINAL-MEMO.md) reopens with imperfect standards. [Search](bibliography/). Priority OPEN. Write U_α=diag(exp(ijα)) on n bands and R_α for conjugation by it. The angle is a relative phase increment per band, not a global wavefunction phase. The linear ramp is a specified error model, not arbitrary dispersion or a translation of the time envelope. Use squared Hilbert–Schmidt risk throughout. The segment decoder was added after deriving the full-state bound.

## BRF1 · PROVED · Pilot-only drift and a baseline without standards

Keep MAT1 with the detector itself in its nominal frame. Suppose the mean prepared standard in each round differs from the requested density by Hilbert–Schmidt distance at most h, conditional on the past, with independent shots within the round. The conditional pre-projection mean error gains an additive term of norm ≤(1+β)h by the MAT1 channel bound. Thus the matched-pair risk satisfies

    R_j ≤ [q sqrt(R_{j−1})+(1+β)h]² + 2V/b_j.

Use the mean-square triangle inequality for the predictable term and zero conditional mean for centered noise. For n=3 and |α|≤a≤π/2 on the standards, h=√2 a suffices. Indeed a pure state's overlap with its rotated vector has modulus ≥cos a after centering the three phases. The squared density difference is twice one minus the squared overlap. Extend by convexity to mixtures, also if different pure components undergo different allowed rotations.

A second strategy ignores all standards, using all N shots on the unknown. Apply the nominal inverse to unconditional frequencies, clip its trace to [η_min,1], divide by that trace estimate and project as in CBR3. Before division the matrix bias is bounded by 2εη sqrt S and trace bias by 2εη/c. Their respective centered second moments are bounded by η(c+2ε) times S/N and 1/(Nc²). For any unclipped trace t, clipping gives |clip(t)−η|/clip(t)≤|t−η|/η_min. Consequently a valid uniform bound by direct division is

    (sqrt S+1/c)² [(c+2ε)/N + (2ε)²] / η_min².

The [receipt](experiments/reference.txt) below uses the direct uniform bound. This baseline uses the CBR2 tolerance certificate, which is itself prior apparatus information. It does not calibrate an arbitrary unknown instrument. As N grows the certificate leaves a mismatch floor.

## BRF2 · PROVED · Common reference uncertainty

In a separate model the detector sees z=R_α ρ for the unknown input, with a fixed |α|≤a. Every standard is prepared in the local detector frame, so its response depends on the requested state and detector but not on α. Hence two worlds with equal z and detector give the same transcripts even with adaptive local standards, by conditioning successively. A trusted external phase probe would violate this hypothesis.

For n≥2 and (n−1)a≤π/2 the exact minimax squared error **given z itself** is

    sin²((n−1)a)/2.

Report C_a(z)=(R_a z+R_{−a} z)/2. This is a contraction and a density. Entry jk is multiplied by cos((j−k)a). At any allowed α the squared multiplier error relative to R_{−α} is at most sin²((j−k)a), by nonnegativity of the cosine and monotonicity on the arc. With p_j=z_jj, positivity gives |z_jk|²≤p_j p_k. The total is at most

    Σ p_j p_k sin²((j−k)a) = (1−|Σ p_j exp(2ija)|²)/2,

where the sum on the left runs over all ordered pairs. Centering the phases bounds the modulus below by cos((n−1)a). For z a pure balanced superposition of the first and last bands, the two endpoint targets attain the squared half-diameter lower bound, by averaging their losses. At finite shots with any estimate of z having squared risk ≤U, applying C_a gives risk at most (sqrt U+sin((n−1)a)/sqrt 2)². The oracle floor remains a lower bound on the full family.

## BRF3 · PROVED · The marginally invisible segment has a different threshold

For MAT4's ρ_t set x=1−2t in [−1,1]. A direct substitution gives

    w=√2 (z₀₁−z₁₂)=x exp(−iα),    z₀₂=−exp(−2iα)/4.

On this known segment the required scalar x is uniquely determined by w for a<π/2. In fact two feasible points w,w' satisfy |w−w'|≥cos(a)|x−x'|. For equal signs use the reverse triangle inequality and for opposite signs compare real parts. Extend the decoder to arbitrary estimates v by clipping to [−1,1] the infimum of x'+|v−w'|/cos a over the compact feasible set. This agrees on the set by the inequality and is Lipschitz by the triangle inequality.

Extracting w from a Hermitian matrix costs operator norm at most √2 from Hilbert–Schmidt distance by counting each conjugate entry. Since the endpoint projectors are orthogonal, changing x by Δ costs Δ²/2 in squared state distance. Thus risk is at most min(1/2,U/cos² a), choosing the midpoint when its guarantee is better. In contrast if a≥π/2 the endpoints x=±1 with opposite angle choices ±π/2 have identical z including their second harmonic and diagonal. The exact minimax risk is then 1/2 at every sample size by the midpoint argument. Below threshold the zero oracle risk is a statement with z supplied, not a claim of uniform consistency under an unknown detector.

## BRF4 · NUMERICAL · Sufficient budgets

Use the phase-410 three-band design with S≤231 from MAT3, η_min=.8 and 100000 total shots. The [check](checks/reference.py) uses rational outward square roots and Taylor bounds. The initial check using the rounded S with the earlier unrounded-column β ceiling failed, so β≤.051 is checked afresh. The matched strategy uses the original eight batches including 50000 pilot trials. The nominal strategy has zero pilot trials. Common-frame upper bounds use the nominal strategy and sin(2a)≤2a. The pilot-only drift column uses the separate first model and the matched strategy. For the segment, cos a is bounded below by its Taylor polynomial through degree six for the listed angles. These are sufficient error ceilings, not observed performance. An ideal bound on instrumental response and known packet geometry are still assumed.

At a=.2 the common-frame full-state ceiling is .118506 and the matched pilot-only ceiling .171775. For the known segment at a=1.4 the nominal ceiling is .131068 versus .5 from separate unmodified marginals. The preliminary nominal calculation substituted η=.8 in the numerator too, which only prices that efficiency. The final receipt uses η≤1 in the numerator for a uniform guarantee.

## OPEN

With no absolute phase standard, determine which phase-invariant observables can be reconstructed for arbitrary states, including zeros of adjacent coherences. Test whether the second harmonic permits stable relational inference under phase drift between shots.
