# CLOSED · A passive obstruction with arbitrary coherent charge fibres
## Record check
[Coverage](bibliography/). Reopen [1725 B](../phase-1725-spin-envelope/FINAL-MEMO.md) with no omitted rows or depth cap. Use [1715 A–B](../phase-1715-charge-deficit/FINAL-MEMO.md) for the SLD deficit. The quantitative constants and erasure extension were chosen during analysis. Priority OPEN.

## EX1726A · PROVED · Strict loss at every finite size
Take k≥1 equatorial disk inputs, at the origin with scores S_x,S_y the Pauli sums, one electron per input in two orthogonal modes. Add m−k fixed occupied Slater orbitals and vacuum, with R=4n transmitted modes and m+k≤R. Apply any fixed one-particle isometry completed to a unitary. No bypass. Pinch by the independent total, orbital and rail counts per slot as in 1725. Write F for the sum of the two directional output SLD energies. Then F<2k even before capture, with no assumption of classical output.

Let V be the induced encoding and E_c=V*P_c V for charge projector P_c. The 1715 A calculation uses only orthogonal blocks and therefore applies with these additional charges. Equality requires every E_c to commute with both sums. In particular the function
    h_c(u)=⟨u^⊗k,E_c u^⊗k⟩
on unit spinors must be constant, since common x,y rotations generate all qubit rotations. This tests the effects algebraically. The spinors need not be in the experimental equatorial family.

The encoded common spinor is a decomposable m-electron wedge. Each ordered occupation amplitude p_r(u) is a homogeneous degree-k polynomial in two complex coordinates, the row minor of the occupied columns. Consider all words with nonzero polynomial. A single generic spinor realizes all of them simultaneously because each has only finitely many projective zeros. Assign row i weight i for i=0,...,R−1. A word's sum w_r is determined by the charge label, namely Σ_s(4s N_s+2N_{d,s}+N_{1,s}) starting at slot zero.

There is a unique maximum weight supported word r. Indeed if two distinct maximizing bases r,s exist, take the largest index in their symmetric difference, say i in r. Expand row i in basis s. At least one nonzero coefficient is on a row j outside r, by independence of r. Replacing j by i increases the weight of s while retaining a basis, impossible. Hence the entire maximal charge probability equals |p_r(u)|². It is nonconstant since a nonzero homogeneous binary form of positive degree has a projective root. This contradicts equality. Remaining charge blocks may have arbitrary multiplicities.

## EX1726B · PROVED · A uniform, very small gap
Set W=m(R−m), L=2k+2R+2, D=2^k. Then
    2k−F ≥ 2^[−2R−4W²(2L+1)−k]/40.
This is a finite-size certificate only.

Write A_r=max |p_r(u)| on unit spinors. For two such degree-k forms,
    max |p_r p_s| ≥ 3^(−k) A_r A_s.
Factor each into linear forms. For each linear factor divided by its norm the squared modulus at a uniform complex unit spinor is uniform on [0,1] (normalize two independent complex Gaussians, whose squared radii have independent exponential laws). Thus its mean log modulus is −1/2. Since the product of factor norms bounds the sup norm, averaging log modulus gives the claim via exp(−k)≥3^(−k). Zero forms are trivial.

Consider the upper envelope of log₂ A_r + t w_r for nonzero forms. Slopes are integers spanning at most W, so there are at most W breakpoints by monotonicity of the maximizing slope. Among t=j(2L+1), j=0,...,W, some point has no breakpoint within distance L, considering the envelope on the whole real line. At that point pick a maximizer r and put M=A_r 2^(t w_r). Every word of different slope has tilted amplitude at most 2^(−L)M, by evaluating at t+L or t−L. Also A_r≥2^(−R/2−W²(2L+1)) by normalization over at most 2^R words at t=0.

For a distinct equal-weight s choose i in r outside s. Determinant exchange gives
    p_r p_s = Σ_{j in s outside r} ±p_{r−i+j} p_{s−j+i}.
Indeed expand row i in basis s by Cramer's rule and substitute into r, using continuity for singular matrices. Each product preserves total weight and each factor changes slope. Thus its tilted norm is at most 2^(−2L)M². By the product bound, A_s≤m 3^k 2^(−L) A_r, even relaxing one factor of suppression. The sum of all other squared amplitudes of that charge is at most A_r²/4 since 2^R m² 9^k ≤ 2^(2L)/4. Between a maximizing spinor and a root of p_r the probability therefore varies by at least A_r²/2.

These two Bloch points are joined by a rotation of angle at most π around a horizontal unit axis perpendicular to their difference (the two axial components coincide). Along it |h'_c|≤(Σ_i ‖[E_c,S_i]‖²_HS)^(1/2)/2 for i=x,y by differentiation and Cauchy. Applying 1715 B to this single effect gives 2k−F≥A_r⁴/(4π²D), implying the stated bound.

## EX1726C · CONDITIONAL · Loss and boundary cases
Under [1714 A](../phase-1714-isolated-charges/FINAL-MEMO.md) with N inputs and survival τ reveal all surviving labels, including the occupied ancillary subset. Given k surviving inputs and total m survivors, A–B apply to the same passive columns restricted to survivors. The two-axis energy is at most 2Nτ minus the average B gap over k≥1 (take zero contribution at k=0). Flags are parameter independent and the actual receiver is a postprocessing. This covers the continuum loader only through that factorization. The bound need not beat the interacting benchmark 1.627232 per input.

Without the total phase, neutral b0 columns across slots can carry one qubit perfectly as in [1713 A](../phase-1713-passive-interleaving/FINAL-MEMO.md). Without passive encoding, the 03,12 plane of [1711 A](../phase-1711-joint-charge-code/FINAL-MEMO.md) transmits a full qubit under all three phases. Indeed the wedge square of a superposition with both coefficients nonzero is nonzero, excluding a single Slater determinant. Thus degeneracy alone does not decide loss. Both the representation of the charges and the preparation class matter.

## EX1726D · NUMERICAL · Replay and limit
[Integer checks](experiments/local.txt) verify the weight identity, exchange signs on tied Vandermonde minors and exponent arithmetic at three sizes. OPEN — obtain an extensive deficit or construct a sequence approaching full normalized energy. The small bound does not exclude asymptotic saturation or prove a realistic hardware advantage. All pillars open.
