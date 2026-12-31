# CLOSED · Shared timing noise on a quadratic spectrum

## Record check

[1090 SDL1–3](../phase-1090-spectral-dephasing-law/FINAL-MEMO.md) require independent phase increments across levels. [1088 FDT1](../phase-1088-feedback-dephasing-threshold/FINAL-MEMO.md) gives a pointer mismatch and [1087 CFC1](../phase-1087-classical-feedback-cost/FINAL-MEMO.md) a four-level ideal protocol. Here one unobserved classical offset acts jointly on the waiting modes. [Search](bibliography/) incomplete. [Checks](checks/) cover finite identities. No priority claim.

## CCT1 · PROVED · Tolerance in order

Keep the FDT1 one-wait experiment, δ→0 and M=ceil(nδ²)→∞. Use the [1089](../phase-1089-feedback-energy-price/FINAL-MEMO.md) ladder, no extra clock sample or coherent bypass. After deterministic phase correction the random unitary on mode j≥1 is exp(−i j² X) with a single independent centered Gaussian X of standard deviation σ=E₁ times rms timing error divided by ℏ. Thus the channel multiplies matrix entries by

    K_ij=exp(−σ²(i²−j²)²/2).

There exist absolute constants 0<c<C such that σ≤c log(1/δ)^(−3/2) suffices for gain at least a fixed positive fraction of δ with peak storage energy O(E₁ log²(1/δ)). For any fixed positive fraction, σ≤C log(1/δ)^(−3/2) is eventually necessary even without any energy cap. The constants do not specify the transition inside that window. All logarithms are natural.

## CCT2 · PROVED · A uniform lower bound on the time Gram matrix

For 0<σ≤1 let N=ceil(σ^(−2/3)). Then

    exp(−C₀ N) I ≤ K ≤ (1+√(2π)/σ) I

for some absolute C₀. The upper bound follows by summing rows with |i²−j²|≥|i−j|. For the lower bound take a finite sum f(x)=Σ c_j exp(i j² x). Let T=8/N. On any frequency subset separated by N or more, averaging the squared sum against the triangular probability density (1−|x|/T)_+/T gives at least half the coefficient square sum. Indeed the Fourier multiplier is sinc²(Tω/2), so each off-diagonal absolute row sum is at most 8 Σ_{l≥1} l^(−2)/(TN)²≤1/4.

For each k≤N use the difference operator

    f(x) ↦ [f(x+h_k)−exp(i k² h_k) f(x)]/2,

with independent h_k uniform on [0,N^(−2)]. Use all N operators to leave the high tail, or omit just one j≤N to leave j and the high tail. Both surviving frequency sets have gaps ≥N. The output is a sum of translates with total absolute weight at most one, and translations in [0,1/N]. Its triangular mean square is at most

    T^(−1) ∫_{−T}^{T+1/N} |f(x)|² dx

by convexity. On any surviving frequency j² the expected squared multiplier of step k is (1−sin z/z)/2 with z=|j²−k²|/N². This is at least min(1,z²)/48: for z≤2 average sin²(zu/2) on 0≤u≤1 using sin v≥v/2, and above two use |sin z|≤1. Each factor is therefore at least min(1,|j−k|/N)^4/48. Sorting the nonzero distances, the l-th is at least l/2. With at most N steps the expected squared product is at least

    48^(−N) [N!/(2N)^N]^4 ≥ exp(−C₁ N)

by log integration. Summing the N+1 triangular tests recovers every coefficient with at most a polynomial loss. On the integration interval the Gaussian density is at least exp(−81/(2N²σ²))/(√(2π)σ), with 1/(N²σ²)≤N. Absorb the polynomial factors into the exponent. Density of finite sequences gives the operator bound. For σ≥1 the same lower bound at σ=1 persists by composing with independent additional jitter (positive Schur multiplication fixing the identity), and the row bound remains valid.

## CCT3 · PROVED · Transfer to every waiting encoder

Write μ I≤K≤Λ I as above. The channel dominates μ times individual pinching in completely positive order by the Gram representation of K−μI, also on countably many levels. Hence the head loss is at least μ l/4 for the FDT1 mismatch l: the remainder is a positive multiple of a channel and the head slack is positive.

For each report moment f and decoder operator Z in FDT1 subtract the diagonal scalar proxy D_f with entries f(x_i). In each output row j the pulled-back difference applied to the head columns is a sum of input-row contributions multiplied by K_ji. Cauchy–Schwarz bounds its squared norm by Λ² times the sum of squared contributions before multiplication since each row has ℓ² norm at most Λ. Sum over output rows, Kraus branches and normalized register trace. By the FDT1 single-row variance inequality the resulting bound is Λ² Lip(f)² l. Finite truncation passes by square summability as in FEP3. Pairing with the coupled tail maps gives

    gain ≤ C₂ (δ² + δ/√M + δ² Λ²/μ),

after optimizing the mismatch. Thus a fixed fraction requires δ exp(C₃ N) bounded below, absorbing σ^(−2)≤N³. This implies CCT1's necessity and also rules out σ≥1 eventually. No cutoff on populated levels was imposed.

## CCT4 · PROVED · Four residue classes and deterministic decoding

Choose integer r≥1 and m=4r+1. Let a_k be the coefficients of (1+z+z²+z³)^m. Encode four orthogonal logical levels as normalized superpositions over modes j=k+1 for each k modulo four, with amplitudes proportional to √a_k. Each residue has weight 4^(m−1) and the first m−1 ordinary moments in j agree across residues: the generating polynomial has zeros of order m at the other fourth roots of unity, so apply (z∂_z+1)^l and invert the four-point Fourier transform.

Let H=diag(j²) on the code support, and U the encoding isometry. The Gram matrices of H^l U|a⟩ for 0≤l≤r are independent of logical symbol a and cross-symbol inner products vanish, because 2(l+l')≤4r. Consequently an isometry on their span sends H^l U|a⟩ to |a⟩ tensor a syndrome vector depending only on l. Extend to a trace-preserving decoder by projection, tracing the syndrome on success and preparing a fixed output on failure. No postselection is needed.

On |X|≤1/(1600r), the degree-r Taylor polynomial of exp(−i X H) differs in operator norm from the unitary by at most

    (|X| (3m+1)²)^(r+1)/(r+1)! ≤ 2^(−r−1),

since 3m+1≤16r and e·256/1600<1/2. The remainder estimate uses the integral Taylor formula on the real axis. For each offset on this event the polynomial output factors after decoding and its syndrome norm differs from one by at most the remainder. Normalizing that vector costs at most another remainder in vector norm, also for inputs entangled with other registers. Trace distance after decoding is thus at most 2^(−r) there, and at most one otherwise. The mean trace distance is bounded by

    2^(−r) + 2 exp(−1/(2·1600² r² σ²)).

Take r=ceil(4 log(1/δ)) and σ≤1/(3200 r^(3/2)). This is o(δ), and the peak energy is E₁(3m+1)². Applying the decoder before the CFC1 reply correction preserves its leading gain because the total loss is bounded by 12. This proves sufficiency.

## Consequence and limits

Independent phases of the very same marginal variances σ² j⁴ require σ=O(√δ) by SDL1 at γ=4. Thus single-level variances alone cannot predict timing tolerance. The shared clock here is an unobserved Gaussian offset during one storage stage, not the laboratory time observable or a canonical time operator. No claim about real device bandwidth or an optimal energy cost is implied. Next determine whether the squared logarithmic energy used above is necessary at the timing threshold.
