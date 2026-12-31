# CLOSED · Centered decisions with arbitrary head and register mixing

## Record check

Reopen [1132-2](../phase-1132-sparse-tilt-obstruction/FINAL-MEMO.md) for comparable occupations and [1128](../phase-1128-two-factor-trimming/FINAL-MEMO.md) for non-scalar head and head-register mixing. Avoid a cluster split entirely. [Checks](checks/) test the determinant cancellation. [Search](bibliography/) incomplete.

## COF1133A · PROVED · Scope

Use the matched source contrast of [1109A](../phase-1109-false-tail-floor/FINAL-MEMO.md) and the general equalized collector of 1128, M=D², p=1/4, all FTS5 orientations. Let G be the collected sea covariance, Tr G=o(1), F=G(I−G)⁻¹, N=I+F, l=log(2+D). Assume m occupied dyadic intervals of F with m l=o(D). There is no condition on its eigenvectors, head compression or register couplings. Positive optimal contrast Ω(δ) requires

    S=Ω(M),    R_edge=Ω(log(1/δ)).

In particular all comparable positive occupations (bounded ratio) qualify, even without a quiet register. This concerns a dilute quasifree sea and the specified pair of source preparations.

## COF1133B · PROVED · Exact signed bias

Remove the selected diagonal at O(δ²) as in [1111B](../phase-1111-correlated-head-cluster/FINAL-MEMO.md). In the two-occupation sector write W for the remaining dephased mean, D_i for its signed moments. Average over the optional head h and labels with their retained weights, denoted by brackets, and independently over the uniform register basis b. Let s_i be the bounded centered label score. Each head-presence class has zero total signed weight. Write

    t_u=1−p⟨u,Nu⟩,   t̄=average_b t_b,   d=det(I−G),
    a=⟨t_h⟩,   k_h=p² ||P_B Nh||²/D,   k=⟨k_h⟩,

using t_h=1 and k_h=0 for absence. Subscript i on a,k inserts s_i inside the brackets. Then a is bounded below, a_i=O(||F||), and k, |k_i|=O(||F||²/D).

Take first input x perpendicular to N(H+B) and second y perpendicular to NH + N P_B NH (sum of images). For J(x tensor y)=x wedge y the exact columns are

    W J = J(F tensor L),   L=d[(a t̄−k)F + (pa/D) N P_B N],
    (D_i−z_i W) J = d(z_i k−k_i) J(F tensor F),   z_i=a_i/a.

Indeed with U=[h,b] the conditional vacuum factor is d det T for T=I−pU*NU, and conditional odds are F+pNU T⁻¹ U*N by inversion. The two-particle density is the vacuum factor times the exterior square of the odds. The update kills x. On y, U*Ny has only its register entry. Multiplying by det T leaves the register cofactor t_h and a head term proportional to Nh⟨h,Nb⟩⟨b,Ny⟩. The latter averages to zero by the second constraint. The determinant averages to t_h t̄−k_h. The absent case follows from the single register update. This proves both identities including the sign of the residual. The vector z is admissible by positive weighting and tends to zero.

## COF1133C · PROVED · Filter and failure report

Use the first projection of 1128B and its second construction for this L with cutoff 1/(Dl) instead of D⁻². Indeed L≥c N P_B N/D, ||L||=O(1), so the low projection E satisfies ||E P_B||≤O(1/√l)+||F||=o(1). At most six dimensions per second spectral piece are lost to the constraints in B. With n=m+ceil(10l), e=√(n/(Dl)), subdivide each retained dyadic interval into ceil(1/e) pieces. The relative rounding errors are at most e. The two partial traces bound the normalized squared HS loss by

    O((D+3)m/(Me) + l/(De)) + ||E P_B||²=o(1).

Denote the projected input by V₁ and the rounded product by K. Its minimum α≥g/(2Dl), g=min spec G. For the rounded second operator L_r, ||F L_r⁻¹||=O(l) by solving the equation for L in B, since the register term has norm O(1/D). This estimate permits leakage outside the retained space.

Set Z=2α∫₀^∞ exp(−sK)V₁V₁*exp(−sK) ds and Z'=JZJ*/2 extended by zero. Both are positive contractions. By [1113D](../phase-1113-multiscale-odds-filter/FINAL-MEMO.md), ||KZ||₁=O(αDl). As in 1128C the relative product error costs O(el) after normalization by αD. The signed residual costs O(||F||² l²/D) by B and the bound for F L_r⁻¹. Thus

    ||{W,Z'}−α JV₁V₁*J*||₁ + Σ_i ||(D_i−z_i W)Z'||₁=o(αD).

Attenuate a candidate POVM by I−sZ' and report z on the missing effect. Rewriting the quadratic payoff in reports x−z gives exactly the centered signed operators above plus a measurement-independent constant. Let Q_z be the second moment of ||x−z|| and q=Tr(JV₁V₁*J*Q_z)/D. The linear improvement is sαDq−s o(αD) or better, and the quadratic loss is O(s²αD) by Tr W Z'²≤Tr W Z'=O(αD) and bounded centered signed terms. Choosing s a small constant times q gives deficit ≥cαDq²−o(αD). The true coherent increment is O(t√q)+o(t) by 1109D and the rank-D replacement in 1128C, since the original second moment is ≤2Q_z+2||z||²I. Linear contrast forces q bounded below on near optimizers and αD=O(δ). Consequently g=O(lδ). Apply 1109B and [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md), absorbing log l into R_edge≥S=Ω(D²).

## Next decision · OPEN

Can the same centering eliminate the scalar head restriction for dense spectra with the weighted inverse hypothesis of [1129](../phase-1129-weighted-factor-prefixes/FINAL-MEMO.md)? Arbitrary dense spectra, non-dilute backgrounds, hardware and priority remain open.
