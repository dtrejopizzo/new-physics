# CLOSED · Extra information and an obstruction in the same record

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use [SE1361](../phase-1361-shared-excitation/FINAL-MEMO.md) in the ideal untruncated model. Condition on any fixed nonzero pilot outcome v, rescaled to unit norm. Two distinct local experiments meet at the isotropic state. The signed experiment varies c through zero. The radial experiment mixes ±√t equally per launch and takes the right derivative in t at zero. This second information describes even outcomes also for fixed sign, since a quarter rotation reverses c and the score while preserving H. It is not the signed Fisher information after a regular change of coordinates.

## RI1362A · PROVED · Radial tangent

Write a=7/2, s=a−1, p_n=(s/a)^n/(3a). The common rotation leaves blocks of total excitation h with signal indices i=h,j=h−2,k=h−4, dropping negatives. At zero their unnormalized densities are diagonal with entries p_n. The radial derivative has diagonal p_n r_n where

r_n=2/a²−4n/(s a²)+n(n−1)/(s² a²).

Indeed the number generating function from GR1360A is
[(a−sy)²−4t(1−y)²]^(−1/2). Its derivative is 2(1−y)²/(a−sy)³. Only the endpoint link survives off diagonal. With A=h(h−1), B=(h−2)(h−3), it has derivative

D_ik=−3 p_k √(AB)/(64 a⁴).

To see the coefficient, the coherent mixture kernel E exp(−|α|²+uα+wα*) has coefficient of u^i w^k equal to the signal matrix element divided by √(i!k!). In rotated real principal axes the two real coordinates of √2 α have variances s±2c. Weighting by the vacuum exponential divides each variance b by 1+b and supplies prefactor (a²−4t)^(-1/2). Thus the exponent is (s/a+O(t))uw + ic(u²−w²)/(a²−4t) using E α²=2ic. The imbalance four comes from squaring the u² term and multiplying by the reference entry 1/32. These Taylor derivatives exist in trace norm since the displacement densities and their first four derivatives near zero are bounded by a polynomial times a common decaying Gaussian and coherent projectors have trace norm one.

## RI1362B · PROVED · Uniform extra information

Within h≥4 the bright event (nonzero score) has projector T_v² divided by its nonzero squared eigenvalue. Put U=|v₁|², V=|v₂|², W=Re(v₁v₂), L=AU+BV. In endpoint order its diagonal is (AU/L,1,BV/L), and its corner is −√(AB)v₁v₂/L by [FA1357A](../phase-1357-finite-access-gap/FINAL-MEMO.md). Let P be block mass and R its logarithmic derivative, the p-weighted average of r. For unnormalized bright probability b define δ=b′−Rb. Direct substitution gives

Lδ = A p_k(R−r_k) U + B p_i(R−r_i) V + 3AB p_k W/(32a⁴).

The [exact check](checks/local.py) constructs weights for h=4,5,6 whose row combination equals (1,1,0). Thus Σ w_h L_h δ_h=1 regardless of phase. Some |δ_h| is at least 1/Σ |w_h|A_h. Splitting off the bright event adds δ²(1/b+1/(P−b)) ≥4δ² to the Fisher sum, by expanding the two squares and P≤1. Consequently the absolute score together with H adds at least [the certified fraction](experiments/local.txt), greater than 4.7·10⁻⁸ per unknown launch, over H alone. The bound survives retaining just those three event splits. It is conservative. The gain need not originate exclusively in gap-four coherence, whose contribution the dual cancels.

## RI1362C · NO-GO · Simultaneous saturation

Within each block the radial symmetric logarithmic derivative S has diagonal r and corner 2D_ik/(p_i+p_k), all other off-diagonals zero. Its direct sum on vectors with square summable images is self-adjoint by finite block diagonalization. Both information sums are finite by polynomial growth against geometric weights. Measuring its spectral projections with H attains the radial optimum. For completeness, any POVM can first be refined by block since both experiments are block diagonal. Refinement increases information by conditional Jensen. In a finite faithful block with density ρ and derivative (ρS+Sρ)/2 the information gap is the integral of

‖E^(1/2)(S−ℓI)ρ^(1/2)‖²_HS,

where E is the effect density relative to the trace measure and ℓ its real classical score. This follows by expanding and integrating. Equality forces effect ranges into eigenspaces. The same proof applies to the signed optimum T_z from [RA1356B](../phase-1356-reference-access/FINAL-MEMO.md) at fixed true reference. Common saturation requires commuting derivatives since a resolution of identity by common eigenvectors spans the block.

If z₁ is nonzero, h=2 connects unequal r₂ and r₀. If only z₂ is nonzero, h=4 connects unequal r₂ and r₀ and the corner cannot cancel the middle-to-last commutator entry. Thus even with oracle calibration no single-copy POVM saturates both. Moreover for any chosen v the same argument with T_v shows its joint sharp record with H cannot exhaust radial information, since its spectral projectors would have to lie in S eigenspaces. This leaves collective measurements open.

## OPEN

Determine the sharp supported boundary of the two local information objectives with shared records. Check whether collective access removes this single-copy obstruction before extrapolating to global reconstruction. The pilot-conditioned gain gives no finite-risk improvement by itself.
