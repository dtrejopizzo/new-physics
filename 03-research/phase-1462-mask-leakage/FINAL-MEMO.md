# CLOSED · A private-angle tolerance and a one-bit counterexample
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1461-3](../phase-1461-private-loading/FINAL-MEMO.md) for the two-electron occupied-line disk test. Preserve all tested ports, loss, memory and audit conditions there. The estimates below are sufficient model tolerances, not an audit of the encoder.

## ML1462A · PROVED · Tilt cancellation before the channel
Use the [1459](../phase-1459-exchange-test/FINAL-MEMO.md) preparation with the first angle φ uniform over π/4+jπ/2 for j=0,...,3. In the equatorial branch the second angle is φ+θ with E exp(iθ)=z. Each intended orbital has actual amplitudes cos((π/2+δ)/2) and exp(iα) sin((π/2+δ)/2) in the local pair, α the commanded azimuth plus an offset. Independently randomize δ to ±δ by exchanging output paths and reflecting the commanded azimuth in the exchanged case, up to global phase. This model requires that the splitter precede a separately programmable phase shifter, so the actual offset after exchange is unchanged. Tilt magnitudes and offsets are fixed before the fresh coins and labels but may depend on past history. Preserve the exact double-word permutations, dephasing and complementary columns of the passive encoder.

Averaging each exchange gives diagonal 1/2 and off-diagonal modulus cos(δ)/2 for |δ|≤0.10. Averaging φ kills all nonconstant harmonics of order at most two. Thus the good two-electron state is exactly the original disk state with z replaced by v exp(iΔ)z where v=cos δ₁ cos δ₂ and Δ is second minus first phase offset. The averaged one-body matrix remains I/2. Consequently the [1461 A](../phase-1461-private-loading/FINAL-MEMO.md) projector argument applies also to split and wrong-number loads with this substituted disk. The split factor is −1/2. For |Δ|≤0.15 the aligned good slope retains at least (1−0.10²/2)²(1−0.15²/2) of its ideal value. The orthogonal slope integrates to zero in the aligned correlation by disk symmetry. The passive ceiling holds for every rotated direction.

## ML1462B · CONDITIONAL · A joint tolerance with paid audits
Permit a classical message before readout. Given any history, load word and disclosed axis, require a common reference message law independent of the fresh disk point and private coins. Conditional on those variables the true message law has density 1+e relative to the reference, |e|≤γ=0.015. Require purely classical sampling with no further side system or backaction on the source or bath. This condition controls the full preparation randomness, not just the coordinate. For a balanced binary reference the conditional probability of either symbol must lie between 0.4925 and 0.5075. This is not a claim about arbitrary information leakage of 1.5 percent.

First use perfect emission and work under the reference law. The passive receiver may choose a different measurement for every message. With t the requested disk coordinate and y any clipped report, let r²=E_ref y². Under each reference message the posterior mean has second moment at most η²/(6·16) by A and 1461 B, with η=4/5. Thus

    E_true ty ≤ (μ+γ/2)r,   μ=0.0817,
    E_true y² ≥ (1−γ)r²,   E_true W² ≤ (1+γ)(21/16)r².

Indeed μ² exceeds the posterior bound, the perturbation uses Cauchy with E_ref t²=1/4, and W=2ty−y² uses the [1459 C](../phase-1459-exchange-test/FINAL-MEMO.md) conditional second moment. The common reference need not be the actual marginal. Bounding the quadratic in r and restoring the occupied bath gives, for u=0.12, c=5u²/9,

    log E exp(uW) ≤ B = u²(μ+γ/2)²/[u(1−γ)−c(1+γ)21/16] + 1.1u·6/22000.

The bath correction holds even conditional on the private pure Slater draw by 1461 B for two particles. For other particle numbers use the actual bath throughout: the reference law is label blind there, so no replacement error is needed.

Keep the 100000 attempts, audit coin 0.1, at most 50 audited defects, at least 88000 tests, four sign lists and threshold 0.010. The passive false acceptance bound is 4 exp[−88000(0.010u−B)] < 0.0007. This requires no defect-rate hypothesis. The interactive receiver ignores the message. In the 1461 C power calculation replace D by D times the aligned factor in A, leaving V and the defect bound unchanged. With conditional loading defect probability at most 0.0025 the score miss and three audit tails together give false rejection below 0.00015. See [exact checks](checks/local.py) and [receipt](experiments/local.txt). Detector errors beyond the stated models are not covered.

## ML1462C · NO-GO · Marginal independence does not validate isolation
Use perfect good loads of the intended first plane, ideal angles, and leak b=sign(cos φ) on equatorial draws, a fresh fair bit on double draws. This message is fair for every z, and even independent of the branch. Yet E[exp(iφ)|b]=b/√2. The passive receiver measures only the second pair in the disclosed X or Y basis, multiplying its single-click sign by b and reporting zero on zero or two clicks. Choose the Y orientation to read the imaginary part. Denote this signed variable by S.

For perfect emission followed by capture, E[S|z]=Lt with L=(2/3)η/√2. The second pair has one electron with probability 2/3 and two with probability 1/6. A surviving single from the filled pair has zero mean. Thus E[S²|z]=M=(2/3)η+η(1−η)/3. For y=aS/4 with a=0.64 the mean W is (2aL−a²M)/16, above the frozen threshold. Its second moment is at most (a²/16+a⁴/256)M by the nonpositive cubic contribution. As in B the actual occupied line costs at most 1.1u·6/22000 in the negative exponential bound. Applying the 1461 stopping estimate and the low-count tail, this passive strategy passes with probability above 1−10^−8. No audited word is defective. This establishes failure of any validation based solely on marginal independence of the bit and occupation audits. It does not contradict B because conditional on φ the bit is deterministic.

Next determine which side-channel restrictions are verifiable by intervention and which must remain physical isolation assumptions. All gates OPEN.
