# CLOSED · Paid encoder and robustness to limited leakage

## Record check

[Coverage](bibliography/). ST1321E excluded full key access. Replace exact local gates by random unitary implementations and bound a finite classical leak. Thresholds chosen during analysis. DERIVED, priority OPEN.

## EB1322A · PROVED · A local comparison that survives source entanglement

Keep ST1321's source isolation and independent private controls. Restrict each of the 96000 incoming registers to exactly three particles in six modes (D=20). Allow arbitrary entanglement among them. For each science key the ideal averaged encoder Φ measures the sign basis of ST1321A and prepares the corresponding signed phase message or I/D. Thus its unnormalized Choi matrix J (vectorize unitaries with squared norm D) lies between .7 I/D and 1.3 I/D: it is block diagonal in the conjugate measurement basis and each output obeys these bounds.

For each intended unitary U including all private choices let the implemented unitary be U+E on this sector, with irrelevant global phase aligned. Assume independent local errors conditional on the commands, ‖E‖≤η=.0005 and ‖mean(E|command)‖≤b=.000001 in operator norm. Fixed unknown device parameters may be conditioned on if the bounds hold uniformly and coins remain private. The implemented channel at fixed key averaged over private controls Ψ obeys

J(Ψ) ≤ (1+ε)J(Φ),   ε=.00022.

Indeed the quadratic error matrix has norm ≤Dη². Each cross term involves only the conditional mean. Testing on unit vectors and applying scalar Cauchy–Schwarz gives norm ≤√(1.3/D)√D b. The sum Dη²+2√1.3 b is below ε·.7/D. Alternatively deterministic error ≤.000003 meets the same comparison by using that value for both bounds. Centered generator noise is not automatically centered unitary error.

A positive Choi difference is a completely positive difference by decomposing it into vectorized Kraus outer products. Telescoping tensor products therefore gives positive output domination by (1+ε)^m on every joint source for m science slots, including with untouched audit systems. This argument requires no trace distance bound on the entire input sequence.

## EB1322B · PROVED · Passive null with leakage

Take 88000 science positions and 8000 hidden audit positions selected uniformly. The passive receiver may pool all science registers, but receives no audit quantum system. For any fixed receiver strategy without key access, apply A at fixed key vector, then average independent keys. The event mean score ≥.075 has probability at most

exp{−88000[(.075−.0375)²/2−ε]}

by ST1321B, even with an arbitrary reduced science source. Use ℓ¹ report norm at most one. This unconditional statement also bounds the joint event of passing the audit and exceeding threshold.

Allow an additional classical index with at most 2²⁰ possible values over the entire run. It may depend on private commands and keys. It selects among passive strategies without modifying the preparation, supplying quantum systems or creating another feedback channel. For each index, dropping the requirement that this was the actual index can only increase the corresponding joint event probability, evaluated for the fixed strategy. Summing over strategies costs at most 2²⁰. Hence the false positive probability is below 10⁻¹². This is a support-size bound, not a mutual information assumption. Arbitrary independent receiver randomness is free.

## EB1322C · CONDITIONAL · A joint audit and miss bound without classicalizing erroneous inputs

Assume independent comparison devices first, with the ST1321D receiver, uniform SE1311B gain errors and fresh local randomization. The active receiver ignores any leak. Let X=|A〉〈B|+|B〉〈A| on the source. The ideal audit mean is tr Xρ. Permit total operator norm error ≤.005 in the compiled audit unitary, with ideal counts. Its mean changes by at most .01 since the signed count score is a contraction. The ideal-encoder science mean differs from .15 tr Xρ by at most .0015 from the signed gain bound. Replacing its encoder changes the mean by at most 2η=.001. These inequalities hold for every local density, hence in operator order for the score observables. They do not assume the imperfect sign filter destroys entanglement.

First choose the audit routes independently with probability p=1/12. Use independent slots with the same local comparison laws as in the fixed schedule (define these also for other route counts). For each slot define Y=.15 times audit score divided by p on an audit, and minus science score divided by 1−p otherwise. Then |Y|≤1.8 and its expectation on every input is at most .004. For t≥0 the local exponential-moment operator is therefore bounded above by exp(.004t+1.8²t²/2)I: apply the scalar centered log moment inequality to every vector state. Independent local instruments give a tensor product of these positive operators before evaluation on the correlated input. Thus the sum obeys the same upper tail bound as in the independent scalar argument.

Condition on exactly 8000 audits. This is a binomial mode by the ratio of successive masses and has probability at least 1/96001. The resulting subset is uniform. Acceptance at .85 and science mean below .075 imply mean Y≥.0525. Therefore the fresh joint probability is at most

96001 exp(−96000·.0485²/(2·1.8²)) < 10⁻⁹.

Transfer only after conditioning. SE1311C's field comparison holds for arbitrary joint injected states by unitary telescoping and purification. The independent OU path comparison uses device noise independent of the encoder and source. With at most 88000 uses and no shorter gaps, add 49·10⁻⁹. The resulting joint probability is below 5·10⁻⁸. This is not a conditional miss bound or a lower bound on acceptance.

## EB1322D · CONDITIONAL · Control schedule

Assume arbitrary simultaneous Hermitian one-body control on six source modes, in a rotating frame, independent of the receiver. Compile sign filtering, permutation and phase coding for each realized command into one U(6) matrix. On audits compile the corresponding filter and swap-basis mixer instead. Both are passive. A Hermitian logarithm has one-body norm at most π and three-particle lift norm at most 3π by diagonalization. A unit-area sine-squared pulse of duration .0016 T₀ therefore has peak norm ≤6π/(.0016 T₀) and slope ≤6π²/(.0016 T₀)². These fit the inherited caps 12000/T₀ and 10⁸/T₀² for the nominal pulse. Require actual controls within the caps too. Charge an additional .006 T₀ per slot for private command delivery, routing and audit detection. Assuming those tasks fit, even charging every slot both ports gives

96000(1+.0016+.006+2·.0135+.00347+.0034) < 100000

in T₀ units. Audit slots can idle during port time. The unit cost assumes source commitment and preparation as before. The [check](checks/local.py) verifies arithmetic only. No measured slew, leakage, source or reset specifications are available.

## EB1322E · NO-GO · Average leakage alone

With probability 10⁻⁵ reveal all 88000 independent keys, otherwise send an erasure. This gives less than 4.4 bits by independence of the erasure flag. On revelation, predicting the first phase exactly succeeds with probability one. With an ideal all-plus source the audit always passes. Thus even a 20-bit mutual information cap alone does not imply B's error guarantee.

## OPEN

Replace the idealized simultaneous source controls by a restricted coupling graph and assess correlated control errors or analog leakage. The pulse certificate is conditional and leaves device validation open.
