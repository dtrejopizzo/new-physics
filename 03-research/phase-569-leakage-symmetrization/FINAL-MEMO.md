# CLOSED · State-dependent memory loss with a persistent flag

## Record check

[568-1](../phase-568-heralded-memory-audit/FINAL-MEMO.md) reopens with a matrix generator in place of scalar decay. [Search limits](bibliography/README.md). The unitary averaging and symmetric product methods are treated as background. The tolerances were selected after design. A first 128-cycle budget was reduced to 32 after checking slack.

## LSY1 · NO-GO · A minimum survival eigenvalue is insufficient

Let the alarm effect be F=|0〉〈0| and let the no-jump contraction K on two levels have diagonal 0.9 and off-diagonal 0.1. Its eigenvalues are 1 and 0.8, so K* K ≥ 0.64 I. Yet the input (1,−9)/√82 has nominal alarm probability 1/82 and zero surviving alarm probability. Complete the instrument by a flagged sink with complementary effect I−K* K. Even a positive no-jump matrix with no unitary rotation need not preserve alarm domination. This is a control for the operator implication, not a simulation of the full reader.

## LSY2 · PROVED · Uniform finite-cycle norm estimate

Use the eight-dimensional carry of [SSA2](../phase-566-streaming-spectral-audit/FINAL-MEMO.md). During each of 58 storage intervals let no-jump evolution over a fraction t of that interval be exp(−t G_j/2), with G_j positive, constant within the interval and independent of the transcript. Its jump operator into an absorbing orthogonal sink is an isometry times √G_j in normalized interval time. Assume Σ‖G_j‖≤1 and Σ tr(G_j)/8≤0.45. The carry may be entangled with the electron. Controls are identity on the sink. This model places the protected waits after emitting a bit and before the next carry operation, where the controlled electron delay and bit measurement act on other systems. Other leakage during gates must be priced separately.

Conjugate the generator successively by all 64 products X^a Z^b of binary shifts and signs on three qubits, then in reverse, with equal dwell fractions. Return the toggling frame to identity. Averaging over b erases off-diagonal entries in the computational basis and averaging over a equalizes the diagonal. The mean is tr(G_j)I/8 without a spectral basis calibration.

For R cycles per interval write the ordered product for one cycle as S=Π exp(A_i), where the 128 exponents are negative Hermitian with sum −tr(G_j)I/(16R) and h=Σ‖A_i‖=‖G_j‖/(2R). Insert a common scalar t in every exponent. At t=0 the product and exp(tΣA_i) have equal value and first derivative. Their second derivatives agree because the difference is a sum of ordered pair commutators canceled by reversing the palindrome. At 0≤t≤1 the third derivative norm of each expression is ≤h³ by the multinomial rule and contractivity. Taylor's integral remainder bounds the discrepancy at one by h³/3. Telescope through all cycles, including ideal record isometries and ancillas, without renormalizing. The complete no-jump map differs from the scalar-survival map by at most

    η = Σ ‖G_j‖³/(24R²) ≤ 1/(24R²).

For R=32 the norm error is below 0.000040691 and comparison survival s=exp(−Σ tr(G_j)/8)>0.63. This estimate is dimension independent on spectator systems. If all generators are diagonal in the control basis the conjugates commute and one forward average alone is exact.

## LSY3 · CONDITIONAL · Transfer to the full spectral decision

The sink stores the first jump irreversibly through final readout. After the 58 rounds probe the sink four times nondestructively, declaring erasure on any positive indication. Require each conditional miss probability on the sink to be ≤0.01 even after preceding misses. Require each false indication on code data to have conditional probability ≤0.002 uniformly even conditional on a would-be alarm. Assume these checks are classical read errors on a sector measurement that leaves the code intact. If the device stops functioning after a jump, pad the remaining schedule and give any missed jump an arbitrary result. The unread jump branch contributes at most 10⁻⁸ by the chain rule. False indications remove at most 0.008 of the no-jump alarm mass. No independence between readings is inferred from repeated interrogation.

Use [SCB1–2](../phase-567-streaming-clock-budget/FINAL-MEMO.md) timing and amplitude assumptions for the surviving baseline. Keep the additional 3·10⁻⁷ binary allowance separate from the explicitly modeled loss. For outside population e≥0.00032 the unattenuated alarm probability before that allowance is at least 0.988e. Apply the square root of the alarm effect to the unnormalized maps, purifying the input if needed. The scalar comparison alarm amplitude exceeds 0.014. Thus actual alarm probability is at least

    0.99(0.014−η)²−3·10⁻⁷,

above the floor used by HMA2. On the clean input SCB bounds the unattenuated failure amplitude by 0.00027+0.000102. The clean alarm probability is at most

    (0.000372+η)²+3·10⁻⁷+10⁻⁸ < 5·10⁻⁷.

The [receipt](experiments/symmetry.txt) checks both comparisons. Thus the unchanged HMA2 protocol retains both errors below 0.005 under its remaining assumptions. The proof transfers the population cases directly. It does not claim exact positive operator domination for the approximate product on states arbitrarily close to the alarm kernel.

The implementation requires 237568 toggling intervals per spectral attempt plus four final checks. Finite pulse durations and errors are not covered by the ideal averaging argument. The monitor assumptions are stringent. A flag missed persistently with probability 0.01 on every read has the same marginal miss rate but joint miss probability 0.01. Such a monitor fails the conditional hypothesis. No experimental calibration or control bandwidth verdict follows.

## OPEN

Bound switching time and pulse errors, or replace the fast averaging sequence by a passive encoded carry with loss independent of logical state. Determine when the monitor really has a persistent orthogonal record.
