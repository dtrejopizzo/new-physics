# CLOSED · A finite operational separation for phase prediction

## Record check

[Coverage](bibliography/). UG1318D treats local Fisher trace. Here an additive hidden-message payoff replaces differentiation. The phase design, threshold and batch choices were made during analysis. DERIVED, priority OPEN.

## PP1319A · PROVED · Exact finite design

Use SI1300A with D=2m=binom(2L,L), c=2^(1−L). Write z_j=exp(iφ_j) for the phase in entry B_j,A_j, of magnitude r/D, 0<r<1. A receiver reports a complex vector w of Euclidean norm at most one before seeing the key. Pay

S = Re Σ_j conjugate(z_j) w_j.

Thus |S|≤√m. The key is either independent uniform angles or one uniform integer h in 0,...,2m with z_j=exp(2πi jh/(2m+1)), j=1,...,m. The characters with frequencies −m through m are orthonormal by geometric summation. Both designs have zero means, E conjugate(z_j) z_k=δ_jk and E z_j z_k=0. For any fixed strategy these moments suffice because the input state is affine in z and its conjugate. This concerns expected payoff, not equality of entire likelihoods. A design reproducing all these moments needs at least 2m+1 atoms by orthogonality. Keep all preparation labels hidden and forbid correlated side channels.

For an effect M of nonzero trace its prior mass is tr M/D and the posterior mean vector has entries r M_{B_j,A_j}/tr M by expansion. The optimal conditional expected payoff is the norm of this vector. Positivity gives Σ|M_{B_j,A_j}|≤tr M/2. Thus unrestricted value is r/2, attained by resolving the complementary block and reporting its measured equatorial sign on the corresponding coordinate. The labels are fully compatible outcomes of one measurement.

## PP1319B · PROVED · Three distinct accessible values

For a normalized Slater leaf the posterior norm is r√(Σv_j²)/2 in PA1316A notation, at most r√c/2. The abstract matching POVM attains it because each supported v_j=c and Σv_j=1. A finite menu suffices: include the normalized posterior reports of PA1316C, the unrestricted reports of A and the finite reports of D. Upper bounds hold even with unrestricted menus.

A passive finite circuit has supremum strictly below r√c/2 for L≥3. Indeed equality of the leaf bound requires Σv_j=1 and every nonzero v_j=c. PA1316A's minor argument alone forces a balanced matching plane without any phase condition. Hence the linear residuals of UG1318A vanish on the zero set of this continuous leaf slack. Any sequence approaching equality would have expected squared residual tending to zero after refinement. UG1318A–C forbid precisely such a sequence, independently of Fisher information. In particular this payoff separates even approximations to the abstract finite matching POVM in operational probabilities: with reports fixed, convergence on the finite design would imply convergence of the finite expected score.

## PP1319C · NO-GO · Coherent pooling cannot improve the independent-message value

Give N independently keyed messages in orthogonal copies, arbitrary finite joint passive processing, arbitrary Slater ancillas and feedback, and allow all reports after the last message. For the jth payoff integrate all other keys first. The corresponding other systems become independent maximally mixed fixed-number sectors. Each is a mixture of occupation Slaters, and their product is a mixture of Slaters on the joint space. Number sectors are fixed so a fixed ordering of the orbitals implements this tensor identification. The protocol for this marginal is therefore a randomized single-input passive protocol. Its mean cannot exceed the single-use supremum. Add the inequalities and repeat near-optimal one-copy protocols for the reverse bound under unrestricted finite passive budgets. The same upper bound holds with tighter resource caps or fixed passive ports and independent exogenous noise. No intermediate memory dimension was used.

This eliminates a collective loophole for independently varying phases with additive payoff. For repeated copies of the same unknown phases the other systems need not be independent of the target. The argument then fails. It also requires that neither the hidden keys nor realized payoffs are fed back before completion.

## PP1319D · CONDITIONAL · Six-rail implementation and a bounded test

Assume the ideal independent encoded three-electron inputs, clock and cold shared ports of MA1312 and the noise and receiver error hypotheses of SE1311A–C. These are unverified engineering conditions. Take L=3, m=10, r=.3. Use the parity pointer and Fourier readout CP1304A with no commanded mask rotations. Idle mask slots fit within the same clock. Erasures score zero. Report the single complex score of that construction on the indicated coordinate. Thus |S|≤1. The noiseless target coefficient of entry B_j,A_j is one: the complementary minors have equal modulus and summing their squared moduli gives one. The finite key average removes all other entries, including the conjugate. No unknown gain orientation is inferred from the challenge data. Require the prescribed phase convention and bounded implementation error.

In fresh vacuum the matched ports multiply each target coefficient by s⁶, since all six occupations differ and the two-port amplitude is −s. SE1311B's averaged perturbation estimate applies to each complex score operator (the norm bound for ordered insertions uses only its norm, ≤1 by dilation). Thus the real part of each coefficient exceeds (1−.000377)⁶−.00328−.004>.99. With 96000 admissions the same SE1311C record TV allowance applies uniformly conditional on any key sequence, so the expected average is above .1484 after subtracting twice 49·10^(−9). The common serial budget fits under 100000 T₀ including emission. Passive expected payoff is at most .075 even for joint processing by C. The physical comparison grants an auxiliary Slater electron to passive processing. Only the pointer arm has the controlled interaction. The result assumes valid message preparation, no extra correlated systems and benign passive environmental inputs (vacuum or independent gauge-invariant quasifree states, whose finite restrictions diagonalize to occupation mixtures). For continuum passive processing this reduction applies to finite mode circuits or limits of their record laws.

For a separate sampling test restrict reports to at most one nonzero entry of modulus ≤1 on both arms, retaining the pointer performance and the conservative passive upper bound. Use 24000 blocks of four and threshold .112 on the empirical mean. Require independent resets between blocks, or conditional block means obeying the respective bounds given all prior blocks. Arbitrary joint passive processing within each block is allowed. The latter guarantee does not follow from C for a single coherent 96000-message experiment. For block scores in [−1,1], the centered conditional log moment generating function has second derivative equal to tilted variance ≤1, hence is bounded by t²/2. Iteration and exponential Markov give one-sided errors ≤exp(−24000 gap²/2), each below 10⁻⁶ by the [rational check](checks/local.py). Reset costs and independence require separate justification. The 21-key mean identity holds independently of this additional sampling assumption.

## OPEN

Bound false positives without block resets under collective passive storage, or quantify trusted preparation error including side channels. This score measures prediction of fresh phases, not calibrated reconstruction of a common unknown packet. No macroscopic hardware gate or priority audit is closed.
