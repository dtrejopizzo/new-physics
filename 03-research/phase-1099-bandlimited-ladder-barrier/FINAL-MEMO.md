# CLOSED · Fixed laboratory bandwidth rules out the subpower envelope

## Record check

[1094 SLC3](../phase-1094-slew-limited-clock-code/FINAL-MEMO.md) forces access to a small constant times L modes, where L=log(1/δ). [1098](../phase-1098-uniform-order-control/FINAL-MEMO.md) allows increasing carriers. We constrain the spectrum of the laboratory waveform rather than its first derivative. [Search](bibliography/) incomplete. [Checks](checks/) test finite majorants. Priority OPEN.

## BLB1 · PROVED · Statement

Use SLC1 with time in inverse ground angular frequency units, drift j² and initial modes j≤J fixed. On each preparation branch allow arbitrary Hermitian tridiagonal drives V(t) with entries restricted from globally bounded functions (common cap g>0) of angular Fourier support [−B,B] in the tempered distribution sense. Use their continuous representatives. There is only one preparation interval, with no intermediate interventions or concatenation of separately restricted signals. No endpoint vanishing is required. The input instrument and decoder are as in SLC3. Take the critical common Gaussian error of CES1, optionally with MCL1 independent faults.

For each fixed B the required duration for leading gain obeys

    log(1+T) ≥ c_(g,B) L log L

eventually. Thus every fixed inverse power of δ is insufficient in this model. More generally B=o(log L) still excludes all fixed inverse powers. A hard cutoff O(L) suffices for the UOC1 subpower envelope under the same interval convention. The interval convention does not certify an exactly switched bandlimited field.

## BLB2 · PROVED · A moving graph across a gap

Split the ladder after level n>J, with lower and upper drift blocks A and D, and Δ=(n+1)²−n². The map S X=D X−X A on upper-by-lower matrices has inverse of norm at most 1/Δ by integrating exp(−tD) X exp(tA) from zero to infinity. Only finite supported matrices are needed below.

For bounded matrix functions of bandwidth b>0 the derivative sup norm is at most C b times the sup norm, with absolute C: convolve with the inverse Fourier transform of a smooth compact cutoff equal to one on a neighborhood of [−1,1], scaled to b. The derivative kernel has L¹ norm Cb. Products add bandwidth by convolution of compactly supported Fourier distributions (equivalently approximate the distributions by compact smooth mollifications and pass locally to the product, with uniform polynomial growth). Constants at b=0 have derivative zero. Thus S−i∂_t has a bounded inverse on this class of norm ≤2/Δ for Cb≤Δ/2, by the Neumann series in i S^(-1)∂_t. The sup-norm limit retains bandwidth and fixed entry support. This proof needs the global cap even though evolution uses only an interval.

Write V blocks as V_ll, V_lh, V_hl, V_hh with l low and h high. Set m=floor(n/[4(1+C B)]) and assume n large with m≥1 and n−m≥J. Build X=Σ_{r=1}^m X_r recursively, with bandwidth rB in term r:

    (S−i∂_t) X_1 = −V_hl,
    (S−i∂_t) X_r = −V_hh X_(r−1) + X_(r−1) V_ll
                       + Σ_{a+b=r−1, a,b≥1} X_a V_lh X_b    (r≥2).

The inverse exists at every step. Each X_r has entries only at row i>n and column j≤n with i−j≤r, by tridiagonality and support preservation by the inverse. In particular X annihilates the input and its range is below or at n+m. No high block domain limit enters this recursion.

With v=3g set z=2v/Δ. The norm majorant is C_r z^r where C_r is the Catalan sequence starting C₀=1, C_r=Σ_{a+b=r−1} C_a C_b. This follows directly by including the two linear terms as the end summands. C_r≤4^r by the binomial formula. Consequently ||X||∞≤2u for u=4z≤1/2. The graph equation residual

    R= S X − i X' + V_hl + V_hh X − X V_ll − X V_lh X

contains only the last linear terms and products with a+b≥m. It is bounded by C' v (m+1) u^m from the geometric tail. In particular its logarithm is at most −m log n + O_g(m+log(m+1)).

## BLB3 · PROVED · Propagation and information

Evolve the low initial vector y by i y'=(A+V_ll+V_lh X)y. The lifted vector (y,Xy) solves the physical equation up to a residual of norm at most ||R|| ||y||. It starts at the exact input and is supported through n+m throughout. Unitary comparison and Gronwall bound the distance to the exact vector by exp(T ||R||∞)−1. This uses the norm of the lifted vector, avoiding an exponential loss from treating the low generator as nonunitary. The estimate applies unchanged to untouched references; the physical evolution exists by bounded interaction-picture iteration as in SLC2.

Take n=floor(ηL/2) with η sufficiently small as in SLC3. If log(1+T)≤m log n/2 and B=o(log L), the lifted error is exp(−Ω(m log n))=o(δ) uniformly. Truncate at n+m<ηL and reset failures to the ground level. The trace distance is o(δ), yet CES2 and SLC3 preclude leading gain at that cutoff. This contradiction proves BLB1's lower statements. It includes indirect paths and parallel drives. The same proof excludes the UOC1 envelope for B≤c log L with sufficiently small fixed c by making m log n/L large enough.

## BLB4 · PROVED · A hard but growing cutoff

Use UOC4, with order P=ceil(√(L/log L)), scale h≤exp(−2L/P), O(L) maximum carrier and exp(o(L)) primitive count and total duration. On each preparation branch first design the entire scalar waveform. For each primitive extend only its slow complex envelope by zero outside the pulse, including its amplitude factor h_i≤h and phase. Its P-th derivative has L¹ norm ≤C P (C P h_i)^P by the sine-power Fourier coefficient sum and endpoint zeros of UOC2. Truncate this envelope's Fourier transform to [−1,1] before remodulating at the original carrier. By integration by parts, the omitted sup amplitude and first derivative are bounded by C P (C P h)^P for P≥3 (integrate |ξ|^(−P) and |ξ|^(1−P) outside the band). Remodulation costs at most another O(L) for the derivative. Combine conjugate carriers to retain a real control.

The sum of all filtered terms has strict angular bandwidth at most the largest carrier plus one. Relative to the original disjoint pulse train extended by zero, the global sup error including first derivative is exp(−2L+o(L)), since P log P=o(L). Thus both caps hold globally. On the preparation interval the integrated error is exp(−2L+o(L)), hence so is the propagator error by Duhamel. The integrated absolute drive changes negligibly, so the weighted Dyson tail estimate of UOC4 remains applicable. This proves the growing-cutoff upper statement with an unrestricted decoder. The same estimate applies separately to a predetermined decoding waveform; it does not implement causal selection between globally bandlimited continuations.

## Limits

The global extension is a mathematical resource restriction. Real switching, feedback and nonzero field tails in the waiting interval need an explicit dynamical model. The remaining bandwidth gap is between order log L and order L for subpower synthesis. Determine whether phase-matched indirect transitions can narrow it without allowing unbounded fields outside the interval.
