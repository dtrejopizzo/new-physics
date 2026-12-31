# CLOSED · One signed envelope cancels the cubic resonances

## Record check

[1095 SCD2–3](../phase-1095-single-cosine-drive/FINAL-MEMO.md) give the interaction-picture conventions, endpoint metric and time comparison. [391](../phase-391-composite-exchange/) treats another composite control. [Search](bibliography/) incomplete. [Checks](checks/) concern finite arithmetic. Priority OPEN.

## CRC1 · PROVED · Uniform unitary reduction through cubic order

Use the real cosine drive of SCD2, ε=1/T, z elapsed time divided by T, carrier k=2j+1. Take a smooth compactly supported slow envelope with uniform derivative bounds through order three. Use brackets ⟨·⟩ for fast period average and I₀ for the zero-mean periodic primitive after deleting the mean. Put

    B₀=⟨B⟩, P=I₀ B, D=⟨BP⟩,
    Q=I₀(BP−P B₀−P_z), F=⟨BQ⟩,
    R=I₀(BQ−Q B₀−P D−Q_z), H=⟨P*P⟩.

With M=I+εP+ε²Q+ε³R and G=εB₀+ε²D+ε³F one has

    (∂_t + ε ∂_z)M + M G − ε B M = O(ε⁴).

This follows by collecting the three powers and using zero means. Each product has finite band width with boundedly many harmonics per entry and every retained divisor is a nonzero integer. Row and column sums bound the remainder uniformly over all links including at the wall; fast derivatives are strong as in SCD2. All primitives vanish at endpoints.

To avoid treating a nonunitary effective generator as a rotation, multiply the residual identity by M* and add its adjoint. Averaging at fixed z gives

    F+F* + H_z + [H,B₀] = 0

at third order since ⟨M*M⟩=I+ε²H+O(ε³) and D is skew. Equivalently use M(I−ε²H/2) as the embedding and replace F by

    F_c = F + H_z/2 + [H,B₀]/2 = (F−F*)/2.

Direct substitution leaves a fourth-order residual. The corrected slow propagator is unitary. Integrating the residual over T gives O(T^(−3)) endpoint error in operator norm.

## CRC2 · PROVED · Location and cancellation of parasitic transitions

First freeze q(z)=exp(iφ) f(z), with f real. A path of length h acquires carrier sum m k, m in {−h,−h+2,...,h}, and phase exp(i m φ). Its drift frequencies telescope. This also applies to B₀ since its retained entry has zero net frequency. The slow derivative term in F uses two links. As in SCD2 a displacement of two cannot resonate, and its diagonal terms are real (two imaginary matrix entries, two primitive divisors and cancelling carrier phases). They vanish in F_c.

Every surviving cubic upper entry has level separation one or three. For separation one at l the resonance is 2l+1=k or 3k. These give j or 3j+1. For separation three it is 3(2l+3)=k or 3k. The latter gives l=j−1 when j≥2. The former requires j=3l+4. In each case except the addressed pair, both endpoints lie outside {j,j+1}. The distance-three link may straddle the addressed pair but never touches it. These are exhaustive, including j=1.

This resonance is real in the sense of a nonzero coupling. At l=j−1 the all-upper path to j+2 must use three positive carriers. The rightmost detuning is −2, the middle zero and leftmost +2. The subtraction P B₀ in Q cannot contribute because the rightmost link is not resonant. The two primitive denominators are both −2i, giving F_(j−1,j+2)=−i q³/4. The metric H is diagonal by the two-link test, so the correction does not change this entry.

Every cubic term has two imaginary divisors and three factors −i, hence its coefficient after factoring out exp(i m φ) f³ is purely imaginary, also after skew symmetrization. In particular on the addressed pair it is a real multiple of the intended equatorial generator. Thus F_c=f³ K_φ for a constant skew operator commuting with the intended generator throughout the pulse. Its norm is uniformly bounded.

Let q₀=exp(iφ) f. Apply exactly the slow diagonal phase tracking of SCD2: compute D from q₀, solve Z_z=ε D Z with identity initial condition, and drive with q=q₀ Z_jj conjugate(Z_(j+1)(j+1)). D is unchanged, q−q₀=O(ε) through one derivative, and Z−I=O(ε). Thus in the Z frame the corrected slow generator in z is

    B₀(q₀) + ε² f³ K_φ + O(ε³).

The error follows by uniform bounded multilinearity of the primitives; only one slow derivative enters F_c. Choose two disjoint copies of the same nonnegative smooth bump, with widths in ratio 8:1 and heights 1 and −2. Then ∫f³=0 while the signed area is proportional to 8−2=6. Scale to the required angle in [0,π]. Derivative bounds remain uniform. The commuting cubic term integrates to zero exactly. Duhamel comparison and CRC1 now implement the intended gate up to the known terminal diagonal and O(T^(−3)) error. This cancels the integrated third-order term, not all instantaneous leakage.

## CRC3 · PROVED · End-to-end price

There are O(L) pulses for L=log(1/δ). As in SCD3, diagonal frames pass through the waiting channel, and accumulated operator error η≤C L/T³ costs O(η√δ+η²+δη) in the positive head slack and cross term. Take T a sufficiently large constant times L^(1/3) δ^(−1/6). Then η is an arbitrarily small constant times √δ. The slew and amplitude caps hold since all carriers are O(L) and the slow derivatives bounded. Integrated absolute drive per pulse remains bounded, so the Dyson argument of SCD3 preserves the waiting mean-energy order. Under the same assumptions the time comparison in units of inverse ground angular frequency becomes

    Ω(L²) ≤ required preparation time ≤ O(L^(4/3) δ^(−1/6)).

The earlier constructive upper bound was O(L^(3/2) δ^(−1/4)). There is no claim that the achieved exponent is optimal. A fourth-order term can resonantly span two sites when 4l+4=4k; a signed cubic moment alone does not cancel a fourth power. Next decide whether that candidate coefficient survives all virtual paths and phase tracking. No hard bandwidth bound or device validation is inferred.
