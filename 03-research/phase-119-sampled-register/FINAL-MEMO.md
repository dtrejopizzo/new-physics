# CLOSED · A joint hold clock for capture and register rotation

## Record check

[Design](DESIGN.md), [sources](bibliography/), [RCD1–3](../phase-117-rotating-capture/FINAL-MEMO.md), [PLC2](../phase-118-pole-certificate/FINAL-MEMO.md), [UCR1–2](../phase-116-uncertain-register/FINAL-MEMO.md). Retain UCR2 except for sampled commands. Use τ=0.46 and one shared clock, with real-valued levels for this phase. No sampling of the later gate or parity converter is assumed.

## ZOH1 · PROVED · Exact synthesis obstruction and interpolant

Write a,w for the RCD1 amplitude and angular speed. On the first interval of any finite hold schedule starting at zero the pole produces β=u(1−exp(−x/τ)) for a constant vector u. Exact nominal capture would require its norm to equal a. But a=r sqrt(D/Δ) is real analytic throughout the aperture with zero at both ends and positive interior, by PLC2 and strict Gram positivity. Equality on an open interval forces equality to the terminal point, impossible. A single hold with exact terminal reset even forces u=0. These statements address exact synthesis, not optimal approximate performance.

Choose the RCD1 full rotation. The internal frame angular rate w removes the real coupling's transverse velocity, leaving β=a e₁ because the target direction tends to e₁ at the terminal time and W(1)=I. The skew generator iH=wJ. With n equal cells of width h=1/n, command the mean of w in each cell and use the radial drive

    u_j = [a((j+1)h)−exp(−h/τ)a(jh)]/[1−exp(−h/τ)].

The drive is a positive-weight normalized average of a+τa' by the integrating factor formula. The pole output a_h and integrated angular phase match the continuous endpoints of every cell, including terminal reset. Both commands thus inherit continuous peak bounds.

## ZOH2 · PROVED · Error on all incident packets

For the radial error f=a_h−a, f''+f'/τ=−(a''+a'/τ) with zero cell endpoints. Integrating against f removes the first derivative term. Cauchy–Schwarz and the Dirichlet inequality ||f||₂≤h||f'||₂/π give

    ||f||₂ ≤ h² ||a''+a'/τ||₂ / π² =: E.
    ||angle error||₂ ≤ h² ||w'||₂ / π² =: L.

The second bound uses the same argument for interpolation of the angular primitive. The bounds sum in squares over cells. Transform each trajectory to its own frame removing iH, with both frames identical at the terminal time. Scalar reference damping is unchanged. The two coupling columns b and b+v differ by at most M=E+||a||∞ L in L² by the unit-circle chord bound. The nominal coupling has squared L² norm below 10 since the determinant derivative gives integral a²=−log det Q(0)−2γ and Q(0)≥0.0075 I.

For desired input y of unit L² norm, let z be the continuous nominal register response from zero. The sampled-minus-continuous equation has contractive homogeneous propagator and forcing

    v(y−b* z) + (v b*−b v*)z/2 − v v* z/2.

Passivity gives ||z||∞≤1 and output L² norm ||y−b*z||₂≤1. The skew part has matrix norm |a a_h sin(angle error)| since the vectors are real. Integrating the three terms bounds the terminal operator error by

    e = M + (3.2+E) ||a||∞ L /2 + M²/2.

Apply UCR1 separately around the sampled nominal solution to include unknown matrix damping with integrated deviation d. This avoids assuming the uncertain damping commutes with the rotations. Total terminal difference from the desired row is ≤e+d/2. In UCR1 the centered desired contribution therefore costs at most 2e+d in branch score, and arbitrary port filling costs at most 1−λ+2e+d. Thus subtract 4e from the UCR2 pre-attenuation branch guarantee. Its phase guarantee already allowed arbitrary even occupation.

## ZOH3 · NUMERICAL · A sufficient clock

The [exact program](checks/) encloses all 4096 closed cells with the PLC2 outward interval routines reproduced in the program. In the rotating frame let l=−θ' B/D−(γ+a²)/2. Differentiating Q gives B'=γB+θ'(D−A) and D'=γD−2θ'B. Thus

    l'=−θ'²[(D−A)/D+2(B/D)²]−a a',
    a''=sqrt(D/Δ)[−π²r+2l r'+(l²+l')r],
    w'=w[a²/2+2θ' B/D].

These formulas use the carrier θ'=8π. The code sums squared cell ceilings with equal weights, certifying radial forcing norm ≤235 and angular acceleration norm ≤21. It verifies ||a||∞≤6, rotation ≤29 and drive ≤32. With 160 holds, e<0.002231 and the branch score exceeds 0.9421. The real gain floor of 0.90 and the conditional WGC2–3 trial ledger survive. The count is sufficient only. It corresponds to roughly eight trillion updates per second at the TRF3 upper duration near 20 ps. The slower analog pole does not remove this separate requirement.

## Boundary

The angular drive is still assumed to switch instantaneously at sample times. Finite word length, timing shifts, isolation at the terminal sample and the later pulses need their own tests. Next generate actual finite commands with a certified error budget.
