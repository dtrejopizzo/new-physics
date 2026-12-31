# CLOSED · Coherence time of the encoded spectator meter
## Record check
[Coverage](bibliography/). DERIVED. Retain the [FS1402](../phase-1402-finite-spectator-meter/FINAL-MEMO.md) train and notation. Use m=255 virtual spins and eight physical bits. During each block of b slots of duration τ the physical computational off-diagonals decay independently by exp(−τ/T₂) per differing bit per slot. This is a specified Markov phase-damping model, with no relaxation or unknown systematic phase. Preparation and final readout are outside this exposure. Couplings are diagonal in the stored encoding throughout or use ideal instantaneous changes of basis. Equal storage times include idle slots. The independent FS1402 sign errors and flagged losses remain.

## MD1403A · PROVED · Two distinct attenuation factors
Encode weight j by a bijection c(j) of eight-bit strings with c(255−j)=c(j) XOR a fixed mask. Put z=exp(−bτ/T₂) and

A_l = Σ_{j=0}^{m−l} binom(m−l,j) z^dist(c(j),c(j+l)) / 2^(m−l), l=1,2,

where dist counts differing bits. All phase damping commutes to just before the meter readout. Given the block score sum eigenvalue S, the normalized virtual Y sum after independent sign flips has first and second moments

    ν A₁ sin(aS),
    1/m + ν²(m−1)/m · [1−A₂ cos(2aS)]/2.

Indeed in the virtual computational basis an off-diagonal between strings of weights j,k receives z to their encoded distance. A single Y flips one bit while the other m−1 bits have fair weights. Two distinct Y factors exchange 01 with 10 at unchanged weight (positive term) or exchange 00 with 11 (negative cosine and distance-two weight shift). Counting the other m−2 bits proves the formulas. The readout uses only the symmetric weight distribution, since independent sign errors on the reported sum can be simulated from that count.

The transverse marginal is unchanged because the discarded meter undergoes a trace-preserving map. For zero cross covariance, complex conjugate the entire joint state in the real score basis and flip every virtual computational bit on the meter. The initial state conditional on the occupation string at zero is invariant. Conjugation reverses i and the flip reverses the meter generator, leaving the coupling invariant. The mask identity preserves the dephasing factors. Meter Y is invariant under the combined operation whereas system Y changes sign. Hence the cross moment vanishes, also after independent sign errors. Conditional block means vanish as in FS1402. Complete dephasing gives A₁=0, eliminating this meter mean response.

## MD1403B · PROVED · Sufficient operating condition
Let u=a²bJ, x₀=1−a²(K/3+bJ+2KH), y₀=1−Kma²/2. Assume positive brackets, a√K≤1 and 0<u<1/2. Using E sin²(aS)≤u at zero and the FS1402 derivative argument, the two simultaneous Fisher ratios relative to nq are bounded below by

    X: s (J/q) A₁² x₀² / [1/(mν²u)+(m−1)/m · ((1−A₂)/(2u)+A₂)]
    Y: s (J/q) λ² y₀² / (1+2KHma²).

Both increasing A₁ and increasing A₂ improve the X bound. For binary reflected Gray g(j)=j XOR floor(j/2), adjacent steps flip distinct consecutive bits, so A₁=z and A₂=z². For the split code c(j)=2g(floor(j/2))+(j mod 2), A₁=(z+z²)/2 by fair binomial parity and A₂=z. All three encodings obey the mask identity by binary linearity. The split code minimizes the distance for every second-moment shift, at a first-moment cost. No global optimality claim follows.

## MD1403C · CONDITIONAL · Time and control budget
Use n=100000, q=211/1600, J=32413/181600, H=900/271, K=3/2, ν=λ=49/50 and s≥199/200. The comparison is to an ideal detector that resolves pair charge before mixing. For b=2500 and a=1/105 the Y bound exceeds 1.014. The X certificate crosses one at the following T₂/τ intervals by [rational bracketing](experiments/local.txt).

| Code | Lower | Upper |
|---|---:|---:|
| Binary | 525243 | 525245 |
| Gray | 444134 | 444136 |
| Split | 265449 | 265451 |

The crossing is unique by strict monotonicity in z. These are thresholds for this lower bound only. At T₂/τ≥300000 split gives ratios above 1.013 on both axes. At T₂/τ≥1000000, retuning to b=4000 and a=1/122 gives both above 1.076. The settings are post-design selections. The 4000-slot block retains s≥199/200 under the former input-independent union bound of 10^(−6) flagged failure per slot.

For illustration τ=1 ns would require T₂≥300 microseconds for the first sufficient point. The dimensionless serial interaction area at this point is at most 255√(3/2)/210<1.49, so allocating 0.5 ns to those phases requires peak angular rate at least the actual area divided by 0.5 ns (3×10⁹ radians per second covers the bound for rectangular phases). The remaining 0.5 ns must cover all other in-slot operations. This is a conditional budget without demonstrated hardware. The split code needs binary decoding of seven Gray bits and re-encoding, six successive controlled XORs each way, if using FS1402 binary gates. With noninstantaneous noisy conversions the above damping model does not automatically apply. Alternatively each binary generator bit is a parity of stored bits, demanding direct diagonal products of up to seven bit signs coupled to the triple occupation difference. Binary storage avoids this extra control. Equal slot duration across codes is an assumption. Neither measured device performance nor a minimum physical T₂ has been established.

## Next dependency
Treat finite noisy parity conversion explicitly, or seek a two-body-only schedule that preserves the split-code exposure advantage. Price register preparation and readout as well as storage.
