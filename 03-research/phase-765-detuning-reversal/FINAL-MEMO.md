# CLOSED · Detuning reversal and a charge-dependent counting comparison

## Record check

[764](../phase-764-resonant-local-contact/FINAL-MEMO.md) treated commuting charge phases and unbounded shifts. Here the detuning can depend on the actual occupied rails. [Search limits](bibliography/README.md), [check](checks/reverse.py), [receipt](experiments/reverse.txt). The pulse and tolerances are post-design and composite pulse priority is open. This phase trades duration and passive mode generality for charge dependence.

## REV1 · PROVED · Uniform local transfer in each charge sector

Keep RLC1 units, contact and notation. In addition to total-charge phases permit a term ℏ Σ_j λ_j(N) n_dot,j with N the vector of twelve conserved rail-plus-dot charges of this slot. For example unequal dot coupling to a neighboring rail-plus-dot charge gives this form. Each λ is real and constant during the pulse, |λ|T≤.08 in every populated sector. Within each sector the transfers factor over rails. This excludes direct dot-dot products that change detuning during transfer. The dots start empty. Real functions of the finite charge spectrum are bounded on the stated particle sectors.

Write u=t/T. Use Ω(t)=A z(u)/T with A=π/c and z initially −1 on [0,1/4) then +1 up to 1. Replace the edges of each rectangle by linear ramps of width r=.00002 in u within each rectangle. Peak is A/T and slew at most A/(r T²). Require ΔT≥100000. This is a sufficient time, over 83 times the earlier sufficient duration at the same symmetric gap. The larger integrated detuning tolerance is not a claim of larger absolute frequency acceptance.

First ignore the excited tower and ramps. Remove the scalar part of λ n_dot on the resonant doublet. In the ideal rotation picture the traceless perturbation is λ/2 times a signed Pauli combination Z cos(2θ) and Y sin(2θ), where θ runs from 0 to −π/4 to π/2 at constant absolute slope π in u. The first-order off-diagonal term vanishes: the two integrals of sin(2θ) are −1/(2π) and +1/(2π). The remaining diagonal term only changes the amplitude along the initial ground vector in this picture. The ideal final rotation takes that vector into the dot. Iterating Duhamel once, with the exact unitary in the remainder, bounds the failed-transfer amplitude by (|λ|T/2)²/2. The ramps add at most 2rA by integrated absolute area difference.

For the actual ramped pulse compare the full evolution in the free interaction picture with the resonant generator including the same detuning. The primitive W in RLC1 still has norm at most s/Δ. In the integration by parts the detuning term on each side can be centered by subtracting λI/2 on the entire space. The two propagator derivative norms sum to at most 2|Ω|+|λ|. With total variation 4A/T, integral of Ω² at most A²/T and integral of |Ω| at most A, the additional operator error is at most

    s [4A+(2A+.08)A]/(ΔT).

Thus the total untransferred amplitude δ is below .001437 and the miss probability ε=δ² below .000002066 on a ground input. These are uniform inequalities over the charge patterns. No pulse timing uncertainty, fluctuating intra-pulse shifts or imperfect sign reversal is included.

## REV2 · CONDITIONAL · Endogenous detector control

Keep the active preparation, first-label decoder and fading of [763](../phase-763-matched-orbital-ports/FINAL-MEMO.md). For each register the ground-reference miss amplitude is bounded by δ sectorwise. Sector superpositions cause no cross terms in a count probability since total charges are conserved. Applying the same physical readout unitary to the true and reference preparations preserves their .00252 vector distance independently of the pulse duration. Thus use ε_a=(δ+.00252)² in MOP2. The first-survivor argument needs independent terminal attenuation but not independent capture failures. With m=50000(1−.89⁶)(1−ε_a), uniform disk risk is at most

    2[1/m+3/m²+10^(−10)+(.003080+2ε_a)²] < .000101.

The passive comparator may mix all slots coherently before readout but its contact inputs occupy only the twelve ground modes per slot, at most one electron per rail, with arbitrary superpositions of occupation strings. This covers rail-only passive processing of ground inputs. It excludes arbitrary longitudinal preprocessing from phase 764. Use the same charge-dependent terminal count interface and allow the 2 percent flagged raw bypass. Assume the passive terminal device reports counts with no additional information from the environment. Independent classical corruption can be simulated after counting.

On this restricted input space every joint charge sector has dimension one before capture. The count effects commute with the charges and hence are diagonal in those strings, even for input coherences extending across slots. Conditional on a string X the output consists of independent thinnings on its occupied rails with probabilities q p_j(X), where 1−ε≤p_j(X)≤1. Denote the slot kernel by K and the ordinary uniform thinning kernel by B. Every retained factor is at least 1−ε times its ordinary value, and every missing factor is at least its ordinary value. Thus pointwise for all X and records,

    K ≥ (1−ε)^12 B.

Consequently K is a convex combination of B and a residual stochastic kernel with input-independent mixing weight η=1−(1−ε)^12. To simulate the residual one can grant perfect access to that whole slot, measure its occupations and sample the normalized difference. This is a comparison experiment, not an assumption that an ideal measurement of all strings occurred before loss. Independent residual flags suffice because the conditional kernels factor by slot. The simulation also works on inputs entangled with a bypass memory: diagonal effects give the same unnormalized conditional memory state.

Now grant the flags. Apply [ERM2](../phase-762-exceptional-modes/FINAL-MEMO.md) with ordinary transmission .11, counting both transparent and residual slots as perfect. At most twelve directions per such slot imply an effective fraction bounded by

    .11+.02+40·12(.00001+η) < .146692.

The collective cosine-prior argument with half-width .2 gives worst-case total disk risk above .000128 for 100000 signal inputs. Thus the advantage survives this specified class of unequal charging. No coherent measurement after the nonlinear detector is granted. The rare residual branch is charged by rank, not discarded as an additive error on the full record.

## REV3 · NO-GO · A charge-dependent transfer is not generally passive

Take one ground target and a spectator occupation b in {0,1} controlling a small shift bλ. The ground-to-dot probability p(λ) is real analytic for real λ by the norm-convergent bounded-perturbation Dyson series on compact intervals. It is positive at zero by REV1 and tends to zero at large shift by the Fourier argument of RLC3, which also applies to this integrable sign-changing pulse. Therefore some arbitrarily small positive shifts give p(λ) different from p(0). The target mean for occupation a is q a p(bλ), with nonzero mixed difference for q>0. A fixed passive network with independent ancillas has affine one-body means on diagonal product occupations, so cannot reproduce that dependence. If total number must be fixed, encode a and b by complementary occupied rails with the complements uncoupled from the shift. The affine obstruction persists.

For multiple possible input orbitals, a sector need not be one dimensional. Even the one-click effects of two nonparallel capture rows have distinct kernels: a vector orthogonal to one but not the other rules out any positive domination of the latter by the former. This explains why the ground-space argument cannot simply be applied to arbitrary waveforms. Next determine whether a multimode comparison survives using approximate subspace control or fails via state-dependent mode selection.
