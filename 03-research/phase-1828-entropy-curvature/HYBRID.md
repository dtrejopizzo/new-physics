# An isometric remainder for arbitrary quantum records

## Record check

[Design](DESIGN.md), [curvature](CURVATURE.md), [finite record](CLASSICAL-RECOVERY.md), [071](../phase-071-recovery-risk/FINAL-MEMO.md), [1435](../phase-1435-reciprocal-scores/FINAL-MEMO.md), [screen](bibliography/). Reopen E for a noncommutative output. See the later [priority correction](RECOVERY-AUDIT.md). The unit inequality follows from Hollands. The rotation law itself is standard. The proof below works directly with modular resolvents. The two-block control was selected by exploratory search. Priority OPEN.

## EC1828H · PROVED · Hybrid recovery with unit constant

Let Φ:B→A be normal unital completely positive, s faithful normal on A and σ=sΦ faithful on B. This covers inclusions, a measurement with quantum memory and arbitrary direct sums. For a nonfaithful output compress to its support: the complementary projection maps to zero by faithfulness of s and the cross terms vanish by complete positivity. Work on that corner. Let ℓ be centered Hermitian with −s≤ℓ≤s, or a scalar multiple thereof. Put m=ℓΦ. Write K for EC1828A curvature, C for the symmetric score column and H_A,H_B for the two standard cyclic Hilbert spaces. There is a single normal unital completely positive recovery adjoint R:A→B, independent of ℓ, such that

    ||ℓ−mR||² ≤ ||C(ℓ−mR)||² ≤ K_A(ℓ)−K_B(m).

The left norm is full predual norm. The right inequality has an exact squared-distance remainder below. In particular the same map works for every linear combination of tangents. The erased fair bit in E gives equality throughout, so neither constant can be decreased. A genuine hybrid example tensors that bit with a retained noncommutative algebra in a fixed faithful state and an independent retained classical label. The bit sign is erased and the residual sign remains a unitary. Tensoring with a faithful type III spectator preserves saturation.

### Modular contraction and two costs

Set D=Δ_A, L=Δ_B and V(YΩ_B)=Φ(Y)Ω_A. Schwarz for Y and its adjoint yields ||V||≤1 and ||√D Vy||≤||√L y|| on the form domain of L by core closure. Let ξ and η be the commutant columns of ℓ and m in A's construction (EC1828A). Then η=V*ξ by testing on BΩ_B. For t>0 put

    x_t=(D+t)⁻¹ξ,   y_t=(L+t)⁻¹η,
    e_t=(D+t)^(1/2)(x_t−V y_t),
    d_t=||(L+t)^(1/2)y_t||²−||(D+t)^(1/2)V y_t||² ≥ 0.

Expanding the square and using V*ξ=η gives exactly

    K_A−K_B = ∫ (||e_t||²+d_t) dt/(1+t).

Indeed the scalar resolvent integral is log λ/(λ−1) by EC1828A. The separate integrals are finite there. The fields are measurable by resolvent continuity in form norms on compact positive intervals. The first term records failure to match the two optimizers. The second charges channel contraction even on the output optimizer.

### Recovery operator

Use modular conjugations J_A,J_B. Define V_a=D^(ia)V L^(−ia) for real a. This implements the channel conjugated by the two modular automorphism groups. Its unrotated reference dual has column action

    R_a(X)Ω_B = J_B V_a* J_A XΩ_A.

For completeness, write Φ_a for the conjugated channel. For positive X the functional Y↦⟨Ω_A,Φ_a(Y) J_A X J_A Ω_A⟩ lies between zero and ||X||σ. As in 1766 B its representing commutant operator is J_B R_a(X) J_B. Testing on YΩ_B gives the displayed identity. Linear extension is unital and σR_a=s since the two reference vectors correspond under V_a and V_a*. For complete positivity apply the same construction to the channel tensored with the identity of a matrix algebra with normalized trace. The conjugation on the matrix Hilbert space is adjoint, so the column formula acts entrywise by R_a. Normality follows from preservation of the faithful state on bounded increasing nets. Define R as the ultraweak average with probability density

    β(a)=π/[2 cosh²(πa)].

The column formula gives weak measurability on a dense set of vector tests (commutant translates of the cyclic vector suffice), hence normal functional measurability by bounded approximation. The average preserves the same reference and is normal by the same argument. This is the averaged rotated Petz construction with the rotation parameter in modular time units.

### Isometric projection

Use real inner products on the underlying Hilbert spaces. Let H₀ be the real closure of self-adjoint columns in H_A. Define into the real Hilbert space of fields with measure dt/(1+t)

    (U x)_t = (1+t) D(D+t)^(−3/2) x,   x∈H₀.

This is an isometry: integrating (1+t)λ²/(λ+t)³ over t>0 gives (1+λ)/2, and ||√D x||=||x|| on H₀ by the closed Tomita involution. We claim

    U* e = C(ℓ−mR).

Test against x=XΩ_A, X self-adjoint. The input part of the pairing integrates to Re⟨x,ξ⟩ by ∫ λ/(λ+t)² dt=1, with spectral integration first on truncated intervals and then strong bounded convergence. The output part is

    Re ∫ ⟨ √D(D+t)⁻¹ √D x, V √L(L+t)⁻¹ L^(−1/2)η ⟩ dt.

Here L^(−1/2)η=J_B η by the commutant Tomita relation. For any positive injective modular operator Q, the map z↦√Q(Q+t)⁻¹z is an isometry into L²(dt) since ∫ λ/(λ+t)² dt=1. Thus the cross integral is absolutely convergent. Under t=exp b and multiplication by exp(b/2), its scalar kernel becomes 1/[2 cosh((b−log λ)/2)]. The angular Fourier transform with unitary normalization gives √(π/2) sech(πa) λ^(−ia) by the rescaled contour formula in [223](../phase-223-mirror-peak/FINAL-MEMO.md). Spectral truncation and the isometry extend this calculation to all vectors. Plancherel turns the cross term into

    Re ∫ β(a) ⟨√D x,V_a J_B η⟩ da = m(R(X)),

using √D x=J_A x and the column formula. This proves the claim on a dense real set. All recovered functionals are order bounded since the channel fixes the reference.

Consequently the exact slack in the score inequality is

    K_A−K_B−||C(ℓ−mR)||²
        = ∫ d_t dt/(1+t) + ||(I−UU*)e||².

Equality holds iff d_t=0 and e_t=(U C(ℓ−mR))_t almost everywhere. The left inequality and its sign-unitary saturation test follow as in E. Zero drop is equivalent to exact recovery of this tangent with the reference: the forward implication is immediate and the converse follows by applying the nonnegative drop identity to the recovering channel. In particular for a finite set of directions zero summed drop recovers their entire affine family.

### Preparation and shared estimation

For a hybrid output B define W_B as the sum of restricted symmetric score variances and F_B as the optimal trace of a single classical readout on B. Then the summed input curvature minus F_B equals the sum of the two nonnegative remainders above, the squared recovered score errors, the output modular gap K_B−W_B and the shared measurement cost W_B−F_B of EC1828B. All equalities use the same reference. Thus the total vanishes iff the affine model is recovered and the output scores commute and are modular fixed. This concerns order-bounded local statistical models. It does not assert sharp simultaneous values for general unbounded observables.

## EC1828I · NO-GO · Removing the average can fail in score norm

Take A=M₂⊕M₂ and retain only the qubit, Φ(Y)=(Y,Y). Use reference densities diag(1,1)/13 and diag(10,1)/13. Tangent densities are hX/13 and (1−h)X/13 for Pauli X and h=−1/5. Both reference plus and minus tangent are positive by their determinants. The retained density is diag(11,2)/13 with tangent X/13.

For the unrotated map the returned tangent blocks have off-diagonals √(1/22)/13 and √(10/22)/13 by sandwiching the output tangent by the inverse square root of the output reference and then each input square root (equivalently use the column formula at a=0 in Hilbert–Schmidt standard form). For a diagonal block with entries a,b and perturbation vX, the curvature is 2v²(log a−log b)/(a−b) by A on the two matrix units, and the squared score norm is 4v²/(a+b) by the anticommutator equation. Use the continuous diagonal limit. After division by 2/13 the drop and squared residual score respectively are

    h² + (1−h)² log(10)/9 − log(11/2)/9 < .219,
    (h−√(1/22))² + 2(1−h−√(10/22))²/11 > .221.

The [rational check](checks/hybrid.py) uses 64 positive atanh terms with a geometric remainder and integer square-root brackets. [Receipt](experiments/hybrid.txt). This disproves the unrotated unit score bound only. It does not disprove a unit predual bound for that map or exclude other recovery channels. A scalar output modular operator has no such obstruction for the finite classical preparation in E.

OPEN. Audit the identity against prior metric recovery estimates, and test extension from dominated tangents to finite-curvature unbounded score directions.

Priority update: [AT–AU](GATE-AUDIT.md) document prior exact matrix entropy remainders and the local factor-two implication.
