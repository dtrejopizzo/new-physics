# CLOSED · Homogeneous loading and a classical phase correction

## Record check

[900](../phase-900-single-chain-clock/FINAL-MEMO.md) SCCL4 rules out fast homogeneous reproduction of a particular spin instrument on worst-case inputs. Here abandon that instrument. Keep the same chain, mixed tokens from [896](../phase-896-mixed-token-clock/FINAL-MEMO.md) MTCL1, and [897](../phase-897-slew-limited-clock-gates/FINAL-MEMO.md) noise. [Search](bibliography/), [check](checks/learn.py), [receipt](experiments/learn.txt). Estimator margins selected after design.

## HCLK1 · PROVED · One loading profile

Start the SCCL1 chain at x=0. Keep its 3000 loading attempts with uniform reports, 1800 required tokens and uniform fallback on shortage. Each token in the charge basis t=0,1 has diagonals 1/2 and real off-diagonals r/2 with r>0.66. On each successful loading step use the same flagged transfer

    |x,t〉 → |x+t〉 sum_{b=0}^3 exp(−itα_b)|b〉/2,    α_b=πb/2.

Here i denotes the imaginary unit in the exponent. The outgoing pointer is neutral. Fourier orthogonality and the shift make this an isometry commuting with charge. Use it everywhere both shifts fit, zero on excluded inputs. The occupied interval [0,k] after k ideal tokens never reaches the boundary. The coupling range is one and each column has four links. Use SLCG1's single pulse in time T. Abort to uniform reports on transfer failure. Measure b without observing x. Retain the integer sums of cos α_b and sin α_b, each in [−1800,1800], so 12 bits each suffice apart from the availability count. No spin label or position-dependent pulse is used.

For a memory matrix ρ define its nonnegative Fourier density w(φ)=sum ρ_xy exp(i(x−y)φ) relative to normalized Haar measure. This is the quadratic form on the vector with entries exp(−ixφ). A shift by t on the ket multiplies its Fourier amplitude by exp(itφ). Thus for the unnormalized posterior, outcome b multiplies w by

    p_b(φ) = [1+r cos(φ−α_b)]/4.

Initially w=1. Iteration and integration prove the exact classical representation for this record: draw a uniform auxiliary φ and then independent b with probabilities p_b(φ). It describes the angle statistics, with no assumption that a microscopic classical phase existed.

For the unguarded reader extend the chain mathematically to the integers. The four-site shifts of SCCL2 multiply the ket by exp(4i(j−d)φ). Hence conditioned on the auxiliary angle the effective rail phase is θ+4φ. Haar averaging θ in the four-pointer formula gives first moment 3/4 relative to that phase on an available shot (the wraparound term has frequency four and integrates out). Averaging over earlier reports preserves w since the shifts are mixed with their own adjoints. Use the correction α_read−4 arg Z where Z is the empirical mean of exp(iα_b), with arbitrary argument at zero. The unguarded available mean cosine is exactly (3/4) E cos(4(arg Z−φ)).

## HCLK2 · PROVED · Finite estimation bound

Condition on φ and set R+iY=Z exp(−iφ), n=1800. Each rotated summand has real mean r/2≥0.33 and zero imaginary mean. Its second complex moment vanishes by the four-point Fourier sum. Therefore E Y²=1/(2n), Var R≤1/(2n), and E Y⁴≤3/(4n²) by expansion using the single imaginary fourth moment ≤1/2. The bounded-variable exponential argument of [893](../phase-893-causal-clock-harvest/FINAL-MEMO.md) gives Pr(R<0.23)≤exp(−9).

On the complementary event, 1−cos(4(arg Z−φ))≤8Y²/R² by the double-angle identity. By the derivative bound for inverse square, 1/R²≤1/0.33²+2(0.33−R)₊/0.23³. Cauchy–Schwarz and the preceding fourth moment now bound the expected deficit by

    D = 2 exp(−9) + 8 [1/(2n·0.33²) + 2√(3/8)/(0.23³ n^(3/2))] < 0.032.

This does not require estimating r. The two counters need only support a final classical correction, not an adaptive quantum operation.

## HCLK3 · PROVED · Finite chain and discarded-record control

For a fixed loading record, guard survival in the Haar-averaged reader multiplies each fourth off-diagonal entry by its own simultaneous endpoint survival probability. This follows by expanding the averaged updates as equal translations and killing entries with either endpoint outside the guard. By SCCL2 the failure probability per initial edge is below 0.001. Entries can now be complex, but sum_x |ρ_(x,x+4)|≤1 by positivity and Cauchy–Schwarz. The corrected fourth moment therefore loses at most 0.001, without assuming positivity of each entry. Including shortage, the ideal mean is at least

    L = 0.97·0.999·(1−D−0.001)·0.8·0.899·0.75.

If the loading record is erased before any feedback, summing b cancels all token off-diagonals and preserves a diagonal initial memory. The guard and Haar-averaged read updates keep it diagonal. The specified fresh-phase reader then has zero first cosine even with the known availability schedule. This control concerns the ideal unconditioned reader, not arbitrary receivers extracting additional kinetic coherence.

## HCLK4 · CONDITIONAL · Noisy budget

The marginal loading charge distribution averaged over pointer histories after k successes is Bin(k,1/2) in site units by the discarded-record calculation. The fourth-moment proof of SCCL3 applies to the joint classical and quantum state, centering globally at k/8 after subtracting the constant offset. During addition the conserved charge has this same law including the new bit and differs from the memory by at most 1/4. Thus the loading cost coefficients remain 211 during gates and 196 during waits. Storing classical counters cannot increase the trace norm perturbation. In SLCG3 the conditional correction is a unit scalar for each classical history, so the signed charge-difference bound still holds. Assume error-free classical counters and correction, memory-only diffusion, trigger and all idle times ≤T per attempt and T₂≥8·10^7 T. The score is bounded below by

    L − [1800·211+3000·196+17·97001/2]/(8·10^7) > 0.482.

This is a mean over all 100000 attempts. The reference comes from synchronized input packets. The hidden-angle representation neither supplies an external clock nor certifies independent errors. The [892](../phase-892-shared-clock-correlation/FINAL-MEMO.md) covariance obstruction still applies.

## OPEN

The single bulk profile replaces only the loading profiles. Coherent shared pointers, global guard flags, the energy shifts of the reader and preparation timing still need local physical implementation. Test shorter lifetime budgets and systematic phase drift. No priority or hardware claim. All gates OPEN.
