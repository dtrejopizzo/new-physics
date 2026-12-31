# CLOSED · Correlated fading, detuning and early access

## Record check

[758](../phase-758-unmasked-disk-risk/FINAL-MEMO.md) leaves all three changes open. Use its notation and 100000 independent input states. [Search limits](bibliography/README.md), [check](checks/fading.py), [receipt](experiments/fading.txt). The tolerance box, prior and proof refinements are post-inspection. The first bound using the squared sum of later norm errors gave an upper risk near .000260 and failed to separate. No laboratory qualification.

## FAB1 · CONDITIONAL · Joint nuisance model and uniform risk

Keep UDR1–2 except as follows. During each coordinate block of N=50000 shots a latent schedule gives common power transmissions q_i in [0,.12] with realized block average at least .09. Its joint law is arbitrary and parameter independent. Conditional on the schedule each occupied rail suffers independent vacuum attenuation. This permits temporal correlations and correlated survival within a shot after averaging. It excludes unrestricted erasure flags. Keep the selected-label error cap .0005, no false counts, and independent resets conditional on the exogenous schedule of losses and errors. The receiver need not know the schedule.

Allow additional static bias errors in units E of absolute value at most .0005 on the signal doublet splitting and .0025 on each subsequent doublet splitting. Values may vary between shots. No extra off-diagonal control faults. The spatial correction to the dimensionless potential lies in [−.00012,0] by SPA2. Subtract its interval midpoint as a global phase, leaving norm h=.00006. In the first slot all other labels are fixed. Center the active splitting error too. The first branch probability error is bounded by

    d₀=(h+.00025)π/2+.00025.

After any slot, that register's occupation projectors commute with all subsequent Hamiltonians and the readout. Dephase its rail label immediately, without changing any final probabilities. Condition on a particular first branch and no subsequent wrong label so far. During the next slot all other rails are fixed, so their static bias errors are scalar phases. The conditional orbital state may be arbitrary. The ideal branch transfer remains exact on that entire orbital subspace. Centering the active splitting gives per-slot operator distance at most

    d=(h+.00125)·9.4+.00025,

since every later duration is below π√3/.58<9.4 by UDR1. Projection onto the wrong label costs at most d² conditionally. Summing probabilities of first errors bounds any later failure by 5d². Because success depends only on losses, an accepted sign has conditional mean within b=2(d₀+5d²+.0005)<.004053 of its intended coordinate. This holds also given the surviving register subset under the uniform label error assumption.

Set L(q)=1−(1−q)^6. By concavity and L(0)=0, the conditional expected accepted count in either block satisfies

    Σ L(q_i) ≥ m=N·.09 L(.12)/.12 > 20000.

Given the schedule, the count K has generating function bounded at 0≤t≤1 by exp(−m(1−t)), by multiplying the Bernoulli factors. Integration with weights 1 and 1−t respectively bounds E[1/(K+1)] by 1/m and E[1/((K+1)(K+2))] by 1/m². Empty probability is at most exp(−m)<10^(−10). Given the actual accepted subset the sign average has variance at most 1/K and bias bounded by b. Use the inverse-count inequality of UDR2 and project onto the disk. Total worst-case squared error is at most

    2(1/m+3/m²+10^(−10)+b²) < .000133.

This is a deterministic bound on expected risk over the entire tolerance class. It does not estimate or validate tolerances from data.

## FAB2 · PROVED · Grant an early protected route to the comparator

Allow a parameter-independent flagged route to protect a subset of the M=100000 original signal qubits before any mixing, with expected size at most .02 M. A protected input is available intact instead of being sent down the ordinary path. No copying, intermediate coupling to the remaining signals or protection of an arbitrary collective encoding. Grant any joint final measurement on protected and surviving systems, all flags, loss history and exact control knowledge.

Condition on the external schedule. Every attenuator factors into uniform transmission Q=.12 and residual transmission q_i/Q, including zero. Move the common channel before any fixed passive network on the unprotected inputs and independent ancillas by the UDR3 vacuum argument. Simulating the residual channel after the network only discards information. Grant all survivors of the common channel. With e=.02+.98 Q=.1376 the expected number of available qubits is at most Me. The argument permits a schedule-dependent network and arbitrary latent correlations independent of the state. It does not commute a nonuniform loss through a mode mixer.

For the same cosine-squared product prior of half-width a=.2, the exact sum of the two one-copy score variances in UDR3 is 1+1/(1−|r|²). Apply its collective score proof conditional on flags and average before the prior inequality. The passive worst-case disk risk is at least

    4 / {Me [1+1/(1−2a²)] + 2π²/a²} > .000136.

Combined with FAB1 this is a strict but small certified gap. These are one-sided bounds, not the location of an optimal transition. The active arm uses five additional electrons per signal and the passive arm can also use ancillary electrons. The bypass is a specific grant of raw input access, not an arbitrary early instrument.

## FAB3 · NO-GO · When a direct record simulates replication

In a separate homogeneous ideal control with transmission q, let each original signal independently bypass with probability p, otherwise undergo direct loss. The available fraction is e_p=p+(1−p)q. For one fixed basis the ideal six-electron record can be simulated exactly from these flagged qubits if and only if e_p≥L(q). Sufficiency: keep an available qubit with probability L(q)/e_p, measure that basis, sample the original survivor pattern conditional on nonempty and assign the measured label to every survivor. Otherwise report empty. Necessity: opposite basis endpoints have output total variation L(q), whereas the flagged input trace distance is e_p. Any measurement on the common erased branch contributes no contrast. At q=.092 the threshold is 1−(1−q)^5, between .382795 and .382796. This is an exact simulation threshold for the ideal full record, distinct from the conservative risk comparison.

More generally, when an entire shot survives or vanishes together with probabilities q and 1−q, the same marginal efficiency yields no benefit over an unrestricted direct surviving qubit. Conditional on survival the entire interacting device defines a POVM on that qubit by fixing the ancillas, applying the unitary and pulling back the effects. A direct survivor can implement it, and a lost shot returns the same empty record. This works even for imperfect known controls and independent readout noise applied to surviving shots. Such common erasure violates the capped schedule in FAB1. A mean efficiency alone cannot support the claimed separation.

Next test whether the required exposure and detuning assumptions can be independently certified at a cost consistent with the finite-shot gap. All grand gates remain open.
