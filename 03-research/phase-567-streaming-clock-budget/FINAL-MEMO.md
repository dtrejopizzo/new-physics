# CLOSED · Different clocks for spectral and temporal records

## Record check

[566-1 and 566-2](../phase-566-streaming-spectral-audit/FINAL-MEMO.md) reopen with explicit residual controls. [Search limits](bibliography/README.md). Budgets and translation example chosen after design. Priority OPEN. All times use the existing normalized units.

## SCB1 · PROVED · Separate the common clock from bit errors

Keep AAR1 and SSA2 with B=2²¹, N=2⁵⁸. On each spectral shot let intended delays 2π·2^i/B be multiplied by a common 1+c, |c|≤10⁻⁷, with the decoder unchanged. Compare first to this exact rescaled instrument. Its amplitudes are the nominal pointer amplitudes at (1+c)u. The carrier subtraction is assumed to track the actual delay. An error in subtracting carrier 16 must otherwise be charged as a phase error.

For w=2⁻²³ and g=w/800, one has (1−|c|)g−|c|/4096>16B/N. Thus a nominal input with circular error below 16 bins passes, since its displacement from the unscaled frequency is below g. Conversely on −16≤u<B−1 the [check](checks/clockbudget.py) gives (1+|c|)(B−1)+1/4096+16B/N<B. Hence a good accepted outcome cannot wrap by a nonzero period. For decoder energy v in an acceptance cell, |v|≤1/4096 and |u−v|≤(16B/N+|c|/4096)/(1−|c|)<g. The RDA1 shell estimate now gives tail τ≤2(4/16)^16(1+16/15)<(32·10⁻⁶)². Larger energies are handled by absorption alone.

Allow an additive residual delay ≤5·10⁻¹⁰ per bit, a rounded Fourier feedback phase to the nearest of 2²² equally spaced values and other aligned isometry error ≤10⁻⁶ per round. Require energy preservation and no transfer between energy fibers. For |u|≤U, a phase error x costs at most |x| in operator norm by the chord inequality. Feedback rounds the known prefix phase before the binary sign is applied, so both rows share a single input-column rotation. Telescoping controlled isometries gives

    ε(U)=58(π/2²² + 10⁻⁶ + U·5·10⁻¹⁰).

Only U=1/4096 is needed for the nominal source. On the intermediate range U=B, (√τ+ε(B))²<0.012. At u≥B−1 the SSA3 absorption bound already covers arbitrary energy-preserving controls. Full-time domination therefore still bounds outside acceptance by 0.012. No uniform control error on the unbounded half-line was used.

## SCB2 · CONDITIONAL · Storage and lifetime

Use the same terminal range κ∈[31.99,32.01]. Allow electron storage to contribute a random common translation exp(−iuZ) on each spectral shot with rms Z≤10¹² after removal of scheduled latency. It commutes with the energy-diagonal controls. It need not be small in operator norm. Before residual errors the clean time rms norm in the joint translation ensemble is at most

    (1+10⁻⁷) 2πN/B + π/w + 4 + rms Z < 2·10¹²

by the AAR2 derivative argument and Minkowski. The clock window remains [−10¹⁶,10¹⁶]. Combining its tail with reflection and τ gives a clean failure amplitude below 0.00027. This argument is for the anchored clean source. Soundness uses the full-time upper bound for any phase. Translation noise on the direct arm is excluded unless covered by the pilot model.

Budget up to 10⁹ time units per round for preparation, decoding, reset and storage overhead including initial and final operations in aggregate. With padded common completion the sum of worst delays and overhead is below 921902079643. The pointer must persist across this interval. As one sufficient stochastic model let the first destructive memory fault have exponential survival exp(−t/L) and allow arbitrary records on fault. L≥10¹⁹ then costs ≤10⁻⁷ probability by 1−exp(−x)≤x. This is a mean fault waiting time under the specified law, not a universal coherence time or an inferred laboratory T₂. Assume ≤2·10⁻⁷ additional probability discrepancy including loss and timing not otherwise charged. Including faults, the [receipt](experiments/clockbudget.txt) gives

    (0.00027+ε(1/4096))² + 3·10⁻⁷ < 438·10⁻⁹.

The outside flag rate at e≥0.000204 still exceeds 8/40000. Thus under all remaining SSA3 and CSW contracts, including the direct-arm assumptions, both witness errors stay below 0.005. These are sufficient controls, not measured component specifications. No conversion to seconds is justified without a physical energy scale.

## SCB3 · NO-GO · Spectral survival cannot certify launch coherence

Apply the same independent uniform translation Z on [−π·2²⁰,π·2²⁰] to the coherent [SCW2](../phase-559-sector-coherence-window/FINAL-MEMO.md) input on both arms. Its rms is below the spectral allowance, so the spectral clean bound survives. Yet on the ideal unsorted arm an in-window event now has probability at most 1/256. Indeed the click density translates rigidly, has integral at most one and is averaged over an interval of length 2π·2²⁰. Integrating over the direct window of length 2π·4096 gives the ratio by exchanging integrals. This holds regardless of the original packet shape. Markov bounds the probability of reaching the direct 0.071 fraction by less than 0.056. This example violates the intended direct timing assumptions and demonstrates why they cannot be inferred from the spectral audit. It does not refute the conditional soundness bound.

## OPEN

The severe memory fault allowance reflects a near-zero clean flag requirement. Test a fault-detecting erasure protocol that discards or retries flagged hardware failures without letting an energy-dependent failure mechanism select the audited sample.
