# CLOSED · Certifying the incident register through an interacting instrument

## Record check

[Coverage](bibliography/). PA1296D failed with standards inserted after capture. Move the switch before the first suspect interaction and use the already established COR4 ceiling. All results DERIVED. Budgets selected during analysis. The intervention changes what must be trusted at the source.

## UA1297A · PROVED · Source cut and spectator allowance

Condition on past history. Fix six orthogonal incident positive-energy modes, e.g. the FC1287C packet in six lines above a filled sea. Take a fresh private route coin. On audits inject a uniformly selected occupation word in those modes with a common spectator and apparatus state σ. Require no extra route tag. All dynamics from that cut to the pointer interface form one channel on the incident modes when the rest starts in σ. This includes interacting capture, decoding, losses and memory. The channel can depend on history. As in PA1296A, require the binary response to be committed independently of the later pointer readout choice. A missing pointer is a trusted erasure scored zero. Do not condition on successful capture.

For science allow the actual joint input to differ from ρ⊗σ by trace distance ≤d, where ρ is the incident six-mode reduction. Use half trace norm in the ordered mode representation, with even states and a common representation for spectators. The complex score has modulus ≤2 so its mean changes by at most 4d by contraction of outcome TV. One sufficient condition is an initially independent apparatus and probability ≥1−δ of a fixed pure spectator configuration also used on audits. Project a purification onto that configuration and normalize. The overlap is at least √(1−δ), giving trace distance ≤√δ after restriction. The projected register state differs from ρ by at most δ since the discarded outcome enters its marginal with weight at most δ. Thus d≤√δ+δ. For instance δ≤10^(−5) suffices for d≤.004. In a sea representation with finitely many excess excitations, the expected number of unwanted particles and holes bounds the nonvacuum probability by the number operator inequality. This sufficient condition need not hold in thermal reservoirs. Exact product transfer can also use a mixed spectator.

Define p_i as the ideal forbidden path probability for a random audit conditional on the past. The two forbidden events are +3 except on A and −3 except on B. PA1296A applied to the composed channel now gives

|E[X | science, past] − g_i z_i| ≤ 2√(64p_i)+64p_i+4d+β,

where z_i=2ρ_BA, |g_i|≤1 and β bounds the complex mean error of the Fourier optics. For example TV ≤.0025 gives β≤.01. All joint states and channels here are evaluated at the upstream cut. No assertion that the capture itself preserves Gaussianity is needed.

For convex mixtures of parity-invariant quasifree incident fields, |z_i|≤1/4 by [COR4](../phase-710-coherence-order/FINAL-MEMO.md). Indeed the complementary-word matrix unit is the ordered product of three lower creations and three upper annihilations up to sign. These are six canonical annihilators in a particle-hole convention. Their pairing block has norm ≤1/2 as the off-diagonal block of the centered generalized covariance with spectrum in [−1/2,1/2] by CAR positivity. Wick gives a Pfaffian of modulus ≤(1/2)^3 by taking the square root of the determinant bound. Doubling and convexity give the ceiling. Equal real rail Slaters attain it. It improves the sufficient .5 threshold of PA1296B.

## UA1297B · PROVED · One tolerated flag under history dependence

Use N=30000 shots, audit probability h=.6, d≤.004, β≤.01. Let r_i be the observed flag probability conditional on audit and past. Require r_i≥.99 p_i, for example at least .99 sensitivity to each forbidden path with direct measurement diagonal in that basis. Let K be the observed total. Withhold rejection if K>1. With Y_i the flag indicator (zero on science), E[10^(−Y_i)|past]=1−.9 h r_i. Therefore

10^(−K) exp(.9 h Σ r_i)

has expectation ≤1 by iteration. The probability of K≤1 with hΣr_i≥10 is at most 10 exp(−9). Outside that exception on passing, the average p_i is at most 10/(.99 hN). Jensen bounds the mean leakage term by .416.

Form S as the average over all N of X times the science indicator divided by .4. Reject the incident convex Gaussian null only if K≤1 and |S|>.84. On the good passing event the modulus of the average predictable mean is at most .25+.416+.016+.01=.692. Each complex increment has modulus ≤5. Eight fixed directions bound the probability of centered deviation above .14 by 8 exp(−N·.85·.14²/50) using the conditional interval argument of PA1296B. The sum of these two tail bounds is below .002. The analysis uses all shots without conditioning on passing. It also yields a one-sided lower bound max(0,|S|−.582) on the average incident |z_i| on passing with the same error probability, since .416+.016+.01+.14=.582.

## UA1297C · PROVED · Power with a two-body capture stage

Suppose each observed audit flag probability r_i≤.000004 and actual science means have projection ≥.95 in a fixed direction. The probability of two or more flags is at most C(N,2)(.6·.000004)² by iterated conditional expectation on every ordered-in-time pair. The one-sided science miss costs at most exp(−N·.11²/50). Total miss is below .004. This point consumes 30000 combined runs, 60000 register and pointer preparations, with 18000 expected occupation audits. It does not include characterizing the independent readout or the preparation apparatus.

For an explicit realization take identical FC1287C linear gates with s>1−1/70000 followed inside the capture instrument by a controlled two-body phase before ideal pointer encoding. On stored modes use H(t)/ℏ=Σ_{j<k} u_jk(t)n_j n_k with integrable real coefficients. All occupation probabilities are unchanged. The extreme coherence acquires a fixed phase equal to the difference of integrated energies of A and B up to sign. A single pair with integrated coefficient π implements an entangling conditional phase on suitable rail superpositions. The witness uses the modulus and tolerates this fixed rotation. Independent complementary baths yield z_out=s³ z_in before this interaction. Hence unit incident coherence and the ideal Pauli product analyzer give projected mean above .95 at constant phase.

For uniform audits each of the two extreme output words can be reached from a wrong input at Hamming distance k with probability ≤(1/70000)^k by AT1284B. Summing gives

p_i≤(2/64)((1+1/70000)^6−1)<.000003.

Direct readout with at most .000001 additional false flags meets the power assumption. The positive example concerns a commuting interaction. Soundness allows arbitrary noncommuting interactions, without a promise of power for them.

## UA1297D · NO-GO · Spectator label attack

Take all six science modes in a Slater word, an extra orthogonal spectator occupied only on science and empty on audits, and an instrument reading that spectator. It uses the correct pointer on every audit and on science replaces the register with the ideal unit-coherence preparation before encoding. The resulting records agree with a genuine unit-coherence input and empty spectator under the ideal instrument. The false incident science state is a Slater determinant. Even the extra particle can be avoided by switching between two orthogonal occupied spectator paths of equal energy. Thus checking the register words or total particle number alone cannot establish the source cut. The bound on spectator distinguishability is a substantive assumption.

## OPEN

Certify or avoid the external spectator assumption in a chiral preparation with unknown correlations. The present result is a witness of departure from the convex Gaussian class. It does not identify a particular interaction, certify contextuality, or reconstruct an unknown field state.
