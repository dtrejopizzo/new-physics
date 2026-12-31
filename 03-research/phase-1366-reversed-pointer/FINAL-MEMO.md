# CLOSED · Reversing the pointer at a vanishing radial corner

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Keep [PF1365](../phase-1365-pointer-feedback/FINAL-MEMO.md) and the two local experiments except that the reference endpoint entry is γ/32 with unknown complex |γ|≤1. Keep both adjacent entries z with 1/256≤x=‖z‖²≤9/1024. These matrices remain positive by strict diagonal dominance. This is not removal of the entire reference. The null ρ and signed score T_z are unchanged. By [RI1362A](../phase-1362-radial-information/FINAL-MEMO.md) the radial score S_γ has unchanged diagonal S₀ and its corner scales by γ or its conjugate according to orientation. Thus J_γ=J₀+|γ|²(J₁−J₀) by orthogonality. The [DW1364B](../phase-1364-depth-witness/FINAL-MEMO.md) lower bound persists since the subtracted corner cost and normalizing information are largest at unit modulus. The forward PF1365 meter becomes blind at zero since [S₀,ρ]=0.

## RP1366A · PROVED · A reverse meter independent of γ

Use the same known pilots as CS1363B, with E V=z and E‖V−z‖²≤Px, P=3648/m, since the fifth-root reference readout uses only adjacent means and fixed squared norm. Fix v=V/‖V‖ with arbitrary unit fallback at zero. Write T=T_v. On 2n unknowns apply the compact pointer of PF1365A to the sum of T, with Fourier amplitude scaled to g_d(φ)=g(φ/d)/√d and d=1/1024. Multiplying the report by ‖V‖ yields a signed residual against the true sum bounded in expectation by

(π²/(4d²))(1+P)x + 2n D P x.

Indeed the convolution noise is centered and the squared score mismatch is additive. Here D=48/37. For the radial marginal we may forget the first report, obtaining a common hidden rotation U_φ=exp(−iφT) on each copy with |φ|≤d.

Choose the h=2 first link if |v₁|≥1/2 and otherwise the h=4 last link. Both connect signal indices 2 and 0. Choose M supported on that link with unit off-diagonal entries conjugate to each other and phase giving positive maximal derivative of μ(φ)=tr M U_φρU_φ*. Concretely take the matrix sign of the selected two-level compression of −i[T,ρ], zero elsewhere. Thus μ′(0)=2|T_link|(p₀−p₂)>1/50 since |T_link|≥(12/37)√2/2. The second derivative has absolute value at most 4‖T_block‖²<6 by the double commutator and path norm. Hence μ′≥1/100 on the support. This uses known null weights only.

On each half measure the sum of M with a Gaussian pointer of variance n. Invert μ on the clipped reading divided by n, as in PF1365A. Conditional on φ the error δ=θ−φ obeys

Eδ²≤20000/n,   Eδ⁴≤28·10⁸/n².

Indeed the centered bounded summands have variance ≤1 and fourth moment ≤16. The fourth moment of their sum plus independent normal noise is at most 16n+3n(n−1)+6n²+3n². Apply the inverse Lipschitz bound.

## RP1366B · PROVED · Cross correction without a shared mean penalty

After both readings, correct each half by U_θ* using the other half's estimate. Measure the sum of S₀ in each corrected half and add. The two errors need not be independent. For residual against the total S₀ use the squared triangle bound twice the sum of the two half residuals. Each half residual depends only on its marginal record: expanding the square inserts the target half score on either side of the input and the same marginal effects. Conditional on φ the opposite meter therefore contributes only an independent classical angle estimate. The local meter with its report ignored is a common rotation exp(−iψM) on this half, ψ normal of variance 1/(4n), independent of that estimate. This representation is for a half residual only.

For fixed angles the effective one-site unitary is

W=U_θ* exp(−iψM) U_φ = exp(iδT) exp(−iψ U_φ* M U_φ).

Put A=W* S₀ W−S₀. The half residual is n tr ρ A²+n(n−1)(tr ρ A)² by conditional product structure. In each excitation sector h, ‖T‖≤h+1 and ‖S₀‖≤(h+1)² by the path and polynomial formulas. Interpolate W by scaling δ and ψ together from zero to one. The first derivative of the conjugated score has norm ≤2(h+1)³(|δ|+|ψ|); the second is bounded by 4(h+1)⁴(|δ|+|ψ|)² by differentiating both factors. The mean first derivative at zero vanishes **for any generators** because S₀ commutes with the null. Taylor's integral bound therefore gives

tr ρ A² ≤ 8 M₆ (δ²+ψ²),    |tr ρ A| ≤ 4 M₄ (δ²+ψ²),

where M_j=E(N+5)^j for geometric signal number N, using h≤N+4. The [check](checks/local.py) sums these moments by the CS1363C forward differences. All operators use the finite sector direct sum domains with square-summable images. The displayed integrable bounds justify passing from finite blocks to the full sums.

Averaging, each half costs at most

R=8M₆(20000+1/4)+32M₄²(28·10⁸+3/16)<10¹⁹.

Thus the total S₀ residual is ≤4R. The quadratic mean cancellation is essential: a first-order mean could cost order n after squaring the collective sum.

## RP1366C · PROVED · Depth uniformly through a shrinking neighborhood

Against S_γ the squared triangle inequality bounds the radial relative loss per data batch by

4R/(nJ₀)+2|γ|²(J₁−J₀)/J₀.

Here the missing score is centered and additive. The [certificate](experiments/local.txt) gives (J₁−J₀)/J₀<0.007117. No γ calibration enters the receiver. For integer k≥10 let |γ|≤1/√k, m=20000k, n=10²³k and use k batches of 2n sharing the pilot pool. Conditional information adds. Both losses including pilots are below 1/k: add m/(2nk) to the radial bound above and to P+π²(1+P)/(8d²nD) for the signed direction. The settings are deliberately loose after bounding moments. With DW1364 this gives Θ(k) minimum coherent depth for loss ≤1/k at zero and uniformly over this shrinking family with unrestricted launches. The enormous constants do not support any finite hardware claim.

## OPEN

The forward construction for known nonzero γ incurs inverse squared slope cost. The reverse construction neglects a term of order |γ|². Neither bound gives uniform linear depth for arbitrary intermediate sequences approaching zero. Test a meter that protects the full radial mean while inferring the signed rotation, and price calibration of an unknown complex corner.
