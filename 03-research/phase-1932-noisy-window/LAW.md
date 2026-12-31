# A simultaneous error budget for the sparse aperture record
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SA1931A–C](../phase-1931-sparse-aperture/LAW.md), [FW1930C](../phase-1930-finite-window-gain/LAW.md). Keep the 1931 class including x=16384π, α=1−10⁻¹⁰, D=16047 prior packets, S=8192, t=1/5 and p≥p₀=4999/10000. Use the same baseline σ and the same nominal state assigned to each label, including the miss. All risk statements are worst expected trace distances on one particle.

## NW1932A · PROVED · Cross moment with imperfect capture
Write F=√W K in the nominal coordinates, B=FρF*, p=Tr B. Replace B in the measurement probabilities by a positive subnormalized B′, p′=Tr B′, with ‖B′−B‖₁≤e. The same B′ must feed both phase and coordinate branches with their original weights. Any lost mass returns the miss. Assume a legitimate measurement satisfying this bound uniformly. The estimate on click v is still (1−t)σ+t U_v with U_v the normalized nominal pullback projector. For a nominal zero vector assign any fixed pure projector instead.

Let J′ be the probability-weighted sum of Tr ρ U_v on these clicks before erasure. Then

    (S+1)J′ ≥ pp′ + Tr BB′.

Indeed the numerator of the phase average is now (z*Bz)(z*B′z). Its average equals pp′+Tr BB′−Σ B_jj B′_jj by the same pairings as SA1931B. The nominal denominator is at most S, and the coordinate branch restores the subtracted diagonal term using its nominal denominators ≤1. Zero denominators imply zero nominal numerator and cannot invalidate the lower bound. Thus the useful term is controlled by a matrix overlap despite the very large outcome count.

## NW1932B · PROVED · Joint certificate
On a clean trial erase clicks to the miss with common survival η in [4/5,1], independent of label. With probability h≤1/50 replace the entire trial by an arbitrary distribution on the same labels, including the miss. This mixture can represent spurious reports. No assumption is made about the usefulness of those labels. Set e≤1/25 in A. Under these simultaneous conditions the one-copy gain over the best constant estimate is strictly greater than 4·10⁻⁷.

To prove it, for l≤λ=‖ρ‖≤b use

    k=(t/b−(11/10)t²/b²) S/(S+1),
    V(p)=max(0, max(0,p+l−1)²−p/25),
    g(p)=(k−t/b)p(p+1/25)+k V(p).

Here Tr BB′≥V(p) since Tr B²≥max(0,p+l−1)² by the leading component, ‖B‖≤p and both matrices are positive. In all intervals below 0<k<t/b. By the operator square estimate of SA1931C the scaled mean reward S times one minus expected distance is at least

    p/b − 11·1.03²/(Sb²) + (1−h)η g(p) − h t p/b.

Indeed the baseline term uses S Tr ρσ≥p with its nonnegative coefficient. On a clean surviving click the decrement in that lower bound is tp/b times click probability, while the projector term adds at least k(pp′+Tr BB′) after averaging. Use p′≤p+1/25 with the negative coefficient. For the replacement distribution retain the baseline fraction 1−t only, dropping the nonnegative projector term. The square penalty already covers every label.

For b≥9/10 the displayed bound increases in p: V is nondecreasing (on its positive branch p+l−1>√(p/25)>1/50 for p≥p₀), and the negative derivative from the first term of g has magnitude at most (t/b)(2+1/25), smaller than (1−t)/b. It suffices to evaluate p₀. The four intervals have endpoints 0, 9/10, 24/25, 99/100 and 1. The expression is affine separately in η and h, hence minimized at corners. The exact checks in D give a uniform scaled reward above 0.514. Therefore the prior lower bound 1−1/D beats the achieved upper risk 1−0.514/S by more than 4·10⁻⁷. This is a sufficient budget and does not locate a failure threshold.

## NW1932C · PROVED · From contraction errors and timing jitter to A
Let the actual capture be a contraction F′ into the same mode coordinates. Then ‖F′ρF′*−FρF*‖₁≤2‖F′−F‖ by expansion. More generally take capture F′ exp(−iHδ), with H the dimensionless positive energy and δ the timing displacement divided by window duration. For every input in the class,

    ‖B′−B‖₁ ≤ 2(‖F′−F‖+√(2x |δ|)).

Indeed the squared Hilbert–Schmidt norm of (exp(−iHδ)−I)√ρ is at most 2x|δ| by 1−cos u≤|u| and spectral integration. Factor the output through √ρ and use the trace-class product inequality on the two differences. Thus a common mode operator error ≤9/1000 and |δ|≤10⁻⁹ suffice simultaneously. Convex mixing over such offsets preserves the bound. The same estimate covers an absolute first moment of δ≤10⁻⁹ by Jensen. No second energy moment was used.

This tolerance is a fraction of the aperture duration. It is not a response-time specification for a particular device. The result assumes the nominal phase network after capture and exact state synthesis. Common erasure does not cover label-dependent adversarial deletions. The replacement model imposes a lower bound on every retained probability by 1−h times the clean law. A total variation bound alone does not impose that condition: deleting a rare label completely can cost arbitrarily little total variation. For arbitrary redistribution at total variation distance υ from the certified noisy law, bounded loss still gives an additive υ penalty, not the two-percent mixture guarantee.

## NW1932D · NUMERICAL · Exact controls
[Script](checks/control.py), [output](experiments/control.txt). Check all sixteen corners, the timing implication with π<22/7 and the rational margin. These are analytic parameter checks. No detector calibration or laboratory data were supplied.
