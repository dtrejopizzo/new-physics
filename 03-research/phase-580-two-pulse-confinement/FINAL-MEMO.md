# CLOSED · Two finite pulses and confined query rotations

## Record check

[579-1](../phase-579-local-dispersion-window/FINAL-MEMO.md) reopens by replacing the exit multiplier with transfer to a fresh rail. [Search](bibliography/README.md). Post-design choices include the following radii and order. At order 384 the LDW1 majorant with base 7·10¹⁵ and exit radius 9·10¹⁵ failed the clean check for both 3 and 4 times 10¹⁶ switch radii. This was a certificate failure only. We tighten the phase estimate and enlarge the exit radius.

## TPC1 · PROVED · The backward source of a finite pulse

On the signed line take τ=10⁶ in graph time units. Use the [SES1](../phase-578-scalar-entrance-screen/FINAL-MEMO.md) entrance with the same twenty-box mask and replace its constant envelope by

    α(t)=(π/τ) sin²(πt/τ),  0≤t≤τ,

zero elsewhere. Use this envelope also at exit on a fresh two-state flag initially zero, with Hamiltonian p²/64 + α(t)m(x)Y acting identically across records. Here m is the LDW1 three-box mask with plateau R₀=10¹⁶. Score zero as alarm and transmit one. The pulse area is π/2, peak π/τ and maximum slew π²/τ² by differentiation. The masks have bounded weak derivatives through order two. Thus bounded perturbations preserve self-adjointness on H² and the interaction-picture Dyson series also converges on H² by the product rule and finite area. SES1 translation estimates and SES2 source bounds persist since ordered envelope integrals equal area powers divided by factorials. The clean SES3 comparison uses only area and duration.

Write S for entrance success, h=Sg, B for exit success and F_t for common free propagation. In the adjoint pulse from final flag one, the zero component starts empty. Integrating its free equation backwards gives

    B* v = ∫₀^τ F_t* i α(t) Y₀₁ m ψ₁(t) dt,

where ψ₁ is the one component of the exact backward solution. Each source after removing the scalar envelope has support radius 2R₀ and norm ≤1 for unit v. This conclusion requires no momentum bound on v. Also for LDW1's cutoff χ at K=50000 with n=384 boxes,

    ‖[χ,B]‖ ≤ (π/2) 20n/(KR₀) = d.

Indeed the free generator commutes with χ and OSL1 bounds the mask commutator inside the integrated evolution. One cannot take a uniform small-error replacement of B by free flight: translations of any fixed normalized packet arbitrarily far away make transfer tend to zero by Duhamel comparison with free propagation and dominated convergence.

## TPC2 · PROVED · Confined comparison on both sides

Keep LDW1 schedule and domain hypotheses. Use plateau R=4·10¹⁶ for charge, switched dispersion and now signal rail Hadamards in [CPQ](../phase-572-charge-parity-query/FINAL-MEMO.md). Multiply each Hadamard generator π(I−H_rail)/2 by the same spatial mask and a nonnegative unit-area envelope during its allocated common-free slot. The global reference exponentiates to H_rail since (I−H_rail)/2 is a projection. The 116 charge gates cost ≤232π in integrated discrepancy coefficient and two Hadamards per gate cost ≤232π more. Allow up to 1000π total for bounded localized controls. Spectator memory operations remain unchanged. Require slots to fit the inherited timing and both analytic product budgets.

Use LDW1's notation W,U and tail T with 7·10¹⁵ replaced by 6.3·10¹⁵. This is valid since D(2K/32+r/64)<6.3·10¹⁵ for D=2·10¹²+2τ and each radius r in the [check](checks/pulse.py). Put J=2K+1 and C=1000π+D(16+(J²+6J/R)/64). Then

    ‖(W−U)χh‖ ≤ a=(π/2) C T(10¹⁵,R),
    sup_{0≤t≤τ} ‖1_{|x|>R₀} F_t Uχh‖ ≤ f=(π/2) T(10¹⁵,R₀),
    ‖Bχ(W−U)‖ ≤ b=(π/2) C T(2R₀,R).

The first two follow from the entrance source as in LDW1 including extra exit time. For the third take adjoints, move χ through F_t* in TPC1 and apply reverse LDW1 Duhamel separately to each compact source. Integration costs π/2. Comparing the entire exit pulse on Uχh with the uniform rotation costs at most πf/2 by forward Duhamel since the uniform flag rotation does not affect spatial tails. Hence

    ‖χBWh−F_τ Uχh‖ ≤ 2d+b+πf/2 = δ

by commuting χ past B, comparing W to U, and using momentum diagonality of U. The doubled commutator allowance is conservative.

## TPC3 · CONDITIONAL · Statistical consequence

For LDW2 use z=BWh and ideal F_τ U instead of U. The added free flight commutes with the full-time terminal effect. Thus pass ≤1−0.988e+2ℓ+2δ for arbitrary contamination, including coherent inputs, with no conditioning on either transmission. For clean power use the same split at χ before W. Including both exit outcomes costs ≤2c+a+πf/2 in amplitude relative to the clean ideal after both flights, plus entrance rejection probability ≤c². Require original translation rms ≤10¹²−2τ as in FAD2. The [receipt](experiments/pulse.txt) uses πf in place of πf/2 and certifies slack below 10⁻¹² and the SES3 clean alarm bound below 5·10⁻⁷ under inherited source, monitoring and terminal assumptions.

## OPEN

Spatial half-support is now 8·10¹⁶ for the query, 2·10¹⁶ at exit and 10¹⁵ at entrance. These are sufficient graph lengths, with no laboratory feasibility inference. Dispersion still switches abruptly in time. Can a bounded slew waveform reproduce its required integrated phase within the schedule, including finite ramp times?
