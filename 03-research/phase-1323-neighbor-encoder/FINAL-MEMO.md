# CLOSED · Signed swaps on a six-site path

## Record check

[Coverage](bibliography/). EB1322D used an arbitrary six-mode logarithm. Here only diagonal controls and signed nearest-neighbor hopping are required at the source. Constants selected during analysis. DERIVED, priority OPEN.

## NE1323A · PROVED · Compilation

Use exactly three electrons in six orbitals, laid out in logical order 1,4,2,5,3,6 along a path. Occupation words retain the original logical wedge order, so physical input preparation must respect this fixed sign convention. Science commands in ST1321 are monomial unitaries. Attach destination indices to the initial orbitals and sort them by six alternating layers of disjoint adjacent compare-exchanges beginning at the first edge. The [enumeration](checks/local.py) checks all 720 permutations and at most 15 swaps. A swap uses the Hermitian hopping X=a†_i a_j+a†_j a_i with signed area sπ/2, s=±1. It gives the transposition with factor −is on both moved one-body basis vectors. The full ideal product differs from the desired matrix only by input column phases. Apply a single compensating diagonal layer first, including all private phases, for the chosen signs. Second quantization preserves the full matrix identity including fermion signs.

On audits omit the random triple exchange since it commutes with the swap observable. After the diagonal twirl, the three neighboring pairs can be measured in symmetric and antisymmetric bases by one simultaneous hopping layer of area π/4 per edge with input phase corrections. Indeed the first row (1,−i)/√2 becomes (1,1)/√2 with second-column phase i, and the other row is proportional to (1,−1). Count the antisymmetric parity. This implements ST1321C on the fixed sector.

## NE1323B · PROVED · Persistent error with private sign choices

Condition on an arbitrary exogenous drift table independent of source, routing subset and private random coins. At each science swap assume the actual area is s(π/2+δ_j), |δ_j|≤.00012. Values may persist across all slots and depend on gate location and intended permutation, but not on the fresh independent fair signs. First ignore other errors. Let U be the target and R the actual unitary times U*. For a partial product in chronological order the new relative error is

R_j = exp(−is_j δ_j X_j) V_j R_{j−1} V_j*,

where V_j is the ideal signed swap. The diagonal correction cancels in this recursion, so the initial R is identity despite dependence of the correction on future signs. The mean of R is diagonal at every step. Indeed conjugating a diagonal by V_j just permutes it independently of sign. Averaging the exponential gives cos(δ_j X_j), diagonal since X_j² projects onto single occupation of the two sites. This proves the induction. On the entire three-particle sector ‖X_j‖=1. Hence

‖E R−I‖ ≤ v/2,    v=15(.00012)²,

by telescoping contractions. Also ‖E[(R−I)*(R−I)]‖≤v by unitarity. In particular the expected squared Hilbert–Schmidt error is at most 20v. This bounds the second moment needed in EB1322A without assuming that each realized matrix error is small enough for its original pointwise bound.

Allow an additional fixed output diagonal drift per science slot, independent of all commands, with absolute relative phase ≤.015 radians on every complementary pair. Include this rotation in the reference target. It preserves the Choi spectrum bounds by unitary conjugation and only rotates each target character by a known-to-the-analysis unit modulus factor. The passive weighted decomposition CT1320A is unchanged up to phases. The active signed science mean can decrease by at most .15·.015 since |exp(ix)−1|≤|x| and the unperturbed transfer coefficient has modulus at most one by score contraction. No phase knowledge is granted to the active decoder.

Finally allow additional sector unitary error ≤10⁻⁶ in operator norm per entire compiled science command, including phase compensation defects. Assume errors local conditional on the drift table. By the triangle inequality in mean square the root expected squared Hilbert–Schmidt error divided by √20 is below .00047. The operator norm of the mean error is at most b=v/2+10⁻⁶. For the Choi cross term condition on the original target command before sampling implementation signs. The EB1322A proof now gives excess at most 2√1.3 b + 20(.00047)² < .00022·.7/20. For the active score, the same unitarity identity bounds the root mean squared error on every unit input vector by √v before residual defects, hence an absolute mean score change ≤2·.00047 after defects. This controls the local expectation operator in EB1322C even on entangled sources.

## NE1323C · CONDITIONAL · Time and joint errors

Assume signed tunable hopping and independently programmable on-site phases. Use sine-squared pulses in units T₀. A diagonal layer of duration .0016 costs area norm ≤3π after wrapping phases. Each of six routing layers takes .0008 with simultaneous area norm ≤3(π/2+.00012). Both fit peak 12000 and derivative 10⁸ in scaled units. The audit fits these slots as well. Other faults must respect actual caps. Keep the EB1322 ancillary and latency assumptions, including .006 for private commands, routing overhead and audit detection. With 95040 slots, 7920 audits and 87120 science messages,

95040(1+.0064+.006+2·.0135+.00347+.0034) < 100000.

Retain the global leakage alphabet of size 2²⁰, fixed-charge isolated source, private independent controls and thresholds .075 and .85. The EB1322B null tail is bounded by

2²⁰ exp(−87120[(.075−.0375)²/2−.00022]) < 10⁻¹².

Assume the audit unitary error is at most .005. In the independent route comparison of EB1322C, the remaining margin is

g=.15·.85−.075−.15(.01+.01+.015)−2·.00047.

The first two .01 terms allow audit score and receiver transfer errors. The random-route operator proof applies conditional on the same exogenous table for either routing choice at each slot. With the original independent comparison receiver and unrelated encoder drift, the fresh joint error is at most 95041 exp(−95040 g²/(2·1.8²)) < 10⁻⁸. Add the SE1311C field TV allowance after conditioning on the route count. Thus the probability of both audit acceptance and an active miss is below 5.9·10⁻⁸. These uniform bounds survive mixing over drift tables. They do not cover feedback of hidden commands into the drift process.

## NE1323D · NO-GO · Sign-even errors

If the implemented area is sπ/2+δ with a fixed additive offset, one swap gives R=exp(−iδX) for both signs. The mean error norm is 2|sin(δ/2)| for |δ|≤π, linear to first order. The quadratic suppression argument fails in this model. This does not exclude a different compensation sequence.

## OPEN

Test compensation for sign-even offsets or derive a measured control envelope. The path restriction applies to the encoder. The receiver still uses the assumed interacting pointer and its own control model. No hardware, source independence or priority audit is implied by the circuit calculation.
