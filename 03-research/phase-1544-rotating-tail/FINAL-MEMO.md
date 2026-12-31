# CLOSED · A rotating benchmark fails at every Fourier cutoff
## Record check
[Screen](bibliography/). DERIVED. Reopen [1543 D](../phase-1543-sharp-geometry/FINAL-MEMO.md) using [1539](../phase-1539-spectral-price/FINAL-MEMO.md) instead of the variance discount. Frequency split, constants and endpoint extension are post-design. Use dimensionless time [0,1], cycles x=ω/(2π), and tail Q_z of the squared Fourier transform outside [−z,z] with z=BT/(2π). Take p=1−cos(2πt), s=∫₀ᵗp and g=p exp(2πi s). All waveforms vanish off the slot.

## RT1544A · PROVED · Comparison with a feasible competitor
For every 0<a≤π/2 and 0≤M<a the one-turn geometric minimizer of 1543 has laboratory drive with orthogonal components Mp and the real and imaginary parts of √V g up to signs and constant rotations, V=(a−M)(2π+a+M). A symmetric band makes the transverse tail V Q_z(g) by pairing opposite frequencies. The competing fixed axis ap can implement the same Bloch displacement by choosing the great-circle normal. Its amplitude and slew are pointwise no larger since the rotating norm is √(M²+V)p with √(M²+V)>a, and speed dominates the derivative of the norm. Thus it suffices to compare with ap even if the true scalar optimum is smaller. The rotating pulse loses strictly whenever

    Q_z(g)/Q_z(p) > (a+M)/(2π+a+M) < 1/3.

Here the last comparison uses M<a≤π/2. Both tails are positive at every finite cutoff by compact support. B and C prove the stronger uniform lower bound 3/8. Consequently the specific 5 percent saving in 1543 D disappears under this metric at every cutoff. No conclusion follows for arbitrary clocks or axis histories.

## RT1544B · PROVED · High-frequency estimate
Write θ=2πt. Expanding exp((exp(−iθ)−exp(iθ))/2) as a product of two exponentials and differentiating exp(iθ−i sin θ) gives Fourier coefficients of g

    c_k=k (−1)^max(k−1,0) J_{|1−k|},   J_n=Σ_{j≥0} (−1)^j/[2^(2j+n) j! (j+n)!].

Absolute factorial convergence permits differentiation. At θ=0, g and its first derivative vanish and its second derivative is one. Thus Σc_k=Σ k c_k=0 and Σ k²c_k=−1. At negative frequency −x, x≥6 off integers, the common Fourier factor exp(iπx)sin(πx)/π multiplies Σ c_k/(x+k) for g and −1/[x(x²−1)] for p. Polynomial division gives their ratio

    1 + Σ c_k k(k²−1)/(x+k).

For positive indices the sum is ≥−.11. The [integer check](checks/local.py) bounds terms 2 through 10 from below by alternating series, clears positive denominators and verifies all coefficients after shifting x by six are positive for the sum plus .11. From 11 onward terms start positive and decrease in absolute value: the ratio is bounded by
((k+1)²((k+1)²−1)/(k²(k²−1)))/(2k(1−1/(4k)))<1
using the first two series terms. Negative indices −2 through −5 contribute positively. The remaining negative numerator absolute sum is below .0023 by the leading series terms, starting at 6²·35/(2⁷ 7!) with successive ratio at most 1/8 by direct cancellation.

Put W=1/[x(x²−1)]. After restoring the Fourier factor, the omitted part has modulus at most .0023 W since |sin πx|≤π|x−j| for integer j. On [z,∞), z≥6, the integral of W² sin²(πx) exceeds a quarter of the integral of W². Indeed integration by parts bounds the deficit from half by W(z)²/(2π), whereas ∫W²≥1/(5z⁵) and W(z)²≤(36/35)²/z⁶. Therefore the negative-frequency L² norm of g is at least (.89−2π·.0023) times that of p. Squaring and using the even power spectrum of p gives a full ratio greater than 3/8.

## RT1544C · NUMERICAL · Continuum certificate below six cycles
[Output](experiments/local.txt) gives the downward rounded minimum of certified bin ratios. Both time energies are 3/2. For each bin [l,r] of width 2/256 in [0,6], subtract an upper enclosure of the g in-band integral through r from 3/2 and divide by 3/2 minus a lower enclosure for p through l. Monotonicity covers the entire bin.

The code uses composite Simpson quadrature with step 1/256. Each squared transform is a double integral with frequency phase 2πx(t−s), so the fourth derivative is bounded by 7⁴ since both input L¹ norms are one. The cumulative error is ≤12·7⁴/(180·256⁴) plus 10⁻¹² for evaluation. At integer nodes use the Fourier coefficients directly. Else use the common phase times sin(πx)/π and denominators x−k, dropping an overall sign before squaring. The π interval uses the 1539 arctangent identity. Taylor through degree 29 on [0,π/2] has remainder ≤(1.6)^31/31!<10⁻²⁶. The J series through j=16 incurs error ≤1/(2^34·17!²) before multiplying by |k|≤20. Rounding down at scale 10²⁰ gives errors below 2·10⁻²⁰ for each sine factor and coefficient. Omitted coefficient absolute sum is below 10⁻²⁰ by summing |k|/(2^|1−k| |1−k|!) from |k|=21 with ratio below 1/10. Each omitted exponential integrates with modulus ≤1. Each retained denominator inverse is ≤256 and each exact coefficient ≤1 by the L¹ bound. Even 41 terms at 256·5·10⁻²⁰ plus one rounding unit per term give transform error <10⁻¹⁵. Squaring and integrating over length ≤12 is covered by the stated allowance. Initial step 1/128 failed the requested quadrature margin check, so the mesh was halved. The bound concerns this pair of analytic waveforms.

## RT1544D · PROVED · Wider class at large cutoff
Let p be any nonnegative unit-area clock in C^{m+2}[0,1], with endpoint derivatives through order m−1 zero, at least one order-m endpoint derivative nonzero, m≥1. For any fixed integer winding n replace g by p exp(2πi n s). The endpoint order-m jets agree by the product rule and s(1)=1. Integration by parts m+2 times gives for either waveform the leading transform

    [p^(m)(0)−p^(m)(1) exp(−2πix)]/(2πix)^(m+1) + O(|x|^(−m−2)).

The remainder constant is bounded by the sum of absolute endpoint derivatives of order m+1 and the L¹ norm of derivative m+2 divided by (2π)^(m+2). Squaring and integrating gives identical positive leading tails of order z^(−2m−1), with relative error O(1/z) since the oscillatory cross integral gains one inverse power by parts. Hence the ratio tends to one. This excludes asymptotic savings for each such fixed clock in the one-turn family. It gives no uniform bound for cutoff-dependent clocks or infinitely flat edges.

## Decision
The sharp geometric family alone cannot establish a physical advantage. Next attack arbitrary clock shapes or a direct comparison for the optimal scalar envelope, preserving actuator constraints. Priority and the four gates remain OPEN.
