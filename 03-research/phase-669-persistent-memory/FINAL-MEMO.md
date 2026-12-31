# CLOSED · Persistent storage at a binary interface

## Record check

[668-1](../phase-668-collective-clock/FINAL-MEMO.md) reopens with a storage cap. [667](../phase-667-streaming-matchings/FINAL-MEMO.md) excluded any hidden carry. Unlike routing in [314](../phase-314-finite-memory/FINAL-MEMO.md), cost here is the statistical risk of a continuous state. [Search limits](bibliography/README.md). The interpolating alphabet and tangent compression were chosen during analysis. [Schedule checks](checks/interface.py), [receipt](experiments/interface.txt).

## PMI1 · PROVED · Memory law and accounting

Use the positive-band time moment class and centered clock Z of CLC1 with fixed M>π/2. Each slot consumes at least a fixed time and its aperture duration. Before each slot choose duration from public history and independent public randomness. Each slot accepts one fresh copy, emits one public bit and carries forward a private system of dimension S=2^b. Public settings, feedback and transcript storage are free. No other data-dependent channel, timing signal, pre-shared quantum resource or uncharged storage may span slots. A slot may ignore its copy. Allow arbitrary intra-slot processing and a final memory measurement for the lower bound. The upper construction uses fixed-cost short slots and long slots of duration O(D) for dimensionless half-window D. As in CLC3 it presumes ideal control and readout within that time.

For classical private memory the minimax full-state squared HS risk has order

    max{Z^(−1/2), (SZ)^(−2/5)}.

For quantum memory the same upper bound holds and a lower bound is a constant times

    max{Z^(−1/2), (S³Z)^(−2/5)}.

Thus achieving O(Z^(−1/2)) requires b≥(log₂ Z)/4−O(1) classical bits or b≥(log₂ Z)/12−O(1) qubits. The classical construction with b=ceil((log₂ Z)/4) suffices for either. The order in bits or qubits is logarithmic. The quantum leading coefficient is unresolved. Fixed memory leaves the exponent at 2/5.

## PMI2 · PROVED · Subsample and serialize

Take D dyadic, half-window D, N=D³+ceil(D⁴/S). Use CLC2's taper, dyadic rows r≤√D, tail length padded to s=2D/r and n=floor(N/(4r)) visits per quadrature family (random phase Walsh and diagonal). Recall that the tapered band density τ has tail mass ≤C_M/r² and squared bias O_M(D^(−2)). Its upper triangle through index product D is covered, with omitted squared mass O_M(D^(−2)) for the original state.

On each visit publicly choose k=min(S,s) uniform distinct labels among the s basis outputs before the measurement. Keep just these effects, merging all other events with null. Emit one bit for membership and store the index among k if present. Use exactly log₂ k short slots to transmit it, padding on null. A deterministic public schedule gives the bit position. No hidden counter beyond the index is needed. The decoder knows the random subset, basis and phases. This uses O(D) time per visit including serialization, since k≤2D. It does not assume an uncharged parallel output. If S=1, the membership bit suffices.

Multiply each CLC2 entry score by s/k on retained outcomes and use zero otherwise. Conditional on each hypothetical resolved label its retention probability is k/s. Thus means are unchanged and second moments increase by s/k at most, including the diagonal indicators. The CLC3 capture with known fixed efficiency only costs a constant factor. Using n≥N/(8r), the summed upper triangle variance is at most

    C_M Σ_r rs (1+s/S)/(r² n) = O_M((D+D²/S)/N),

since rs=2D and the sums of 1/r and 1/r² over dyadic r are bounded. Hermitian reflection, projection and trace completion as in CLC2 give O_M(D^(−2)) risk. The two families fit N visits. Choose the largest dyadic D with a sufficiently large constant times D⁴+D⁵/S at most Z. Dyadic rounding costs only constants, proving the upper envelope. Temporary spatial modes, waveform storage and classical decoding are distinct from persistent memory.

## PMI3 · PROVED · Reduction to long copies

Use the real cube of STM5. In brief choose smooth spectral u with derivative norm strictly below M and disjoint smooth f whose squared periodization is 1/p at small fixed period p. Then v_j=f exp(2πi(d+j)ω/p), j=0,...,d, are orthonormal. Normalized combinations have derivative norm O(d) and norm O_m(d^(−m)) in every centered window of half-width below πd/p for all m, by period integration and repeated integration by parts as proved in STM5. Use

    ψ(z)=√(1−t²)u+√(t²−‖z‖²)v₀+Σ_{j=1}^d z_j v_j,
    t=c/d,   |z_j|≤h=t/(2√d).

Small fixed c ensures membership. The real tangent map J has operator norm ≤2 and ψ*J=0 by real coefficients and normalization. Replace each short input by the restricted z=0 state. The hybrid argument of CLC1 gives total distance O_m(Z d^(−m)) uniformly, including adaptive quantum histories. Estimators may be restricted to HS norm at most one by radial projection, so the risk discrepancy is bounded by four times this distance. For d at least a constant times Z^(1/5) it is o(d^(−2)) in the regimes below. Only O(Z/d) long slots remain informative. Grant each the whole pure vector, retaining the memory and bit constraints. A short slot now implements a parameter-independent channel.

In the classical case reveal all private states to the statistician. Each long transition has at most 2S possibilities at fixed history. For effect E its probability gradient has squared norm ≤4‖J‖²‖Eψ‖²≤16 Pr(E). Thus conditional Fisher trace is ≤32S. Scores add in mean square by conditional centering, giving O(SZ/d). The extra reveals are only for the bound.

## PMI4 · PROVED · Quantum tangent compression

At each parameter point propagate a purification vector and first derivatives representing the accessible density and its derivatives upon tracing inaccessible registers. These derivatives need only represent the first jet at that point. They need not integrate to a single global purification. Branch vectors are subnormalized with squared norms equal to public path probabilities. Initially the derivative vectors vanish.

At a long node write the instrument as an isometry V from memory times fresh input to an output O (bit and new memory, dimension ≤2S) times a discarded environment E, with the bit dephased on readout. Such a dilation follows by stacking the Kraus operators with orthogonal environment labels; the input family here spans a finite space. Keep the old purifying reference untouched. Write Tm=V(m⊗ψ). Let P project onto the span in E of all output-coordinate slices of T applied to a memory basis. Its rank is at most 2S² and (I⊗P)T=T.

For an incoming vector w and derivatives w_j propagate w by T and propagate w_j by

    T w_j + (I⊗P) V(w⊗∂_j ψ),

with reference identities and tensor reorderings understood. The omitted part is orthogonal in E to every amplitude of Tw, so both cross terms with the base vector vanish after tracing E. The expression therefore gives the exact reduced first derivative. The old and fresh derivative terms are orthogonal even before partial trace: projecting the fresh term leaves their inner product unchanged since the old term is supported on P, and the unprojected inner product vanishes by ψ*∂_jψ=0. Splitting by public bit preserves the sum of squared norms.

For a normalized incoming memory basis vector m, the isometry y↦V(m⊗y) followed by I⊗P is a contraction of rank at most 4S³. Composing with J therefore has summed squared column norms at most 16S³ (the real cube derivative extends complex linearly with the same norm by its real Gram matrix). Diagonalize the reduced memory of w and sum this estimate with its eigenvalue weights. The total fresh squared derivative contribution is at most 16S³‖w‖². This argument leaves the old reference inaccessible and never treats a quantum state as a classical list of S alternatives.

Short channels cost zero fresh derivative norm. Summing over nodes weights the long increments by path probabilities, hence total final derivative norm squared summed over coordinates and paths is O(S³Z/d). For any final POVM, differentiating each probability and applying Cauchy–Schwarz to the square root effect bounds Fisher trace by four times that sum. For a continuous readout take the matrix density relative to the trace measure of the finite-dimensional POVM and integrate the same inequality. This proves the asserted information budget.

## PMI5 · PROVED · Risk conversion

Put B=S for classical storage and B=S³ for quantum storage. When B≤Z^(1/4), take d=ceil((BZ)^(1/5)). The independent cosine-squared priors of GAP4 on the cube have total Fisher trace dπ²/h²=O(d⁴). Each target real entry between u and v_j has derivative √(1−t²)≥1/2. Integration by parts, with zero boundary prior, gives summed error-score inner product at least d/2. The prior and observation scores are orthogonal in expectation. Hence Cauchy–Schwarz gives Bayes squared HS risk at least a constant times

    d²/(BZ/d+d⁴),

of order d^(−2). The short-slot replacement error is negligible. For larger B the collective lower bound CLC1 already dominates the memory term. This completes PMI1.

## OPEN

Determine whether a coherent carry improves the dimension dependence between S and S³. Serializing a resolved label assumes short intervening slots are available and source timing is under control. A rigid train of equal-duration slots or physical limits on temporary measurement modes could change the upper bound. Priority and experimental validation remain open.
