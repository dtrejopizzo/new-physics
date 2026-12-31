# CLOSED · One drive for an interval of matrix losses

## Record check

[Design](DESIGN.md), [sources](bibliography/), [SWR1–2](../phase-114-switch-response/FINAL-MEMO.md), [WGC2–3](../phase-111-weak-gain-calibration/FINAL-MEMO.md). Change the nominal capture intensity to 0.99. Keep the same temporal modes, centered thermal range and gate specifications. Times below are in units of the capture aperture T.

## UCR1 · PROVED · A terminal perturbation bound without inverse amplification

Program SWR1 once with scalar γ₀=1/400. Replace its actual capture damping by a measurable positive Hermitian two-by-two matrix Γ(x), with parasitic input coefficient sqrt(Γ(x)). The desired input coefficient β is unchanged. Define

    d = integral_0^1 ||Γ(x)−γ₀ I|| dx.

All operators below act on the two memory levels or the incident one-particle space. For the same arbitrary unit-norm desired input y, start each register at zero and set parasitic input to zero to isolate the desired row. The nominal trajectory z₀ satisfies ||z₀(x)||≤1 by energy balance. The actual-minus-nominal difference solves the actual homogeneous equation with forcing −(Γ−γ₀ I)z₀/2. The actual homogeneous propagator is a contraction by differentiating the squared norm. Variation of constants gives

    ||K−K₀|| ≤ d/2,    ||KK*−K₀K₀*|| ≤ d,

where K and K₀ are the terminal desired capture maps and the second inequality uses contractivity of both. No commutation over time is needed.

For independent even port noise, center the stored one-body matrix at I/2. Its desired contribution is K(F−I/2)K*. The difference from the nominal desired contribution has norm at most d/2 by telescoping. The centered noise contribution lies in operator order between ±(I−KK*)/2 by row conservation and Pauli occupation bounds, hence has norm at most (1−λ+d)/2. The branch test is a traceless two-by-two observable of norm at most one and trace norm at most two. Its expectation therefore loses at most 1−λ+2d compared with the nominal desired contribution alone. This is a distribution-free price for arbitrary ancillary filling. Near-singular inversion enters the drive budget but does not multiply d.

## UCR2 · CONDITIONAL · A joint envelope

Require d≤1/400, which includes every time profile satisfying 0≤Γ(x)≤I/200, including anisotropic loss. The design lower bound on squared terminal propagator singular values is 1−0.99−1/400>1/144. The nominal inverse has norm below 12. CPS1 mode bounds and SWR1 give dimensionless peak below 24, derivative below 7600, and first-order drive peak below 32 at pole time T/1000. This replaces the earlier sufficient drive bound of 20. The derivative unit is T^(−3/2). The nominal pulse must be executed accurately.

After the isolated interaction but before basis rotation let the auxiliary register undergo common intensity attenuation η≥0.99 into a further independent even bath with arbitrary filling. The additive noise is identical in the two signal branches and cancels from their imbalance difference. The even sign after attenuation pulls back to η V+(1−η)z I with |z|≤1, V=1−2n_e. Thus the extra term can reduce the real phase gain by at most 1−η before the signal attenuation. With the SWR2 dephasing, counting and angle budgets, the two guarantees are

    b ≥ η (0.996)² [λ(1−2δ)(1−0.08²/4)−(1−λ)−2d] > 0.94,
    Re G ≥ 0.95 (0.996)³ [η cos(0.18)−(1−η)] > 0.90,

where δ is the CPS1 single tail estimate. The phase inequality uses the worst value at signal coherence modulus 0.95 since the bracket is positive. See the [rational check](checks/). The WGC1 bound still applies since the post-pulse attenuation is a branch-independent bath channel. Stationary independent repetitions with a fixed unknown profile suffice. Independent identically distributed redraws independent of the input and choices also suffice by putting the draw into an unobserved classical bath register. The comparator receives no extra label.

## Boundary

Capture damping may vary during the shot. Loss during the nonlinear phase itself, signal-dependent port noise, systematic gain drift between standards and unknowns, and waveform calibration errors remain outside this certificate. Without the stationarity condition the two-coordinate calibration may estimate a different response from the inference block. The reference electronics of TRF3 do not establish these component values. Next examine drive bandwidth as an actual constrained variable instead of imposing the sufficient pole T/1000.
