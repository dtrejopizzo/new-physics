# CLOSED · Spatial readout with private free-flight checks

## Record check

[Coverage](bibliography/). SR1332 used selective science controls. Here independent spatial windows can act on either electron. The certification pays for trusted routing checks. DERIVED, priority OPEN. Constants selected during analysis.

## SA1333A · PROVED · Spatial control model

Keep the fixed one-electron-per-excitation sector, free dispersion and degenerate pointers of SR1332. Use independent initial Gaussians of position variance 6 centered at zero and mean momenta −4,+4 for the low and high groups. Their lane word is h. Run SR1332A's interaction during [0,1] with source envelope one on [−30,30], zero outside [−31,31]. Drift freely to time 4. Use analyzer slots [4,5] and [5,6] as in SR1332B, with smooth real envelopes between zero and one, equal to one on the left [−72,−8] and right [8,72] plateaus and zero beyond their one-unit enlargements.

Each spatial field acts on both electrons equally regardless of excitation. In each slot sum over both particles and both windows, multiplying the local lane generator or the coupling to that window's pointer by its envelope at the particle position. The pointers start reset. Read both signs at six, even if no particle arrived. At each position at most one window acts. Thus the peak norm, derivative and integrated absolute mean power estimates of SR1332B still apply by the same triangle bound over particles. Initial free energy is m+32+1/12. This model allows a misguided particle to interact with the wrong detector. The reference evolution on the science slots assigns the low group always to the left setting and the high group always to the right, with uniform pulses.

## SA1333B · PROVED · A probability bound linear in routing errors

At time four fix any incident state independent of the forthcoming audit coin and settings. Let b(t) be π times the unit-area pulse in the rotation slot and 2π times the unit-area pulse in the pointer slot. Write B=∫b=3π. Draw a time with density b/B. In an audit turn off both analyzers, propagate freely to that time and flag a failure if either particle lies outside its assigned plateau. This trusted destructive measurement distinguishes the excitation groups. Let δ be its failure probability.

In the interaction picture of the uniform reference the perturbation V_t has norm at most b(t) by summing actual and ideal norms. It is supported on both sides on the free-evolved bad-position projection Q_t, since the uniform internal evolution commutes with positions. The reference terminal event projection M pulled back to time four acts only on internal and pointer degrees and commutes with every Q_t. For a purified vector ψ set q_t=‖Q_t ψ‖², so ∫b q=Bδ. The relative propagator U satisfies

‖(U−I)ψ‖ ≤ ∫ b√q ≤ B√δ.

For the event probability expand the cross term 〈Mψ,(U−I)ψ〉 to first order. The first integral has modulus at most ∫b q since Q_t commutes with M. The remainder is a double integral with integrand of the form 〈Mψ,V_t U(t,s)V_s ψ〉 for t>s, by the two Duhamel identities with exact middle propagation. Its modulus integrates to at most (∫b√q)²/2. Adding twice the cross bound and the squared vector error proves

|Pr_actual(event)−Pr_reference(event)| ≤ (2B+2B²)δ < 197δ

for δ>0, with equality of probabilities at δ=0. This applies to every sign event and each setting without a bound on the incoming kinetic energy. Commutation with the reference event is essential to the first-order estimate.

## SA1333C · PROVED · Conditional source performance

On the stated Gaussian input the uniform packet centers are ±8t, variances 6+t²/6. Throughout preparation the plateau margin is at least 22 and variance at most 6+1/6. Thus the source vector error is ≤2π exp(−39/2)<10⁻⁷ by SR1332C. On the science slots the minimum margin is 24 and variance at most 12. The uniform bad probability is at most 4 exp(−24)<1/75000². The actual audit probability is at most (1/75000+10⁻⁷)² by the projection triangle inequality. The physical science record is within TV 10⁻⁷+B/75000<.00013 of the uniform record by comparing the prepared states first and then applying B on the ideal one.

For 96000 independent trials select audits privately with probability .65. Require no audit failures, at least 30000 science trials and win fraction at least .82 there. The probability of fewer science trials is below 10⁻³⁰ by the centered bounded-variable estimate of SR1332D. At θ=0 the science win mean exceeds .85 since 1/2+1/(2√2)−.00013>.85. Conditional on any schedule with enough trials, its lower tail is below 10⁻²⁰. The audit union bound then gives total rejection probability below .00002. For any phase and any such schedule the SR1332C estimator using all science records has expected squared chord loss below .00054 before selection on wins. This is not a risk guarantee conditional on passing a CHSH test.

## SA1333D · NO-GO · Separable explanation with arbitrary routing

Suppose at the private choice each incoming state conditional on past history is separable across the two excitation groups, with trusted reset pointers, free audits and the specified analyzer dynamics. Its reference win probability is at most .75 by product responses. The actual conditional win probability is at most .75+197δ by B. No independence across rounds is needed. With p=.65, t=.009 multiply a running process by zero for a failed audit, one for a passed audit and exp(t win)/(1+.75(exp(t)−1)) for a science trial. Its conditional mean factor is at most

1−pδ+(1−p)197δ(exp(t)−1) ≤ 1.

On acceptance the product exceeds exp(30000[.82t−.75t/(1−t)]) since log(1+x)≤x and exp(t)−1≤t/(1−t). Markov bounds acceptance by 10⁻⁷. The [check](checks/local.py) verifies constants. This also excludes convex quasifree preparations under the exact sector promise by SR1332D. It does not exclude arbitrary communicating classical devices that ignore the trusted dynamics.

## OPEN

Replace the selective destructive audit itself with a detector-independent geometry test, or bound systematic audit error. The analyzers are spatially separated in the model, not relativistically isolated. The energy-selective source interaction, audit hardware, timing overhead and reset remain unvalidated.
