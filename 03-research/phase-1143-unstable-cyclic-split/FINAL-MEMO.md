# CLOSED · Dense shared ladders near a reducing split

## Record check

Reopen [1142-2](../phase-1142-extensive-conditional-exchange/FINAL-MEMO.md) for flat geometric ladders and [1140](../phase-1140-mixed-bank-separation/FINAL-MEMO.md) without exact reduction. [Checks](checks/) verify finite paired spectra. [Search](bibliography/) incomplete.

## UCS1143A · PROVED · A different sufficient condition

Use the equalized experiment without side ports. Partition the active one-particle space into A (heads and some selected tails) and B (the register and remaining tails). Let G be the actual collected sea, Tr G=o(1), G₀ its pinching to these banks, g=min spec G₀, ξ=||G−G₀||₁. For any fixed ν>0 assume

    ξ=o(g^(1+ν)).

Then linear positive matched contrast requires S=Ω(M), R_edge=Ω(log(1/δ)) for every FTS5 orientation. No spectral count or inverse overlap condition is used. This is an absolute small-coupling condition and can be stringent.

Suppose the upper-edge conclusion fails along a subsequence with linear contrast. Then M=D²=O(R_edge) and g≥exp(−C max(1,R_edge))=δ^{o(1)} by [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) and [1109B](../phase-1109-false-tail-floor/FINAL-MEMO.md) applied to every bank vector. Also g≤Tr G/M=o(1/M).

## UCS1143B · PROVED · Transfer the deficit only

The residual environment states before scalar attenuation have covariances G/(1−p) and G₀/(1−p). Their trace distance in trace norm is O(ξ) uniformly in port count. Indeed for covariance C the density is det(I−C) times the direct sum of exterior powers of C(I−C)⁻¹ by occupation diagonalization. The odds difference has trace norm O(ξ) by the resolvent identity. Both odds trace norms are eventually below 1/2. Compressing the telescoping difference of tensor powers to the antisymmetric space costs at most j 2^(1−j) times the odds difference in degree j. Summation and normalization (unnormalized traces ≥1) prove the claim.

Uniform bounded-report dephased payoff errors including their optima are therefore O(ξ) by channel contraction. Remove selected diagonal terms as in 1140. A coherent near optimizer within o(δ) has truncated reference dephased deficit h=O(δ+ξ)=o(g^(1+ν)) by the uniform O(δ) cross bound. The pinched covariance defines an auxiliary channel only. We never subtract an O(ξ) error from the desired linear contrast.

In the actual coherent cross functional replace the residual by vacuum at cost o(δ) by dilution. Loss of the register contributes O(δ/√M) by 1109D. For joint capture it suffices to show vanishing normalized second moment on the informative isometry V. Split the tail into A and B locations, retaining the full register in B. For each embedded portion V_i its squared HS mass divided by D is ≤1. The triangle inequality for the square root of the report second moment handles their interference.

## UCS1143C · PROVED · Two particles in B

For the reference dephased experiment the sector of A vacuum and two B particles reduces all moments. Its optimum report is constant o(1) by 1140B. Its mean dominates c g/D on the exterior subspace spanned by products with one leg in N_B register, where N_B=(I−G_B)⁻¹. More precisely it dominates c(g/D) times the projection onto that space. Indeed the unselected sector gives a positive constant vacuum weight on A. In B each incident basis particle b gives odds F_B plus a rank-one update with vector N_B b and coefficient bounded below, and vacuum determinant bounded below. Averaging the exterior cross term gives at least c(g/D) J(I tensor N_B P_reg N_B)J*, with J exterior multiplication. The positive eigenvalues of N_B P_reg N_B are at least one. In a basis adapted to its range the resulting exterior operator dominates the claimed projection.

Replacing the register leg by its projection onto that range costs o(√D) in HS norm since ||N_B−I||=o(1). The projected V_B remains a contraction. The constant-report square completion thus bounds its normalized squared report moment by O(h/g)+o(1)=o(1).

## UCS1143D · PROVED · One particle per bank by higher-order transport

In the reference one-one sector use [1138](../phase-1138-tetrahedral-dual-rigidity/FINAL-MEMO.md) on A. Its proof uses only dilution and the three heads for the contact geometry; the first-port dimension here is at most M+3. The B one-count factor dominates c P'/D where P' projects onto N_B register by the same update as in C. Replace the register leg of V_A by P' as above. For centered squared report radius z≥ε>0, the integrated dual slack is at most h. Where the reduced minimum eigenvalue exceeds s=g^(ν/2), the trace mass against I tensor P' is O_ε(Dh/(gs))=o(D). Else z is within C_ε√s of one of four center squared radii y.

Write A_y=Λ+yW as in 1138D. For any fixed integer n≥1 the spaces ran(A_z⁻¹U) here are within operator distance O_ε(s^(n/2)/√g) of the span of

    (A_y⁻¹ W)^j A_y⁻¹ U,    0≤j<n,

meaning the norm of the perpendicular projection on unit vectors of the former space. Indeed for v=A_z⁻¹Uu the geometric expansion of (I+(z−y)A_y⁻¹W)⁻¹ applied to A_y⁻¹Uu has exact remainder (−(z−y)A_y⁻¹W)^n v. In the A_y metric the multiplier A_y⁻¹W has norm ≤1/y. Conversion to ordinary norm costs O_ε(1/√g) only once since c_ε gI≤A_y≤CI.

The integrated perpendicular trace against P' therefore costs at most

    O_ε(Dh/g + D(M+3)s^n/g)

by the second slack inequality of 1138D and squared triangle inequality. Choose n>4/ν so this is o(D) since M≤1/g eventually. The combined first-space span has dimension ≤12n. Its normalized informative mass is ≤12n/M by the first marginal, also after projection of the register. As in 1138D letting ε decrease to zero proves the desired second-moment estimate. This proves A.

## UCS1143E · PROVED · Flat, completely shared eigenvectors

Take odd D≥9, total dimension 2m−1=D²+D+3. Use A of size m and B of size m−1, where m=(D²+D+4)/2. In each bank use the Fourier basis on its physical coordinates. Assign the first m−1 vectors of each bank corresponding diagonal occupations f_j=2^(−D−j), j=1,...,m−1, and give the extra A vector f_m. Couple matched pairs by real off-diagonal κ=f_m³/m. Then g=f_m and ξ=2(m−1)κ=o(g²). Each paired eigenvector is the equal sum or difference of corresponding bank Fourier vectors. Its squared projection onto any given head is 1/(2m) and onto any register coordinate 1/(2(m−1)). All eigenvalues are simple. Every head is cyclic, and each register coordinate shares all paired levels. This violates exact cyclic separation. There are Ω(M) occupied dyadic odds scales, and even deleting o(M) eigenvectors leaves exponential inverse weights by the head overlaps. Thus both sufficient tests of 1142 fail.

For δ=f_m⁴ the perturbation is asymptotically larger than δ. The [1112D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md) interval construction applies since the initial leakage is below the minimum and the maximum vanishes. This tests admissibility, without asserting a linear gain for the example.

## Next decision · OPEN

Can the absolute perturbation hypothesis be replaced by a relative mixing condition that admits exchange comparable with each paired occupation? Hardware, general irreducible mixing and priority remain open.
