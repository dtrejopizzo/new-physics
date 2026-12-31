# CLOSED · Squeezing, current return and an accessible field tap
## Record check
[Screen](bibliography/). Combine [1789](../phase-1789-current-echo/) and [1791](../phase-1791-quantized-drive/) in a different controller class. Use the linear interacting loop, not the arbitrary nonlinear drift of 1790. The detuning, tap and occupation examples were selected after derivation. Priority OPEN.

## SC1792A · PROVED · Return does not erase the field phase
Keep the filled chiral charge qubit, neutral vacuum and two interacting normal modes of 1789 with m=1. In the rotating frame replace the scalar command in the nonuniform gate by F=√B X where X=a+a* is the field quadrature (vacuum variance one). The interaction in angular units is
    g(t) F [Q₁ + Σ_s (b_s+b_s*)/√8],   g(t)=(1−cos(2πt/T))/T.
Use the self-adjoint quadrature on its maximal multiplication domain and a direct integral in X: each real fiber has the self-adjoint forced oscillator and unitary evolution of 1789. The instantaneous sum with the drift is defined on the direct integral domain of square-integrable fiber images. Fiberwise evolution is measurable by the explicit Weyl formula and strongly continuous by domination. This rotating-frame model assumes a phase lock and a conserved quadrature, not a general electromagnetic bath.

Put h(u)=1−cos(2πu), ν_s=Ω_s T. In the neutral interaction frame the exact unitary is a product of exp(−iF Q₁), neutral displacements of amplitudes F times
    d_s=−i ∫₀¹ h(u) exp(iν_s u) du/√8,
and the field shear exp(i K F²) with
    K=Σ_s ∫_{0<v<u<1} h(u)h(v) sin(ν_s(u−v)) dv du /8.
The second-order scalar phase in each fiber follows by the Weyl derivative in 1789 B, or by integrating the drive commutator divided by two. The scalar depends on X and cannot be dropped before tapping the field.

At ν_s=2πn for n=2,3 the displacements vanish and K=65/(768π). Indeed expanding h with coefficients 1,−1/2,−1/2 at 0,±1 leaves only equal frequencies after triangular integration: the sine integral is Σ_l |h_l|²/(2π(n+l)). If each ν_s shifts by at most ζ, the norm of the two d_s is at most ζ/4 by the envelope first moment. The change in K is ≤ζ/8 by the triangle area in h-weight. At ζ=.0001 this gives |K|<.03.

## SC1792B · PROVED · Controller budget
Use a pure centered Gaussian with X variance r and conjugate P=(a−a*)/i variance 1/r, shifted by real Weyl amplitude f_θ=θ/(2√B), |θ|≤π. Thus F has mean θ and variance v=Br. Independently allow intrinsic dephasing h₀=exp(−T/T₂) on charge. The actual charge visibility is V=h₀ exp(−v/2) V_in. Indeed all the neutral displacements and the shear act on traced systems and commute with the charge rotation. Gaussian averaging gives the indicated characteristic function. The full joint electronic target includes the neutral modes and the hidden electronic system but excludes the controller.

Keeping K exact but deleting the neutral displacements changes each output by half trace distance ≤ε=(ζ/4)√(π²+v). To see this purify the input and integrate the squared vacuum displacement vector error ≤|F|² Σ|d_s|² over the quadrature distribution. The charge marginal is unchanged. Thus even the conservative two-triangle estimate e_actual≤1−V+4ε holds by 1787 A (the unchanged marginal permits 2ε).

For given B and v the worst incident mean occupation is
    n_total=π²/(4B)+(r+1/r−2)/4.
This is minimal at the specified means and X variance by the canonical variance product for [X,P]=2i in form sense, since number is (X²+P²−2)/4. At fixed v the optimum over B>0 is B=√(v(π²+v)) by balancing reciprocal and linear terms. This is a variance-constrained result, not an optimum over non-Gaussian controls with only a characteristic-function constraint. At B=.1 and r=.01, v=.001 as in the coherent witness, occupation is below 49.197 instead of π²/(4v) for the unsqueezed π command. The coefficient √B is ten times larger. The improvement is not at equal coupling.

## SC1792C · PROVED · A product experiment dominating the tap
Give the reader charge, neutral modes and power fraction η of the outgoing field through a vacuum splitter. First delete neutral displacements as above. Commuting the real input displacement through the controlled rotation gives the intended charge phase. Commuting it through exp(iKBX²) transforms it to Weyl amplitude f'_θ=(1+4iKB)f_θ by translating X by 2f_θ. The remaining centered field and its charge-dependent interaction are independent of the command, although the field can be entangled with charge.

Simulate the reader from the intrinsically dephased, phase-rotated charge state and an independent coherent symbol of amplitude √(η/(1−η)) f'_θ. Apply the fixed centered interaction including shear to charge and a fresh centered squeezed mode. Inject the symbol into the splitter's normally vacant input with the sign needed to displace the tap by √η f'_θ. This is exact on the retained joint state: the other outgoing displacement disappears on partial trace, even for an entangled input. Thus a single command-independent channel simulates both reader states. It requires no claim that the tap and charge are independent.

Let D be actual reader half-distance between commands 0 and π. For x=η |f'_π|²/(1−η), the product purification argument of 1791 B and the two displacement errors imply
    D ≤ 2ε + √(1−exp(−x)(1−h₀² V_in²)).
Hence V² ≥ exp(−v)[1−exp(x)(1−(D−2ε)_+²)]. This includes the information carried by the shear. A side channel from the squeezing pump or phase lock is not included.

## SC1792D · CONDITIONAL · Soundness and power
Take the B,r,ζ above, η≤.01 and T/T₂≤.001. Assume fresh independent pulses, no uncontrolled setting record, and the 1787 compulsory guesses for 100000 private signs. At D>.9938 the replay gives V>.991 and e_actual≤.00932. Otherwise the probability of at most 250 mistakes is below .01 even with collective readout. With V_in≥.9995, known axis and independent charge detection efficiency ≥.999, the charge-only rule retains the 1791 C failure bound below .0001. Its success uses the exact marginal visibility, not an estimate from the tap.

Peak and slew of the quadrature coefficient before the spatial profile are ≤2/T and ≤7/T², respectively. The maximum spatial multiplier is two. Timing must also fit |Ω_s T−2πn_s|≤.0001 on both branches. For example Ω_+/Ω_−=3/2 and T=4π/Ω_− require Ω_− T₂≥4000π for the stated lifetime. These simultaneous conditions and the cost of generating, shielding and resetting squeezed pulses have not been validated. The earlier one-percent attack on a coherent controller required much larger separation of incident amplitudes and does not apply unchanged.

## SC1792E · NUMERICAL · Decision
[Rational replay](experiments/local.txt) bounds K, photon number, tap exponent, two error tails and the detuned neutral residual. OPEN — determine whether phase-lock precision and the extra coupling can coexist with the preparation and loss budget, including leakage before the gate. No physical qualification or novelty clearance.
