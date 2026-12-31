# CLOSED · Independent monitoring and covariant storage

## Record check

[Coverage](bibliography/). PC1291B required pointwise distortion bounds. Replace those by a separately tested mean under a repeatable memoryless actuator law. Constants selected during analysis. All results DERIVED, without device data.

## MS1292A · PROVED · An independent monitor for all charge differences

Use DC1290A with L=3. Each pulse draws a fresh uniform angle t on the 13 roots, and realizes t+e modulo 2π. Errors may depend arbitrarily on the local command. Assume independent draws from the same conditional law across slots and monitor runs, no joint residual, no coupling to the analyzer or trial type, and a scalar charge rotation. Use a separate one-electron interferometer with one arm acquiring exactly that same phase and a neutral reference arm, prepared equally and recombined against a trusted nominal phase t. The orthogonal output has probability p=E sin²(e/2) by the squared difference of the two amplitudes. This requires independent phase standards and calibrated ports. It cannot certify its own reference.

For m successive pulses use the PC1291B score. The multiplier per pulse for d≠6 has magnitude at most 2|d|√p by subtracting the ideal term, telescoping exp(ide)−1 and Cauchy–Schwarz. At d=6 its real part is at least 1−72p by the same chord inequality squared. For p≤11/10000 and m=10 the total unwanted contribution is bounded by

b=2 Σ_{d=−6}^5 (|d|/15)^10 < .0003

since 2√p≤1/15. This includes rare large phase jumps and arbitrary leakage on the register. For the stronger design point p≤1/50000 the retained magnitude is at least (1−72/50000)^10.

## MS1292B · PROVED · Which part of storage matters

Allow fixed trace-preserving completely positive storage maps between pulses, independent of commands and source choice. Require covariance under conjugation by exp(itQ) for all real t. Moving rotations through the maps reduces the experiment to the same phase sequence followed by a composite storage channel and the analyzer. Pulling the observable back preserves the Hermitian contraction bounds since the adjoint is positive and unital. Thus A still controls every unwanted harmonic. Moreover |B⟩⟨A| spans the entire charge-difference-six operator space. Covariance maps it to a scalar multiple λ of itself. Positivity on the two input levels gives |λ|≤1: the two-by-two principal minor of the block matrix of channel images of matrix units is positive by complete positivity, and the corresponding diagonal probabilities are ≤1. The scalars multiply through the sequence. The extreme gain magnitude becomes |g| times the product of their magnitudes times the actuator retention.

For a collective dephasing generator −γ[Q,[Q,ρ]]/2, γ≥0, the factor is exp(−18γT_store) by direct action on that matrix unit. The same formula holds during commuting control. Taking 18γT_store≤.03 ensures retention ≥.97 by the exponential tangent. With |g|≥.999 and p≤1/50000, effective magnitude exceeds .95. If each reset slot takes T_slot from PC1291D, the ten-slot design with no other delays requires γT_slot≤1/6000 for this sufficient condition. Under this noise law and p≤1/50000 a sufficient gain test for any m with bare response .999 is

m (18γT_slot − log(1−72/50000)) ≤ log(.999/.95).

Thus increasing m suppresses aliasing but can exhaust memory. For complete charge dephasing the output is independent of the extreme coherence, even with perfect commands.

## MS1292C · PROVED · End-to-end trial accounting

First issue 10000 independent one-pulse monitor trials, proceeding only on at most two dark events. At p≥11/10000 the pass probability is below .002 by the exact binomial tail and monotone uniform coupling. At p≤1/50000 rejection is below .00134 by counting failed triples. These are repeated-experiment statements.

Use two blocks each with 9000 probe pilots and 36000 privately interleaved inputs as in DC1290B, science probability 1/5 and probe coherence 1/4. Use ten commands on every nonmonitor run. Total 100000 runs including 910000 pulse slots across both apparatuses. This counts one preparation per run and assumes independent monitor hardware already characterized.

Let S,C be the science and probe averages of DC1290B on n=72000 interleaved runs. Write b₀=.0003. Conditional on any passing monitor history under the good law, the conditional drift of each residual increment S−zC has modulus ≤5b₀ by A. Its real and imaginary projections have range length at most 20. By the conditional exponential bound of DC1290B, the disk |S−zC|≤.199+5b₀ covers the true coherence except with probability ≤4 exp(−n·.14²/200), since √2·.14<.199. On monitor rejection report no inference. The unconditional chance of issuing a wrong disk is below .006 including the bad-law pass bound. Reject the convex Gaussian null when |S|>.5|C|+.199+5b₀ using DC1290C. This inherits the same false rejection guarantee. Predictable analyzer changes do not require stationary gain for this statement.

For power assume |z|=1 and effective gain constant within each block with magnitude ≥.95, allowing arbitrary block phases. Each scaled pilot has projection range length 16 and bias ≤4b₀. The probability of missing either π/8 cone in two blocks is at most 4 exp(−9000(.95·.38−4b₀)²/128) by the two boundary normals per cone, since sin(π/8)>.38. On good pilots Re C≥.95·.92−4b₀−.14>.732 except for a further exp(−n·.14²/200), since cos(π/8)>.92. Bound the centered residual norm by .155 using eight directions at spacing π/4 with failure ≤8 exp(−n·.155²·.85/200), since cos²(π/8)>.85. All deviations are from predictable means, without conditioning on future pilot success. The constants follow from the half-angle identities and 1.414<√2<1.415. As .732/2>.199+.155+10b₀ the test rejects. Including the chance of stopping at the monitor when p≤1/50000, the total miss probability is below .01 by [rational checks](checks/local.py). The power point uses the matched profile of FC1287C as one possible bare gain, conditional on separate storage and control assumptions.

## MS1292D · PROVED · Why single-pulse metrology is insufficient with memory

With probability α per sequence triple every angle in the sequence and otherwise apply every angle exactly. One-pulse monitors have p=α/2 by root averaging, exactly as for fresh tripling flags at each pulse. On the lower-order Slater example of PC1291A the scored science mean is α for common flags and α^m for independent flags. Indeed only the positive frequency term with every slot tripled survives the uniform sums. The negative frequency term never survives. Thus no bound of order p^(m/2) for m>2 follows from single-pulse statistics alone. At α=.002 the actual bias exceeds b₀ despite p below the threshold. This refutes the alias bound outside its assumptions, without asserting a false rejection at that point.

## OPEN

Test memory with sequence-level controls and account for their cost. The present test has no spare runs and assumes monitor-to-register transfer. Storage need not be Gaussian for coverage, but the result is not a demonstration of interaction-generated coherence or a comparison against all signal-subspace receivers.
