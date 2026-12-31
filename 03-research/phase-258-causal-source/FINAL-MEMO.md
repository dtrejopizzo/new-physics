# CLOSED · Finite-time emission into occupied rails

## Record check

[257-1](../phase-257-thermal-band/FINAL-MEMO.md) reopens by replacing orbital reset with an upstream source dot. Use [CACT1](../phase-085-capture-action/FINAL-MEMO.md), [SLD2](../phase-256-sea-disturbance/FINAL-MEMO.md) and [SDF3](../phase-255-disturbance-frontier/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## CSC1 · PROVED · Exact transfer through two causal ports

Work on two identical independent chiral rails. On each put one source dot upstream and one empty capture dot downstream. The initial source pair carries the dual-rail Bell input with an isolated qubit R. No injected traveling orbital is assumed. Use lossless linear propagation with fixed delay removed in retarded coordinates, no feedback and the CACT1 one-port equation on [0,1] in units of T. The same controls operate on both rails. The incoming fields are independent identical gauge-invariant quasifree states with any one-body contraction F, including the thermal seas of TFB1. Source initialization and the later code are independent of these fields.

Let U_s denote the source map from initial dot plus incident field to final dot plus outgoing field. The flux identity makes this an isometry. Given the terminal dot and output field one solves the linear equation backwards after substituting input = output + β* dot, proving surjectivity. Write its outgoing field row [f,H] where f is the emitted column and H the field-to-field operator. Then HH*=I−ff*. For coupling actions M_s,M_d write η_j=1−exp(−M_j). The emitted norm squared is η_s by survival of the initial dot amplitude, and the capture row g has squared norm η_d by CACT1. The terminal dot reads the initial source with amplitude 〈g,f〉, the bath with row H*g and the empty dot with the remaining coefficient. Thus

    τ=|〈g,f〉|² ≤ η_s η_d,   a=〈H*g,F H*g〉,   0≤a≤η_d−τ.

This includes coherent scattering of the occupied incident field at the source. Adding an independent electron to an unmodified sea would not give these rows. Rotating the input spinor as in SLD1 yields independent occupations a+τ,a. Hence p=τ+2a(1−a−τ)≥τ and for every SDF3 setting e in [0,3/4] the sharp fixed-loader curve is

    δ=1−p/4−τ(3/4−e),      L=p L_SDF3(e).

Here δ is central disturbance relative to the ideal Bell target, and L is transfer, with zero score on both charge failures. The source remnant and outgoing field are inaccessible. The twirl and polar completion of SLD2 apply because only the reduced dot state enters this task.

## CSC2 · PROVED · Matched action optimum and a worst-case frontier

For any smooth real unit envelope q on [0,1] vanishing at both ends, use common carrier c cycles per aperture and real controls

    β_s(x)=√η_s q(x)/√(1−η_s ∫₀ˣ q²),
    β_d(x)=√η_d q(x)/√(1−η_d ∫ₓ¹ q²).

The integrated squared controls are M_s,M_d by logarithmic differentiation. With homogeneous evolution phase exp(2πicx), the emitted column and the conjugated capture row are both proportional to q(x)exp(2πicx), up to the constant propagation phase and source minus sign. This follows by multiplying each coupling by the survival amplitude to its respective end. Therefore τ=η_sη_d. The controls are preprogrammed and require no future field values.

Let τ*=η_sη_d for the available action caps. If the same control must meet the central budget for every allowed bath and maximize worst-case transfer, no budget below 1−τ* is feasible. Above or at this floor, for τ*>0 the exact optimum is

    τ* L_SDF3(min(3/4,(δ−1+τ*)/τ*)).

Indeed vacuum gives p=τ and distance 1−τ(1−e). Increasing τ helps both quantities at fixed e, so vacuum bounds all robust designs by this formula. Matched controls attain it uniformly because p≥τ and increasing p helps both quantities. For τ*=0 vacuum forces unit disturbance and zero worst score. This is a minimax statement for the specified passive architecture including vacuum, distinct from optimization for a known nonempty sea.

## CSC3 · CONDITIONAL · Simultaneous finite response and tail certificate

Choose η_s=η_d=η=1023/1024, q=√2 sin(πx), c=64. The couplings are time reverses. Per port action is 10 log 2<7. To bound the source put y=√η q and d=1/1024. Since |y'|<9/2 and y(1)=0, integrating the squared lower cone gives ∫ₓ¹ y²≥y(x)³/(3·9/2). Hence β_s²≤y²/(d+y³/(3·9/2))<31 by maximizing at y³=27d. The derivative is y'/√(d+∫ₓ¹ y²)+β_s³/2. On the decreasing half the terms oppose and each magnitude is below 144. On the increasing half the denominator is at least 1/√2 and β_s≤2, giving the same bound. The reversed control obeys it too. Both realize a one-pole drive 0.1 β'+β=u with |u|<21, allowing command jumps. In physical units peak rate is below 31/T and coupling slew below 144/T^(3/2).

A nonzero time-limited column cannot satisfy the exact hard band of TFB1 by analyticity. Instead the normalized emitted column has frequency second moment about 64 equal to ‖q'‖²/(4π²)=1/4 by zero extension and Plancherel. Outside [24,104] its mass is at most 1/6400 and its integrated absolute frequency offset there at most 1/160. These are bounds for the source column, not the sea's total energy. The detector operates for T following the propagation delay, overlapping emission in retarded time. At T=400 ps the carrier is 160 GHz and the pole time 40 ps.

For the SDF3 parameter t=21/25, the [check](checks/cascade.py) gives τ>0.998, δ<0.100 and L>0.492 for every allowed bath, including at 300 mK. A preliminary assertion compared squared transfer to an unsquared threshold and was corrected before certification. No vacuum test, discarded attempt or pre-shaped infinite-time packet is used. The estimate assumes ideal preparation of the source Bell pair, lossless propagation and ideal post-capture sector gates. Their time and cost and the work of modulating the sea remain unpriced. This is not an experimental advantage over a marginal benchmark.

## OPEN

Introduce a lossy or dispersive propagation map and price the preparation and post-capture operations. A hard spectral cutoff and a strict finite emission interval cannot both be imposed on this nonzero column.
