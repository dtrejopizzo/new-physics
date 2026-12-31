# Thermal contact with adaptive choice of the second aperture

## Record check

[Design](DESIGN.md), [KC–KD](RESET-GAP.md), [ID](SHARED-SEA.md), [173](../phase-173-touching-windows/FINAL-MEMO.md), [JN](HERALD-CEILING.md), [screen](bibliography/). Reopen 290–291 with zero guard. Phase 173 treated prescribed smooth pulses. Here the command constraints bound a whole class of rows. Adaptation and the common classical simulation were added during analysis. Priority OPEN.

## AP1827KE · PROVED · Response-dependent contact bound

Keep JK signals fixed. Only the normal spectator lines are at dimensionless Fermi temperature θ=k_B Θ T/ℏ>0. Measure frequency relative to their chemical potential. In units of window duration T let the scalar complex coupling b solve τb′+b=u, with |u|≤U, |u′|≤S, b and u zero at both ends, τ>0. A passive wide-band port collects the attenuated row r=b√H up to conjugation and carrier, H(t)=exp(−∫_t^1 |b|²), ∫|r|²=η=.8. Assume absolutely continuous commands. Use the same limits for both windows and independent ports. At distance x from either endpoint,

    |r| ≤ D x²,     D=(S+2U/τ)/(2τ).

Indeed |b|≤U by convolution, |b′|≤2U/τ and |b″|≤2D almost everywhere, with b′ zero at both ends. No idle time is required. For touching windows ID's rescaled thermal kernel at positive lag s has modulus θ Σ_{j≥0} exp(−(2j+1)πθs). Thus the attenuated cross amplitude obeys

    |c| ≤ 4D² Σ_{j≥0}(2j+1)⁻⁶ / (π⁶ θ⁵) =: Cθ.

Use s=x+y, extend each integral to infinity and integrate x² against each exponential. Positive gaps only reduce the envelope. Translation continuity on L² gives the touching kernel by a limit from positive gaps. Bound the sum by 1+3⁻⁶+∫₃^∞ t⁻⁶ dt. For fixed identical rows across the two lines use KC with Z=Cθ² whenever Z<.009. For U=63, S=28000, τ=.01 and θ≥185 the relative central trace gain is below 1.0477 percent. The same comparison failed at 180 with this bound. This is a sufficient regime, not a critical temperature.

## AP1827KF · PROVED · A causal adaptive bound

Permit distinct rows on the two independent lines and let the entire first classical record select both later rows. No retained quantum memory across stations, no additional incident modes. Local parity, independent signals, separable reference resources and loss are as in KC. Condition on any pre-shared classical randomness. The first measurement is fixed before selecting the second rows. Even if selection at contact requires zero latency, granting it is valid for a converse.

For each selection y let σ_y be the parity-dephased four-mode state, A its common first marginal and B_y its later marginal. This family suffices because the earlier instrument and later field effects commute as even operations and all local ancillary inputs respect parity. Write D_y=σ_y−A⊗B_y. On line i, the joint occupation table differs from the product by entries ±|c_i|². Its absolute differences summed over the later bit for either fixed earlier bit are at most 2Z. Telescoping the two independent tables gives diagonal differences bounded entrywise by 2Z, and summed over later strings at fixed earlier string by 4Z. Only products of two coherence terms survive dephasing. Each earlier string has one possible later string admitting such a transition (its complement), with modulus ≤Z. Fermionic signs do not affect these estimates. Hence

    ||D_y|| ≤ 3Z,     tr_late |D_y| ≤ 5Z I₄.

For the latter inequality the partial trace is diagonal since the only off-diagonal partners differ in both late bits, including after taking absolute value. Each diagonal of the absolute value is at most the Euclidean norm of the corresponding row by Cauchy, hence at most its absolute row sum.

Grant signal flags L,K. Evaluate the real strategy's optimizing score reward from KC also on the product experiment with B_y freshly generated after message y. For each message the norm of the score is at most M=L+K by operator order. On either positive part of D_y the absolute reward is at most 3M² times the probability mass for that message, including all later outcomes. Thus the total difference costs at most

    3M² Σ_y tr[E_y (ρ_L(0) ⊗ tr_late |D_y|)] ≤ 60 M² Z,

where E_y are the complete first effects. For general messages integrate their densities against the trace measure. The product experiment is local, so dividing by 2B and averaging yields relative gain ≤60Z(1+J²/B). At θ≥300 this is below 0.5337 percent. There is no factor counting the number of possible row choices.

## AP1827KG · PROVED · One classical simulation for all later settings

Additionally bound absolute carrier offset by 256 in window units, with all other modulation included in the command. For θ≥1000 the adaptive resource admits an exact simulation for every parameter, independent of the late menu size.

First, ||b||₂²=log 5 by the port survival law. Integration by parts against b′ gives τ||b′||₂²≤S||b||₂ since Re ∫ b* b′=0. Moreover

    ||(b√H)′||₂² = ∫ H |b′|².

The cross term integrates as ∫ H (|b|⁴)′/4=−∫ H |b|⁶/4 and cancels the positive sixth power term. Endpoint vanishing permits zero extension. Thus by Plancherel the normalized row has RMS frequency ≤256+√(S√(log 5)/(τη))<2400. Each attenuated occupation is ≥η exp(−2400/θ)/2≥η/24=:a by the pointwise lower bound exp(−|ω|/θ)/2, Jensen and Cauchy. Vacancies are ≥1−η. Hence A,B_y≥a² I.

Use the fifteen nonidentity two-qubit Pauli products F_j on the early occupation basis. Then

    D_y = Σ_j F_j ⊗ G_j(y),    G_j(y)=tr_early[(F_j⊗I)D_y]/4.

The identity coefficient vanishes by the later marginal. Each G_j is traceless Hermitian with norm ≤3Z by KF and splitting F_j into signed eigenprojections. Draw j and a sign s uniformly before the experiment. Prepare early and late states respectively

    A+s a² F_j,      B_y+s 15 G_j(y)/a².

These are normalized positive states because 45Z<a⁴. Averaging their product gives σ_y exactly. Local parity pinching of both factors may be applied since σ_y is invariant under it. The early factor is independent of y, so the simulation works even when y depends on the first measurement. The late state is a conditional preparation for the chosen setting, not a simultaneous assignment of quantum observables to all settings. Therefore the optimal relative gain is exactly zero against unrestricted local strategies with classical feedforward. This conclusion holds for the accessible experiment and does not imply that the entire thermal field is separable.

## AP1827KH · CONDITIONAL · Contact comparison

KD's stored dot construction needs no gap. The later transfer starts after one T of storage and 2γT≤.01 suffices for the same damping margin. Bell corrections can wait until after late capture with ideal local retention. Under KD's remaining assumptions the stored relative gain exceeds 1.5644 percent. This beats KE for fixed identical-line rows and KF for adaptive rows at their respective temperatures. [Exact bounds](checks/contact.py) and [receipt](experiments/contact.txt).

This comparison assumes thermal spectators, separately prepared JK signal banks and isolated paired dots. It makes no equilibrium or laboratory feasibility claim. The small-temperature bound diverges and leaves the sharp edge open. OPEN. For cold spectators bound the attainable compressed covariance set using the response constraints in the logarithmic edge coordinate. The independent-pair comparison still lacks a calibrated macroscopic risk advantage.
