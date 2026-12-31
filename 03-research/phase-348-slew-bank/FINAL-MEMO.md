# CLOSED · Two taps under a pointwise drive envelope

## Record check

[347-1](../phase-347-causal-leakage/FINAL-MEMO.md) reopens with a narrower continuous drive class. [Search](bibliography/). Priority OPEN. Envelope, threshold and witness amplitudes were chosen analytically for a separation. Terminal tolerance and the amplitude-only control were added after the exact-reset calculation. No hardware calibration inferred.

## SLB1 · PROVED · Sufficient bank

Keep CPL1 with β=3, n=50000, budget 13 on aggregate unobserved output energy. On every aperture take absolutely continuous x with

    |x| ≤ .2,   |x′| ≤ .45 almost everywhere,   |x(0)| ≤ .1,   |x(1)| ≤ .001.

These are normalized units. If x(t)=√T f(Tt) after whitening, the peak and slew limits on f are .2/√T and .45/T^(3/2). Confinement to the aperture refers to observation. No slope constraint across the reset gap is inferred. A trusted driver could enforce the envelope by continuous limiters or by piecewise linear interpolation with checked endpoint values and segment slopes and no intersample distortion. A sampled voltage log alone cannot establish it.

Let u_j,v_j,ρ_j,κ_j be the CPL1 singular system. Time reversal conjugates K to K*, so the simple right modes v_j are normalized sin(κ_j(1−t)) up to sign. They vanish at one and obey v′_j(0)=3v_j(0). For g in H¹ with g(1)=0, the form

    q(g)=∫ |g′|² + 3 |g(0)|²

satisfies Σ κ_j² |⟨g,v_j⟩|² ≤ q(g). Indeed integration by parts on the smooth mode gives q(g,v_j)=κ_j²⟨g,v_j⟩. Subtracting each finite orthogonal expansion from g in the nonnegative form gives the finite inequality, then take the increasing limit.

Measure the first two left modes. For exact terminal reset the residual energy is at most

    n (.45²+3·.1²) ρ₃/(2κ₃²) < 11.998,

by decreasing ρ_j/κ_j² and κ₃>5π/2. For nonzero terminal value write g=x−x(1). Its initial bound becomes .101 and the derivative does not change. The square root of the aggregate residual energy from g is below 3.48. That from the constant remainder is at most .001√(nρ₃/2)<.06 by CPL1. Triangle inequality on the stacked output gives total residual below 12.5316. All tails include infinitely many modes.

## SLB2 · PROVED · Necessity and slope control

For any one fixed scalar linear tap per aperture, take a unit vector y in span(u₁,u₂) annihilated by that reading, interpreting input readings through K inverse on this span. Drive x=√(28/n) K⁻¹ y. For m modes and derivative order p=0,1 the squared supremum norm of this drive or its derivative is bounded by

    (56/n) Σ_{j≤m} κ_j^(2p) (1+κ_j²/9).

Indeed the sine normalization squared integral is 1/2−sin(2κ_j)/(4κ_j)>1/2, and the bound follows by Cauchy–Schwarz on the unit output coefficients. Use κ₁<π and κ_j<(j−1/4)π for j=2,3,4 since κ cot κ at those upper points equals −κ<−3. The [integer bounds](experiments/slew.txt) for m=2 are below .1² and .45². Terminal value is zero. Repeating this invisible drive gives aggregate energy 14>13. Opposite drives give the same readings, so no estimator at zero can uniformly improve this squared-error obstruction. Together with SLB1 this proves a minimum of two for the fixed linear residual problem.

Drop only the slope limit. For any two taps, use m=4, imposing both zero readings and x(0)=0 as three homogeneous equations. A unit output solution exists and the same bound at order zero is below .2². This again hides energy 14. Thus the reduction cannot be credited to peak clipping and endpoint constraints alone. All lower bounds concern the specified monitor residual criterion, not arbitrary decisions on the experimental records.

## SLB3 · CONDITIONAL · Finite price

Apply CPL3 with two taps and unchanged per-channel noise intervals (.0099/8 to .0101/8, squared innovation cap .03/8). Retain the same calibration, isolation, reset and conditional independence assumptions. The pointwise drive envelope replaces the external aggregate energy certificate. With the notation there, n(λk+2c)−13λ−323a>0, so the observed energy gate at 323 retains size ≤10⁻⁹. For the independent MLG2 alternative assume ideal measured energy ≤225 as a separate performance condition. With two channels the overflow exponent lower bound is

    323 + n log(1−V) − 225·1.01²/(1−V) > 25.

The [check](checks/slew.py) uses alternating arctangent sums for π and the CPL3 logarithm bound. Overflow is below 10⁻¹⁰ and power above .626432. The bank requires 100000 scalar tap observations instead of 400000, plus the same 3350 trusted local-read cap. This saving depends on changing the admissible input class. It does not address leakage outside the controlled driver, nor prove an optimal electronic receiver.

## OPEN

Can the same guarantee survive uncertain intersample dynamics or be implemented by a physical drive circuit with a specified response and reset time?
