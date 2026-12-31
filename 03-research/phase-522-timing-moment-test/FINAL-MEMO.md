# CLOSED · A uniform deficit without a delay budget

## Record check

[521-2](../phase-521-passive-timing-bound/FINAL-MEMO.md) reopens for sequences of filters. [Search](bibliography/). Priority OPEN. A post-design exploratory scan of edge harmonics suggested the three-cell witness below. Only the rational inequalities, not the scan, enter the result. Keep the EFC1 input and PTF1 observation model. In particular give the decoder the total energy E, the output ports and the full unwrapped relative arrival z. No absolute launch clock, extra populated modes, interaction changing individual energies or coherent mixing after time detection is supplied.

## TMT1 · PROVED · Near saturation would align temporal phases

Write V for [EFC2](../phase-518-energy-fibre-control/FINAL-MEMO.md). Use the normalized ordered two-rail fibre of [PTF1](../phase-521-passive-timing-bound/FINAL-MEMO.md) with output Fourier vectors B_j(E,z), of L² norm a_j(E) over time and ordered ports. No continuity of the energy-diagonal isometry is needed. At fixed E write g_j=B_j/a_j for nonzero components. Permit any classical decoder angle φ depending on E,z and ports. One may fix its independent random seed and average the final bound.

For a uniform true phase the difference between V and the mean arc score is exactly

    ∫ Σ_{k<j} a_k a_j sinc((j−k)/d) ‖exp(ikφ)g_k−exp(ijφ)g_j‖² /d  dE/(2π),

with i the imaginary unit. Indeed integrate the phase harmonics over the reported arc as in RTD1 and pair conjugate terms. Missing cells contribute zero. The weights are positive. This identity retains the phase alignment that an absolute-value affinity test discards. Worst success is at most mean success.

## TMT2 · PROVED · Translation correlations do not depend on the splitter

Take d=16, Δ=2π/d, j=14, x_j=−π+jΔ. Restrict to E=x_j+tΔ−6π/5, 0<t≤2/25. In this section write b_l=g_{j−l} for l=0,4,8. Define

    w=35π/39,   u=w/Δ,   ξ=x_j+tΔ/2,
    (T b)(z)=exp(−iuξ)b(z+u).

This is a unitary on time and port amplitudes. With the positive Fourier sign of RATX1, its expectation is the characteristic function of first frequency x centered at ξ. Pointwise isometry preserves the sum of squared frequency amplitudes over ports exactly, including for the antisymmetric input. By orthogonality of the input rail tensors this sum, normalized, is the equal mixture of the cell intensity and its reflection x↦E−x.

For b₀ the two supports have length tΔ and centers ξ and ξ−(78/5)Δ. Since w·78/5=14π,

    ‖T b₀−b₀‖ ≤ wt/2.

For l=4,8 the cells lie on the reference plateau. The unreflected x is x_j+(r−l)Δ, where 0≤r≤1 has density 2 sin²(πr). The reflected coordinate has opposite centered phase modulo 2π since E−2ξ=−(78/5)Δ. Thus the real correlations are

    R_l = Re〈b_l,T b_l〉 = C cos(w(l−1/2+t/2)),
    C=∫₀¹ 2 sin²(πr) cos(w(r−1/2)) dr.

In particular the offset t/2 must be included for the full cells. The variance about 1/2 is 1/12−1/(2π²) by integration, so C≥1−w²(1/12−1/(2π²))/2.

## TMT3 · PROVED · Incompatible moments

Write e_l=‖b_l−exp(ilφ)b₀‖ for l=4,8. Substitution into the translated inner product costs at most 2e_l by unitarity. Replace T b₀ by b₀ at cost wt/2. With probability law |b₀|² over z and ports, let X=φ(E,z+u,ports)−φ(E,z,ports). Then

    |R_l−E cos(lX)| ≤ 2e_l+wt/2.

But 3/2+2cos(4X)+cos(8X)=(1+2cos(4X))²/2≥0. Therefore any uniform positive lower bound δ on

    −2R₄−R₈−3/2−3wt/2

forces 4e₄+2e₈≥δ and e₄²+e₈²≥δ²/20.

Put t₀=2/25. The two angles at zero are 3π+11π/78 and 7π−21π/78. Their increments are wt/2. Consequently

    −2R₄−R₈ ≥ C [2 cos(11π/78+wt₀/2) + cos(21π/78)].

The first deviation from an odd multiple of π increases, the second decreases without crossing zero. All cosine factors in the lower bound are positive. The [rational check](checks/moments.py) uses π<22/7, cos x≥1−x²/2 and the preceding variance bound. It gives δ>.190811 using the unrounded fraction for integration.

## TMT4 · PROVED · Strict separation of the supremum

Keep just these two pairs in TMT1. Both sinc factors are at least 2/π. By RTD2 the full cells have norm 1/√(dγ), γ=16/15, and the edge norm is at least √(8/30) t^(5/2)/[(8/5)√(dγ)]. The energy measure is dt/d. Thus the difference between V and the supremum of worst success over the entire PTF1 class is at least

    (2/π) (δ²/20) (2/7) √((8/30)t₀⁷) / [d³ γ (8/5)].

The [receipt](experiments/moments.txt) gives the margin in millionths and the gap in units of 10^(−18). In particular the gap exceeds 3.54 × 10^(−12). This is a conservative strictness certificate, not a physical sensitivity prediction. It does not require any common delay, smoothness or port-count bound across a sequence of passive networks. The filter must remain an energy-diagonal isometry followed by the fixed relative-time measurement. Loss simulated by discarding records and independent random choices of such filters preserve the bound. Arbitrary measurement of the coherent outgoing field is not covered.

## OPEN

How large is the actual gap? The certificate uses a narrow energy strip and only two out of 120 pairs. Can an interaction with a priced physical transfer bandwidth beat the best passive timer by an experimentally relevant margin?

