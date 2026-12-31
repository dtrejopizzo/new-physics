# CLOSED · What has to arrive before measurement?

## Record check

Reopen [1191-2](../phase-1191-full-source-memory-gap/FINAL-MEMO.md). Use the [1185](../phase-1185-late-weyl-record/FINAL-MEMO.md) balanced coherence disk. Commuting Pauli partitions and classical error correction are background. The [search](bibliography/) is incomplete. See the [check](checks/link.py) and [receipt](experiments/link.txt). The 68 percent comparison was selected after evaluating the bounds.

## LBB1192A · PROVED · Two exact central trace laws

Let D=2^n≥2, M=D²−1 and U uniform among M nonidentity Hermitian tensor Paulis. Before the last quantum measurement a sender knowing U may deliver one of L symbols, without any other hint. The full label becomes available for classical inference afterwards. Optimize the symbol map and the measurement. At x=0 with both particles present, the maximal classical Fisher trace is

    local Alice-first, Bob stored: min(1,L/(D+1)),
    unrestricted joint receiver: min(1,LD/M).

In the local class Alice measures independently of U and can send her full result to Bob. There are arbitrary local ancillas but no shared entanglement. The symbol channel depends on U and shared randomness independent of the source. The joint receiver can retain both particles until the symbol. These laws concern a single-copy ideal readout, with no collective memory. Known phase and frame conventions are allowed.

For the local bound refine each Alice effect and each conditional Bob effect into rank-one terms. At zero the state is maximally mixed so the center weights for any fixed strategy are independent of U. For unit directions (h,t) on Alice and y on Bob the score length squared is 4|ht|² |⟨y,Uy⟩|² by the disk likelihood. The sum over U is at most D−1 because expanding the pure projector in the orthogonal Pauli basis gives sum D including identity. Thus the sum of trace contributions over labels for any one strategy is ≤D−1. With channel probabilities W(l|U) the sum over l is at most L(D−1), since each weight is ≤1. Divide by M and use the per-label unit cap. Continuous POVMs use rank-one densities against trace measures. For the joint class the identical argument uses the sum cap D of 1185 at m=1: all quantum operations for each fixed symbol collapse into one common POVM. Conditioning on shared random seeds does not increase either bound.

For local attainment partition the labels into D+1 commuting classes of D−1. Here is a construction. In the splitting field of X^D−X over the binary field its D roots are distinct by the derivative and form a field by Frobenius and inversion. The field trace Tr(z)=Σ_{i=0}^{n−1} z^(2^i) is binary by squaring and nonzero as a function since its polynomial has degree less than D. Thus Tr(ab) is nondegenerate. Use binary coordinates for shifts and dual coordinates for phases, so two labels (a,b),(c,d) commute exactly when Tr(ad+bc)=0 by the shift-sign relation. The lines b=ta and the vertical line a=0, with origin deleted, partition the labels and commute internally. Alice measures an equatorial quadrature. Bob measures a simultaneous eigenbasis of the announced class. On any label of that class the resolved eigenvalue gives unit score length. Select as many classes as available symbols and assign leftover labels arbitrarily. This reaches the cap. For the joint case use the D shifts of 1185 with singleton cosets: the basis (|0,j⟩±|1,j+z⟩)/√2 resolves every Pauli of shift z with unit score length. Each nonzero shift covers D labels, the zero shift D−1. Choose nonzero shifts first. In either case a fair recorded quadrature rotation yields isotropy.

For D=16 full trace thus requires exactly 17 local choices (five fixed-length noiseless bits) or 16 joint choices (four bits). These are deadline alphabet costs, not total communication. If a single assigned symbol must identify the right basis even with no later label, the proof does not give the same inference guarantee.

## LBB1192B · CONDITIONAL · A finite noisy schedule

Retain the D=16, K=18 concentrated source, thermal background, control assumptions and drift estimator of 1191. Grant the classical and dimension-four comparators the same complete-source advantages as 1191, including up to 0.01 bit of advance leakage before commitment and perfect labels afterwards. The stored arm ignores any advance hints. It uses the following explicit channels with independent bit flips of probability 0.01, independent across slots and of quantum noise. No extra side information reaches the comparator before commitment.

* Use the first three T intervals of 1189 for capture, stationary mixing and Alice rotation. Commit the comparator at the end of this third interval. Then transmit the class in nine binary uses within T, allowing one further T for propagation, decoding and selecting a precomputed basis. Rotate Bob in the sixth interval and reset in the seventh. Thus the timely line needs 9/T bit uses per second and the stated latency assumption. The simultaneous eigenbasis is implemented with the same principal-logarithm pulse caps as 1188.
* Encode indices 0 through 16 by five data bits and four parity bits. The latter are the XOR of the selected four-bit columns 3,5,6,7,9. Together with the four unit parity columns all columns are distinct and nonzero, giving minimum distance at least three. Decode only within distance one of a used word. On rejection make a dummy measurement and mark invalid. A later correct label lets us discard wrong-class decodings as well. The probability of using the correct basis is exactly the probability of zero or one flip, independent of class, and at least 1−36/10000 by a pair union bound.
* Only after Bob's readout, send the eight-bit full label on a separate line repeating each bit 17 times. Use majority decoding. At 20/T bit uses per second the 136 uses fit in a seven-T pipeline period, with a final drain and no further quantum storage. No knowledge of later labels is available when selecting bases. The chance of any offline error is ≤N·8·binom(17,9)·0.01^9 by a union bound over nine flipped positions. Couple to correct offline labels and charge four times this probability in raw projected squared risk. This explicitly pays bandwidth for the suffix, although energy, synchronization and buffering are assumed.

For the ideal offline decoder the retained measurement coarse-grained by the eigenvalue of U is exactly its spectral measurement. This holds even for the distorted accepted state, since summing common eigenprojectors gives the spectral projectors. Hence [1190](../phase-1190-capture-channel-twirl/FINAL-MEMO.md) still applies. Thinning by correct class is independent of the source and preserves label uniformity. Two extra waiting intervals change the combined survival floor to 1−7/2000 and Bob's depolarization floor to 1−4/2000 using the same rate caps. Require sampled phase drift rate ≤1/(140000T) within each block to retain the 0.05 arc over 999 seven-T spacings. There are still 50000 reference and 50000 signal slots. The source side must track the schedule and generate the required true labels.

With normalization N/4=25000, the rational calculation gives

    stored upper < 2.467214,
    complete-source classical lower > 7.713328,
    complete-source dimension-four lower > 2.705293.

The upper bound is below 32 percent of the classical lower bound. The 68 percent reduction is in worst squared complex error under this timing experiment, not a success probability. The code checks all 255 Pauli labels using the four-bit polynomial representation modulo X⁴+X+1, all within-class commutators, the used code distances, the finite risk inequalities and inherited control constants. General optimality in A is analytic. Noisy coding optimality is not claimed.

## Next decision · OPEN

Determine how early fragments or schedule jitter change the memory advantage when the classical commitment cannot be treated as perfectly timed. The delayed source family, hardware feasibility, independent priority and four program gates remain under review.
