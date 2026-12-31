# CLOSED · Collective clock and the price of immediate readout

## Record check

[667-1](../phase-667-streaming-matchings/FINAL-MEMO.md) reopens under coherent storage or a growing alphabet. Use the [666](../phase-666-growing-aperture/FINAL-MEMO.md) positive-band model. [Search limits](bibliography/README.md). The nested tail estimator and deferred counters were chosen during analysis. [Checks](checks/clock.py), [receipt](experiments/clock.txt) test phase selection and finite scheduling, not a hardware implementation.

## CLC1 · PROVED · Collective lower bound

Fix M>π/2 and the GAP1 squared HS loss on the original density. Charge total dimensionless time Z, with disjoint centered windows of cost at least twice their half-width and a fixed positive minimum trial cost. Each half-width is chosen classically before that copy, possibly by an instrument on the entire accumulated memory. Allow arbitrary retained quantum information, unlimited outcomes and a final joint measurement. For independent preparations the worst risk is at least order Z^(−1/2).

Use the smooth orthogonal late modes of STM5 with d=ceil(Z^(1/4)). In detail, take smooth normalized u strictly inside the band with derivative norm below M. On a disjoint remaining interval normalize a smooth bump by the square root of p times its squared periodization at period p, taking p small enough for the denominator to be positive everywhere. The resulting f has squared periodization 1/p. Thus v_j=f exp(2πi(d+j)ω/p), j=1,...,d are orthonormal by period integration. Every normalized combination has derivative norm ≤C d by orthogonality for the exponential derivative and Cauchy–Schwarz for the f' part. Inside any centered half-window shorter than πd/p, each packet is O_m(d^(−m)) pointwise for every m by repeated integration by parts. The same all-orders L² bound holds uniformly for unit combinations after absorbing two square-root dimension factors.

For independent fair signs ε_j take pure vectors

    ψ_ε = √(1−t²) u + h Σ ε_j v_j,     t=c/d,    h=t/√d.

Choose fixed c sufficiently small for the derivative budget. In every short trial replace the local input by that of the all-plus vector. The trace distance cost is O_m(d^(−m)) uniformly: projected vectors differ by this much, outer products differ in trace norm by at most twice the vector difference, and the vacuum probability change is bounded by that trace norm. Over O(Z) trials the total cost is o(1). Indeed the protocol with a classical branch register acts by channels conditional on branch; changing one fresh input changes joint trace distance by at most the worst branch error, as tensoring with a normalized memory preserves the norm. Subsequent channels contract distance by pulling effects back to effects. This hybrid argument does not assume classical memory.

The modified protocol can be simulated with at most L=floor(pZ/(2πd)) whole-line copies: draw one for each long window, locally restrict it, and generate the fixed short inputs for free. Unused copies may be discarded. Neighboring signs therefore have output distance at most

    √(1−(1−2h²)^(2L)) + o(1) ≤ 2h√L + o(1).

Here the pure product overlap gives the first expression by diagonalizing the difference in its two-dimensional span. Since Z≤d⁴ choose c so the distance stays below 1/2 for large Z. Each sign averaged over the remaining signs then has error at least 1/4 by equal-prior testing. Reading the signs of the real estimated entries between u and v_j costs at least (1−t²)h² per error. Summation gives the claimed lower bound. The time choices must be classical, not superpositions of windows.

## CLC2 · PROVED · Resolved single-copy upper bound without a logarithm

Take D=2^L (here L is a dyadic index), N=D³ live copies and half-width D. Use STM1's taper q, band projection P and τ=PqρqP. Let R_r project onto sine indices ≥r. Then

    Tr(R_r τ) ≤ 2 Tr(R_r ρ)+2 Tr((I−q)²ρ) ≤ 2L₀/r²+8M²/D²,

by splitting q into identity plus error on each orbital, with L₀=4M²/π². This small tail probability will control variance. Using a single unrestricted random basis would lose this saving.

For each dyadic r≤√D put s=2D/r and target rows r through 2r−1 against columns r through s−1. Use the upper triangle and reflect. This covers every pair of indices with product ≤D. On the span of indices r through s−1, pad to dimension s with zeros. Draw independent uniform fourth roots ξ_j and measure in the basis with columns

    b_{jℓ}=ξ_j H_{jℓ}/√s,

where H is the unnormalized Walsh matrix (tensor powers of the two by two sign matrix with rows ++ and +−). Equivalently use the compressed effects on the unpadded span. On the received state use effects qP|b_ℓ⟩⟨b_ℓ|Pq, compressed to the aperture, zero on vacuum. Their sum is ≤I. Include a null outcome for the complement.

For i distinct from j report ξ_i conjugate(ξ_j) H_{iℓ} H_{jℓ} on outcome ℓ, zero on null. Multiplying by the probability ⟨b_ℓ,τ b_ℓ⟩ and averaging phases leaves only the term τ_ij/s because the phase exponents must vanish modulo four. Summing over ℓ recovers τ_ij. Second moment is at most Tr(R_r τ). For diagonal entries use separate visits measuring the unrotated tail indices with their indicator scores and the same variance bound.

Allocate n=floor(N/(4r)) visits to each of the two settings per r, fitting N by geometric summation. Since n≥N/(8r) and rs=2D, total reflected squared estimation error around the retained τ entries is bounded by

    2 Σ_r rs (2L₀+8M²)/(r² n) = O_M(D/N).

The omitted squared mass is ≤L₀²/D² by positivity as in GAP2. Taper bias is ≤16M²/D² in squared HS norm. Project onto positive matrices of trace at most one on the first 2D indices and spread missing mass uniformly on D² unused modes. Projection contracts distance to the corresponding compression and the added squared norm is at most D^(−2). Thus risk is O_M(D^(−2)). With per-copy duration O(D), choose the largest dyadic D fitting a constant times D⁴ within Z. Together with CLC1 this proves order Z^(−1/2). The resolved alphabet is at most 2D+1.

## CLC3 · CONDITIONAL · Streaming and binary implementations

For resolved capture use STM1 with rows √η q conjugate(b_ℓ(t)), interpreting the padded columns as band packets. Their synthesis map is a contraction, hence the Gramian and both Bessel bounds used in STM1 remain valid. Diagonal settings use sine packets directly. Read which level is occupied, including no capture, with ideal resolved occupation measurements and divide nonnull scores by fixed known η. Variance increases by a factor 1/η. This costs O(D) levels and parallel couplings at uniformly bounded total coupling norm and slew, with ideal empty sinks and O(D) read/reset duration allowed. No unknown dark-count correction is asserted.

For an ideal coherent receiver with one classical output bit per trial, keep all settings and independent phases as pre-shared classical randomness. Dilate each POVM coherently by the isometry ψ ↦ Σ_ℓ |ℓ⟩√E_ℓ ψ (including null). Add the signed integer real and imaginary scores to persistent counters controlled by ℓ, then discard the registers other than the counters. Tracing the orthogonal label makes this exactly the random sum law, including correlations among entries. For efficiency correction perform division only after final decoding. Use zero output bits in the sense of a fixed dummy symbol on each acquisition. There are at most Σ_r rs=O(D log D) target entries. Each component fits ceil(log₂(2N+1)) bits, hence O(D log² D) persistent qubits suffice. Serialize the final computational-basis counts one bit at a time, charging even one extra full window per bit, still o(D⁴). Equivalent padding trials consume independent unused copies. Simultaneous random settings require a shared seed tape independent of the state.

This is an abstract channel implementation with free internal computation or parallel updates within O(D) per trial. Even explicitly updating the matching tail table requires parallelism. No gate-level time claim follows. The stored counters can remain diagonal. Thus the improvement over STM5 at fixed external bit rate uses a larger internal record than an immediate binary instrument with only its public past. No uniquely quantum advantage follows. A classical processor allowed private access to the same resolved outcomes can implement exactly this compression.

## OPEN

Determine the necessary internal memory under strict binary streaming, including the cost of writing to it. CLC1 permits arbitrary coherent storage but does not lower bound the memory needed to reach its exponent. The rate is asymptotic, not a finite-shot hardware separation or an independent priority verdict.
