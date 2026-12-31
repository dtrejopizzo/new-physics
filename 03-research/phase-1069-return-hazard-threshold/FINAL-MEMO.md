# CLOSED · A reliability criterion for unmetered returns

## Record check

[Design](DESIGN.md), [sources](bibliography/), [check](checks/hazard.py), [receipt](experiments/hazard.txt). Reopen [1068](../phase-1068-reuse-and-thermal-risk/FINAL-MEMO.md) route 1 with no limit on return attempts. The criterion concerns the ability to reduce a loss model to perfect recycling. It does not assert perfect recycling suffices.

## RHT1069A · CONDITIONAL · Resource law

Fix N projected triples at common phase, transmission in (0,1), and an independent initial auxiliary bank of mean charge at most H. Permit the passive adaptive class of RTR1068A with any finite number of individual count operations and no common bound on expected returns. Each attempt to retain a resolved occupied orbital either returns that electron unchanged or erases it. Erasure does not disturb other modes. It may be heralded. The classical loss process is parameter independent given the recorded history and independent environmental seed, with no side observation of the input. Before attempted occupied return i the conditional probability of failure, given that it is requested and the past accessible history, is at least h_i in [0,1]. The index counts occupied requests across the entire apparatus. No extra particles are injected outside the budget. This is not a model of coherent partial return or loss on unused orbitals.

## RHT1069B · PROVED · Divergent lower hazards force a gap

Let R count requests and Q initial auxiliary charge. For L positive put A_L=Σ_{i=1}^L h_i. The number of failed returns never exceeds 2N+Q on the projected input by charge conservation. Thus

    A_L Pr(R≥L) ≤ Σ_{i≤L} h_i Pr(R≥i) ≤ 2N+H.

The second inequality follows by conditioning at each request, with no independence requirement. On the actual selected thermal input replace 2N by 3N. For constant lower hazard h>0 this also gives E R ≤ (3N+H)/h by summing all request probabilities. In a decreasing schedule the tail bound alone is enough.

Suppose A_L diverges. For any fixed positive rank-deficiency probability s choose integers J,L with Pr(Q>J)≤s/4 by Markov and (3N+H)/A_L≤s/4. With probability at least s/2 the rank is deficient and Q plus successful returns is at most J+L. Conditional on fixed classical seeds, implement failures by discarding and successes by replacement as in RTR1068A. Revealing a seed only strengthens the Fisher upper comparison. No lower hazard is required after seed disclosure, since the charge estimate was taken before disclosure. The branch bound with cutoff J+L and τ=s/(4W₀) now yields deficit ≥εs/4, independent of allowed tree depth. Here W₀ and ε are those of RTR1068A for that cutoff. This covers hazards tending to zero as slowly or quickly as any nonsummable schedule permits. In particular, repeated empty reads and an infinite mean for the number of occupied attempts need not remove the obstruction.

## RHT1069C · PROVED · Transfer to two unknown continuous phases

Keep the precise thermal experiment, prior mean rank cap 1.70 and periodic loss of RTR1068B–D. Only the initial auxiliary charge is budgeted by H here. Assume the conditional hazard floor holds under the actual thermal prior. Choose J,L so H/(J+1)≤1/40 and (6+H)/A_L≤1/40. The real experiment then has probability at least 0.10 of missing a partner with total charge cost at most J+L. The joint event includes latent supply charge and, if necessary, the erasure flags. It is bounded so the selected-stream distance η≤0.01 transfers at least 0.09 probability to the projected experiment. No statement about projected hazard floors is needed.

For cutoff J+L take τ=1/(25W₀). Applying the projected branch inequality at each point and averaging leaves common score deficit at least δ=ε/20. The differential bound remains 6/5. The same gain identity and fixed joint reader of RTR1068D give a thermal summed MSE advantage above δ/(2κ²) for κ≥4000/δ and η≤δ/(64κ²). This is a different finite choice of prior and bandwidth for each H and divergent floor. No experimental scale or matched control cost follows.

## RHT1069D · PROVED · Summable schedules and a sharp limitation

Now assume the actual failures are heralded, independent, with deterministic probabilities h_i and finite sum. Assume the schedule advances on any occupied return including a dummy cycle before the signal arrives. Compare the existence of sequences with some finite uniform mean initial charge bound, a fixed positive saving probability and vanishing projected common deficit. The numerical charge bound and saving probability may change.

Lossy existence implies perfect-return existence by voluntarily erasing via classical coins. Conversely, suppose an ideal sequence exists. Choose a fixed index m after all certain failures and with Σ_{i>m} h_i<1/2. Use m+1 spare electrons, reusing one until erased and then moving to the next. Burn the first m requests and then a further n dummy requests, aborting dummy preparation on a failure after m. This succeeds with probability at least 1/2 by a union bound. On abort measure all partners by passive full-score counting as in PAR1063B. On success start the ideal protocol after index m+n. No signal was touched before this choice. A later failure can be handled by terminating with an arbitrary record.

To see why rare failures here do not require any continuity of Fisher information, independently presample enough future coins for the finite ideal tree. For any ideal path its no-failure copy has probability equal to the ideal path probability times a parameter-independent product at least 1−Σ_{i>m+n} h_i. Its log derivative is unchanged. Keep the heralds separate. Summing these nonnegative information contributions controls the loss by the full information times that tail. The missing-rank probability is at least half the ideal saving probability times the same factor. Hence the equivalence holds. This is a reduction, not a construction of the ideal sequence.

For h_i=1/(i+1) the survival probability through n dummy requests is 1/(n+1). For h_i=1/(i+1)² it is (n+2)/(2(n+1)), by telescoping. The latter leaves unbounded reuse probability even with one electron, preventing a general tightness proof by charge alone. Conversely a single fair hidden coin that fixes every potential failure to the same value has marginal failure 1/2 per index but never loses on half the runs. Marginals cannot replace conditional lower hazards. The finite checks illustrate these differences. They do not prove any ideal passive saturation.

The remaining issue is lossless reuse itself. In particular one needs either a depth-independent obstruction without a charge-tail estimate or an explicit lossless construction. A separate physical question is whether independent dummy cycling can actually improve a return channel.
