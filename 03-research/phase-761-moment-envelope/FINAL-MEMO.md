# CLOSED · A six-moment comparison and its finite audit obstruction

## Record check

[760](../phase-760-accepted-pilot-audit/FINAL-MEMO.md) rules out inference of peak support. Replace the peak by an expected maximum at the actual horizon. Keep the unmasked [759](../phase-759-fading-access/FINAL-MEMO.md) experiment, not the selective pilot estimator. [Search limits](bibliography/README.md), [check](checks/moment.py), [receipt](experiments/moment.txt). Polynomial, tolerances and margins were chosen after examining the two example laws. No fitted observations or priority claim.

## MEN1 · PROVED · Moment envelope for collective mixing

Let M=100000 and let each of M output time slots have a common transmission Q_i on its modes. Conditional on this exogenous schedule the vacuum attenuators are independent. All unprotected output modes pass through these slots. For the active comparison assume iid schedules with generic value Q in [0,1]. Set

    c=.1075, h=.0025, P(t)=(t−c)³−19 h²(t−c),
    u=E[P(Q)²],   L=E[1−(1−Q)^6].

Assume u≤3.1·10^(−13) and L≥.493. Both are functionals of the population law of the count K from six certainly occupied rails, before any sign error. Indeed E[choose(K,j)]/choose(6,j)=E Q^j by summing subset indicators for j=0,...,6. L is the nonempty fraction. Neither condition bounds the essential supremum away from one. In particular both alternating laws of APA3 satisfy the conditions strictly with u=63/204800000000000 and L=7906673989209/16000000000000. An arbitrarily small positive admixture of unit transmission is allowed by continuity.

Put r=c+√19 h. The function g(t)=P(max(t,r))² is convex and nondecreasing: it is zero up to r, and thereafter P is nonnegative increasing and convex. For H=max_i Q_i,

    g(E H) ≤ E g(H) ≤ Σ_i E P(Q_i)² ≤ M u < g(.165).

Thus E H≤.165. This step also holds under arbitrary correlations if u bounds the slot-average moment. It is an expectation bound at this horizon only.

For the passive class of FAB2 grant the entire schedule, arbitrary global passive mixing of unprotected inputs, a flagged subset of original signal qubits protected before mixing, and collective final measurement. The protected count B may depend on the schedule but has E B≤.02 M and carries no parameter information itself. Conditional on both flags and schedule factor out common transmission H before the mixer by commuting uniform attenuation to the inputs. Remaining output attenuations Q_i/H can be simulated after the mixer, with H=0 trivial. Grant the flagged surviving qubits. Their expected total including bypass is E[B+(M−B)H]≤.185 M. This bound does not assume the mixer respects slot boundaries. By the trace score and product-prior integration in [758](../phase-758-unmasked-disk-risk/FINAL-MEMO.md) and FAB2 with a=.2, the worst-case disk risk of every such estimator is at least

    4 / {.185 M [1+1/(1−2a²)] + 2π²/a²} > .000102.

The argument uses the actual maximum conditionally and averages information before applying the prior inequality. Simply commuting mean transmission through the network would not justify it.

## MEN2 · CONDITIONAL · Matching active budget

Use the six adjacent two-rail registers, ramps, static detuning allowances and independent reset assumptions of FAB1. Transmission is now drawn from MEN1 instead of the capped schedule. No calibration pilots or trusted extra input gates are used. For each of two coordinates take N=50000 independent shots, use the first surviving register in order 0,...,5 and the successful-sign average with zero fallback and final disk projection. Label error probability conditional on selection is at most .0005. The earlier coarse bound gave .000113808 as an upper risk for the example laws, insufficient for separation.

A later gate error cannot change a previously frozen label. In the dephased branch proof of FAB1, if register i supplies the sign, only first errors at j≤i can matter. Given q and any survival, the chance of choosing i is proportional to (1−q)^i, hence the chance of i≥j is at most (6−j)/6 by monotonicity. This is uniform under mixing, including slots with no chance of success, which never contribute. The wrong-label bound for gate j conditional on previous correctness applies independently of the survival subset at fixed exogenous conditions. Let τ_j=π√3/Δ_j with shifts from UDR1. Consequently the absolute conditional sign bias is at most

    b=2[.0005 + .00031 π/2 + .00025
         + Σ_{j=1}^5 ((6−j)/6)(.00131 τ_j+.00025)²] < .003080.

This is an analytic upper bound from the spatial and bias errors, not a measured error rate. With iid fading the accepted count is binomial with parameter L. Given the success indices, independent trials have sign variance at most one and individual bias bounded by b. Apply UDR2's inverse-count integration with m=N·.493. Uniform total squared risk is at most

    2[1/m+3/m²+10^(−10)+b²] < .000101.

The two bounds are unconditional for every specified law in the class. They do not transfer the selective APA2 guarantee to unconditional risk. The experiment still assumes the physical controls, exactly six loaded electrons, no false clicks, and no unrestricted pre-loss detector.

## MEN3 · NO-GO · Identifiability does not buy finite power

Take either APA3 example A and contaminate independently on each slot with probability 10^(−7) by replacing Q with 1. The resulting law violates the u condition since 10^(−7)P(1)² alone exceeds its threshold. Couple both experiments using the same fading and trial randomness until the first replacement. The chance of any replacement is at most .01 in M slots. This bounds total variation even for observing Q directly, arbitrary synchronized probes, adaptive protocols or collective readout. Hence any test certifying membership with false certification probability ≤.01 uniformly outside the class passes on A with probability ≤.02. No actual data were collected. This concerns certification of this sufficient condition only. It does not prove that the risk gap fails under contamination.

Next seek an information bound that charges rare highly transmitting slots by their number or mode capacity rather than the maximum over all slots. Distinguish robust performance from validation of a particular sufficient moment inequality.
