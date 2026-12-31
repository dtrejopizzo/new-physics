# CLOSED · What the buffer buys

## Record check

[613-1](../phase-613-heralded-phase-fusion/FINAL-MEMO.md) reopens with explicit storage and alternatives. [Search limits](bibliography/README.md). Independent phase randomization as a stress experiment, the unencoded control and the lifetime test were selected after design. [Check](checks/price.py) and [receipt](experiments/price.txt) certify rational comparisons. No priority claim.

## STP1 · PROVED · Reference-free phase benchmark

Use HPF1 with exact phase transfer δ=0. Fix successful paired preparation, identical independent vacuum transmission η on each rail before decoding, no side information about the common offset, and a fresh uniform offset per attempt as an admissible adversary. No receiver couples to the source before the loss. Assume ideal input modes, optionally tensored with independent spectator modes. This is an information bound on the averaged experiment. It also bounds uniform local mean-square performance via the argument below.

For L parties per copy let each digit denote the occupied rail repeated L times, with the two digits indexing P and S respectively. Averaging the offset kills coherences between different sums of digits. The resulting mixture has weights 1/4,1/4 on 00,11 and 1/2 on the coherent combination of 10 and 01 with phase θ. Each off-diagonal factor |0⟩⟨1| in the latter term is multiplied by η under independent equal vacuum loss (one electron in a two-rail encoding). All 2L factors must survive. Consequently the only phase-dependent block is a normalized equatorial qubit of weight

    a_L = η^(2L)/2.

All lower particle sectors and the remaining full sectors are phase independent. The pure derivative bound of [607](../phase-607-local-gibbs-chain/FINAL-MEMO.md) gives Fisher ≤a_L for arbitrary measurements. For n independent preparations grant all block labels. With j informative blocks the horizontal derivative of the tensor product has squared norm j/4 by orthogonality, so even collective information is at most n a_L. Independent preparation erasures with known joint success probability p multiply this by p when failed pairs are discarded with a flag. Any estimator locally unbiased at a nominal phase for all offsets with differentiation valid under averaging is locally unbiased in the averaged experiment. Its worst offset mean-square error there is at least 1/(np a_L) by score Cauchy–Schwarz. This does not bound the average of known-offset Fisher informations.

Attainment needs no storage for estimation. At each party simultaneously measure P0,S0 in a balanced basis and P1,S1 in a balanced basis, keeping the score zero unless both pairs give a single count at every party. Multiply all differences and correct the fixed fermionic reordering sign. The other full sectors have empty pairs. In the informative sector the product is a parity with expectation cos(θ−φ) by the off-diagonal action of each difference, tuning one rotation phase φ. At quadrature the unconditional mean derivative is a_L and the second moment a_L. This attains the bound and is insensitive to the actual common offset. Local quadrature presumes a nominal phase. The delayed HPF fixed-basis statistics can likewise be reproduced by concurrent measurements and subsequent sorting because disjoint even effects commute. Such sorting does not enforce commitment before settings under a hostile detector model.

## STP2 · NO-GO · The encoded source does not dominate equal-budget phase estimation

Keep one unknown phase application on A per signal and the reference bypass as in CMW1. Omit the conditional gates and leave B,C in known phase-independent orbitals on each copy. Keep both additional electrons in each preparation, the same columns, common offset on A, clocks, attempted transmissions, and independent preparation erasures. This assumes access to the encoder and that drift enters A before it. Ignore the spectators at readout. The preceding simultaneous two-pair measurement now has L=1 instead of 3. The ratio a₁/a₃=η^(−4) exceeds one at every 0<η<1. This comparison does not apply to a compulsory encoded input or a requirement to certify a non-Gaussian witness.

For a finite window use the HPF3 common polar capture on both copies. Assume uniform loss on the entire accessed field before the receiver, equivalently after passive capture by vacuum covariance, with no access to environment ports. The product of the two differences and its square each change by at most 16ε by DTR3. Its mean derivative changes by at most 16ε since the incident signal derivative has trace norm one and loss contracts it. Thus in the randomized-offset experiment the per-success Fisher information of this control is at least

    (a₁−16ε)²/(a₁+16ε) > 0.44

at η=19/20 and ε=1/8192. The encoded ceiling is below 0.368 even with unrestricted access after the same loss. Both comparisons use ideal analyzers. Extra pilot standards that reveal the common offset would change the model.

## STP3 · CONDITIONAL · Explicit additional memory cost

Retain all HPF3 nuisance budgets. After routing and before analysis, suppose each stored rail pair suffers independent extra equal transmission s and independent random relative phase with real mean phasor c in [0,1]. Their action is a Gaussian channel followed by a classical mixture of local phase rotations. Both preserve the conditional Gaussian null. The herald arm is unchanged. Each stored equatorial difference is multiplied in the adjoint by sc, so the joint signed ideal mean, including its capture error, acquires exactly v=(sc)³. Final analyzer errors remain additive. In particular the quota, concentration and null bounds are unchanged. Write a=a₃, l,u for the HPF3 herald bounds and e=13/250. A conservative sufficient threshold is

    b=(a/100+72ε)/l+9/2000,
    v > (17/24+2e+b)u/a.

Indeed the predictable radius is at least va/u and its bias at most b. The [receipt](experiments/price.txt) shows v≥199/200 suffices for both rejection and the previous 0.11 radian guarantee with joint confidence above 0.999. This is additional degradation beyond η, and a sufficient design margin, not a necessary lifetime.

For exponential laws s=exp(−t/T_loss), c=exp(−t/T_phase) with t the required wait after capture, a simple sufficient condition by exp(−x)≥1−x is

    t(1/T_loss + 1/T_phase) ≤ 1/600.

Thus equal lifetimes of 1200 waits suffice in this budget. The wait must include herald readout, communication, setting choice and switching. No measured lifetime or absolute latency is supplied. If phase noise is shared across the three stored pairs the relevant factor instead involves the characteristic function of their sum.

## OPEN

The buffer serves causal commitment. Its cost cannot be credited as a phase-only advantage. Determine whether a joint certification and estimation task beats matched controls when the unknown phase arises in the medium rather than in a selectable encoder. Device and literature validation remain open.
