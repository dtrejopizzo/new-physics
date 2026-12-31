# CLOSED · Non-affine drift and a bounded actuator

## Record check

[392-1](../phase-392-balanced-drift/FINAL-MEMO.md) reopens with nonlinear errors. [Search](bibliography/). Priority OPEN. Retain the ideal passive controls, aggregate fault law, resolved number readout and risk assumptions of BDR2. [Arithmetic](checks/).

## CURV1 · PROVED · Sharp scalar discrepancy for fixed allocations

Take 4m slots of nominal angle π. The offset sequence δ is classical, independent of private draws and satisfies |δ(j+1)−δ(j)|≤s. Allocate even slots starting at zero to branch one and odd to zero. Each branch has 2m pulses. The difference Δ between branch angle sums has magnitude at most 2ms by adjacent pairing. This is minimax among fixed balanced allocations for the increment constraint alone. Indeed for any such allocation choose +s/2 on one set and −s/2 on the other. This attains 2ms and also respects a magnitude cap A≥s/2. The claim concerns unwrapped angle discrepancy before randomization, not channel error.

Use ECX1 on branch one and successive opposite pairs on zero. Let A bound all offsets. Interpolate linearly between branch-one offsets at their midpoint in time to obtain a common comparison offset. Distances of those slots from that midpoint sum to 2m² in slot units. Telescoping as in BDR1 gives the branch-one special unitary error 4(A/2)^m + m²s. On zero, each antipodal pair is two slots apart so the bound is ms. Write e for their maximum. After removing the common mean phase, the residual scalar phases are opposite, with angles ±nΔ/4 for pair number n=0,1,2. Their magnitude is bounded by h=ms. The common factor drops out by number conservation as in ECX1.

## CURV2 · PROVED · Removing first-order scalar bias

Randomize the physical control bit by bracketing the burst with a private fair wire flip choice r. Independently conjugate the orbital axes by a uniform Pauli P as in BDR2. The offsets must be unchanged by these choices. On the single sector write T₀=I, T₁=−iZ. For original wire value b the nominal operation now is P T_{b XOR r} P*. Correct on the left by T_b times the adjoint of this nominal operation, lifted to exterior powers. For r=0 this correction is a sign on the single sector depending on b. For r=1 the two corrections are ±iZ differing only by a sign since PZP*=±Z. Hence an unconditional passive rotation and tracked wire signs raised to n suffice. The passive part is applied immediately. Tracked phases commute through complete bursts and are resolved before recovery as in ECX1. Wire Z faults commute up to global signs through wire flips.

In the input frame on branch b, the residual is thus the scalar above times the Pauli conjugate of the original special unitary residual of branch b XOR r. It differs from identity by at most e+h in norm. For each r the Pauli mean of the special unitary residual differs from identity by at most e²/2 by BDR2, including the trivial exterior sectors. Multiplication by the scalar preserves this error bound. Averaging the scalar itself over r gives a cosine within h²/2 of one. Thus writing the residual as I+D gives norm of mean D at most (e²+h²)/2 on the full direct sum. Expanding the channel on arbitrary entangled inputs as in BDR2 bounds half trace distance by (e²+h²+(e+h)²)/2 ≤ (e+h)². This proof does not condition the estimator on private choices. It permits time correlations of the preassigned offsets.

Replacing e² by (e+h)² in BDR2 gives the following sufficient budgets.

| m | A radians | s radians per slot | clipped risk upper |
|---|---|---|---|
| 3 | 0.01 | 3·10⁻⁸ | 0.000656937984 |
| 9 | 0.08 | 9·10⁻⁹ | 0.000656929653 |

## CURV3 · PROVED · Slot feasibility for this certificate

Model the commanded conditional Hamiltonian as ℏ u(t) times the controlled occupation projector. In each slot reserve d seconds for exact routing and a pulse of width w starting and ending at zero. Require 0≤u≤Ω and Lipschitz constant at most R, both caps positive. A fixed axis makes the integrated angle exact. For a π command the shortest width is

    w* = 2 sqrt(π/R)                 if π ≤ Ω²/R
         π/Ω + Ω/R                  otherwise.

Indeed the pointwise maximum is min(Rt, Ω, R(w−t)). Its integral is Rw²/4 up to w=2Ω/R and Ωw−Ω²/R thereafter. The envelope is admissible, and scaling down realizes smaller areas. These are command caps. For actual multiplicative gain 1+f with |f|≤F and Lipschitz constant L, actual caps (Ω_phys,R_phys) are respected if (1+F)Ω≤Ω_phys and (1+F)R+LΩ≤R_phys by the product bound.

Repeat the identical pulse at spacing τ. Integrating u times f gives A≤πF and adjacent changes ≤πLτ. For either table row with πF within its A budget, there exists a spacing satisfying the sufficient drift and storage inequalities exactly when

    d + w* ≤ min(B/(576m), s/(πL)),

with infinite second term at L=0. Here B is available serial time per live block after other overhead. Necessity for those inequalities follows from the area envelope, sufficiency by taking the minimum slot. Failure excludes that certificate only. This does not impose a hard Fourier cutoff or price the separate passive controls. Measured gain stability, actuator limits, number readout errors and storage lifetime are still needed. Next test whether imperfect number tracking destroys this advantage.
