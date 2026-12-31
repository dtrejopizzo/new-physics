# CLOSED · Balanced router drift

## Record check

[549-1](../phase-549-serial-control-errors/FINAL-MEMO.md) reopens with two correlated propagation parameters. [Search](bibliography/README.md). Numerical budgets and probe selected after design. Priority OPEN.

## BRD1 · PROVED · Common transfer versus labels

In each signal branch replace z throughout the phase module (including delayed adjoint) and sector module of [SLR2](../phase-548-serial-label-routing/FINAL-MEMO.md) respectively by

    z_i = z exp(2πi 15 (k−32.031) a_i).

Here a_i is a signed fractional change to every elementary propagation length in that module, constant during transit. This assumes a matching constant phase trim −2π 15·32.031 a_i per delay, or an equivalent pivoted dispersion law. The trim does not depend on the unknown encoded phase. The filter is unchanged. Positive lengths persist. Reverse polynomial coefficients in the first module still give its delayed adjoint because the same argument is used throughout.

For |a_i| ≤ 2·10⁻⁷, the shift in turns is at most 15·0.032·2·10⁻⁷. Subtract it from the [MCR1](../phase-547-momentum-cell-router/FINAL-MEMO.md) guard using derivative 0.998 and radius coefficient 1.001/16. More than 0.0000061 turns remain, including the larger seam gap. Thus each module retains its 2ε matched error against its own shifted target. Multiplying yields the original ideal matched map times

    exp(2πi B 15 (k−32.031)(a_1+a_2)),    B=749999,

up to 4ε in norm on the entire occupied space. Opposite shifts cancel this factor exactly, without independence. The small partition errors remain.

## BRD2 · CONDITIONAL · Imbalance tolerance

Under SLR3 and BRD1 with |a_1+a_2| ≤ 8·10⁻¹⁵ in each branch, the extra norm per signal is bounded by 2π B 15·0.032·8·10⁻¹⁵ using the chord inequality. Telescope two contractions and use twice the vector distance for any retained event probability. This adds less than 73 ppb to the 2911 ppb receipt, within three ppm. The comparison precedes time truncation, so no drifted timing moment is needed. This replaces SCE2's error allocation. No simultaneous full use of both budgets is allowed. Exact pivoting and balancing have no demonstrated hardware implementation here.

## BRD3 · NO-GO · Label fidelity alone

Take both a_i=10⁻⁷ and a normalized equal superposition of packets in the first and last cells, with encoded phase zero. Write u,v for their orthonormal ideal matched outputs including the nominal delay. Test the projection onto (u+i v)/√2, zero on dumps. This is a diagnostic coherent effect across sectors before filters, outside the specified click protocol. Nominal ideal probability is 1/2. With drift let A,C be averages of the BRD1 exponential against the first and last packet densities. The shifted ideal probability is

    (|A|²+|C|²+2 Im(conj(A) C))/4.

Every cross phase difference is at least l=2·3.14 B 15·(2·10⁻⁷)·0.062 and below one radian by the derivative bound and full span 0.064. Hence the imaginary term before doubling is at least l−l³/6. To remove any diagonal attenuation ambiguity, use instead the effect (I+Y)/2 on the matched space with Y the Pauli y matrix on u,v and zero on its complement, and zero effect on dumps. It coincides with the projection on their span and scores orthogonal matched outputs at half weight. Its shifted ideal gain is exactly Im(conj(A) C)/2. Comparing both actual maps costs at most 16ε in total. The gap exceeds 0.37. This disproves a uniform coherent guarantee from correct labels alone, without predicting the actual click gap.

The initial check used both shifts at the full cap and failed the auxiliary upper bound of one radian. Halving the probe shifts restores monotonicity on the chosen interval. [Exact arithmetic](checks/balance.py). Next determine whether actual sector readout and timestamp processing discard the offending phase or require active stabilization.
