# CLOSED · A terminal effect estimate before spatial localization

## Record check

[573-1](../phase-573-backward-terminal-localization/FINAL-MEMO.md) reopens for a probability estimate with stronger suffix regularity. [Search limits](bibliography/README.md). Cutoffs, moment order and radius chosen after design. Priority OPEN.

## FST1 · PROVED · Pay the ultraviolet tail once per apparatus

Keep BTL1's forward terminal with the sharp time interval [−T,T], T=10¹⁶. The event here is the spectral pass, with a fixed bin projection and the entire interval. Let χ be a real multiplier in [0,1], one through K and zero from 2K onwards. For any incoming terminal vector of norm ≤1, even after momentum conversion, compare its click probability to that obtained by inserting χ on the final forward amplitude. This insertion is only for analysis.

Write the discarded field as the part multiplied by 1−χ. Its squared norm after time restriction is ≤132/K by A²≤132/k and Plancherel. Its cross term with the retained part above K/2 costs at most 2·198/K by Cauchy–Schwarz since √2<1.5. For the remaining cross term use energy variables E=k²/64. The off-diagonal time projection kernel has modulus ≤1/(π|E'−E|) by integration. For k≤K/2 and k'≥K, E'−E≥3E'/4. The cross operator before the factor two has squared norm bounded by

    (16/81) (132 K/64) (132·128/(3 K³)) < (60/K)².

Indeed integrate A² dE on the lower range and A² dE'/E'² on the upper, using dE=k dk/32 and π≥3. The scalar kernel majorant acts on the pointwise norms of vector inputs by Cauchy–Schwarz, so this Hilbert-Schmidt estimate introduces no ancilla dimension. This proves a probability cost ≤648/K for each device. Arbitrary subsets of times need not have this Fourier decay.

## FST2 · PROVED · A high spatial moment away from threshold

Require each ideal suffix to be a product of constant contractions and phase layers exp(i E H_j) with bounded Hermitian H_j and Σ‖H_j‖≤D=10¹³. This includes padded controlled delays and constant feedback dilations, with carrier phases absorbed into the constants. It is stronger than the first-derivative hypothesis alone. No analogous regularity is required of the actual prefix.

Take K=2·10¹¹ and R=5·10²⁶. Construct χ by convolving the step at 1.5K (one to the left) with 64 normalized centered boxes of width K/64. Construct λ similarly with K replaced by 0.001. Each cutoff has weak derivatives through 64 of supremum norm at most 128000^j at order j, by differentiating j separate boxes into signed endpoint measures. Split χ=λ+(χ−λ). On λ use the first-derivative proof of BTL1 with support up to 0.002. Its exterior norm is at most

    [2+128000+10⁸+(0.002/32)(T+D)] / R.

For the remaining cutoff use the adjoint field U* exp(−2ik) b f(E−16) of BTL1. On 0.001≤k≤2K the product before cutting is analytic in k locally, continuing adjoints by reversing the factors and changing phase signs. On a complex circle of radius r=64/(14·10²⁵) about any such k, the energy increment has modulus ≤2Kr/32+r²/64. The suffix contributes at most exp(D times this increment bound), and the time Fourier transform contributes ≤10⁸ times the analogous exponential with T by Cauchy–Schwarz. The flight phase adds exp(2r); the rational b has modulus ≤4 since the circle remains in the right half-plane. The [check](checks/separation.py) bounds the combined exponential by 3⁶⁴. Cauchy's integral formula thus bounds derivative j by 4·10⁸·3⁶⁴ j! r^(−j), also for vector-valued tests by scalar duality.

Apply Leibniz to order 64. The difference cutoff has order-zero bound one and higher bounds 2·128000^j. Relative to the order-64 analytic estimate the sum costs at most (1+2·128000r)^64<2 by the binomial formula. The support length contributes a square-root factor below 10⁶. There is no extension jump at zero for this part. Spatial Plancherel therefore bounds its exterior norm by

    10⁶ · 4·10⁸ · 2 · 3⁶⁴ · 64! / (rR)^64 < 10⁻¹⁴.

## FST3 · CONDITIONAL · Fixed spectral decision

Apply BTL2 Duhamel only to the cutoff maps. The exterior bounds add, the integrated perturbation norm is at most 232π, and squaring amplitudes costs a factor two. Restoring the two original probabilities costs 2·648/K by FST1. The [receipt](experiments/separation.txt) bounds the total by 6482 trillionths, below the 9 ppb allowance. The [BTL3](../phase-573-backward-terminal-localization/FINAL-MEMO.md) decision transfer thus applies with its other conditions unchanged. The spatial multiplier still tapers to zero by 2R. This is a factor 2·10¹³ reduction in the sufficient plateau radius for this event and suffix class. It is not a lower bound, a physical dimension in meters or a uniform approximation of arbitrary time-resolved outputs.

## OPEN

The sharp-window cross estimate still pays for every remote terminal event even when it cannot affect the decision. Seek a direct one-sided alarm bound that preserves the leakage population test, and separately price the anchored clean packet.
