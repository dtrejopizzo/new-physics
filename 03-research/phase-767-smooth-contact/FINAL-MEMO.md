# CLOSED · Four smooth lobes and a finite spectral bias

## Record check

[766](../phase-766-multimode-loss-stability/FINAL-MEMO.md) requires separate control of transfer failure and transverse capture amplitude. Replace steep trapezoids by smooth quarter pulses and compensate the leading virtual excitation. [Search limitations](bibliography/README.md), [rational bounds](checks/lobes.py), [receipt](experiments/lobes.txt). Choices including truncation, duration and constants are post-design. No optimality or priority claim.

## SMC1 · PROVED · Pulse and isolated doublet

Keep the middle-quarter contact f=cg+h of [764](../phase-764-resonant-local-contact/FINAL-MEMO.md), c>.68, ||h||=s<.734. Time u runs from 0 to 1. In the rotating frame let H be the positive diagonal excited symmetric rail generator with eigenvalues (n²−1)G/8 for odd n≥3, G=ΔT≥10000. Only that sector couples. Choose A=π/c and

    w(u)=σ_j A(1−cos(8πu)),   j=floor(4u),   σ=(−1,+1,+1,+1),

with final value zero. Physical angular coupling is w/T. Put β=⟨h,H⁻¹h⟩ and β₀ its sum through n=1000. Apply dimensionless dot bias β₀ w² in addition to the unknown static shift λ with |λ|≤.08 (λ here includes T). Thus 0≤β₀≤β≤s²/G and β−β₀≤8s²/[(1001²−1)G]. The bias is specified by the known box integrals, not fitted to counts. Assume exact implementation of these controls.

First consider just the doublet with coupling c w and shift λ, without bias. With θ=∫₀ᵘ c w, final θ=π/2. Removing the scalar phase, the toggled shift is λ/2 times Z cos φ ± Y sin φ, φ=2θ. Within a quarter write F for the increasing positive accumulated doubled angle from zero to π/2. Reflection within a quarter sends F to π/2−F. The four angle profiles are −F, F−π/2, F, F+π/2. Their integrated complex exponentials are z,z,conjugate(z),−z where z has argument −π/4 and |z|≤1/4. Thus the first-order off-diagonal amplitude vanishes. At second order only the sine of the angle difference contributes off diagonal by Pauli multiplication. Within-quarter ordered triangles cost at most 4/32. Between quarters the integral is the imaginary part of each later integral times the conjugate of the earlier one. Only three pairs have nonzero imaginary part, costing at most 3/16. Duhamel to third order with a unitary remainder bounds the failed transfer amplitude by

    e₂=.04²(5/16)+.04³/6.

This estimates leakage, not the full phase of the doublet.

## SMC2 · PROVED · Uniform derivative bounds and virtual correction

Write b for dot amplitude and ψ for the full state starting on g or, in backward evolution, the dot. Work first with finite mode truncations retaining β₀. The full dimensionless generator has constant excited block H, coupling w to f, and dot entry λ+β₀w². The bounds below also hold with time and signs reversed. Use A≤π/.68, π<22/7. Direct integration gives

    sup |w| <9.25,  sup |w'|<117,  ∫|w|=A,  ∫w²=3A²/2,
    ∫|w'|<74,  ∫|w''|<1870,  TV(w'')<60000.

The last variation includes the zero-extension jumps: two endpoints and one sign reversal cost at most four peak second derivatives, each below 3000. In the smooth interiors the integral of |w'''| is 16A(8π)². The preliminary bound 2921 on the second derivative was not certified with rounded constants and was replaced by 3000.

For the full generator K the coupling and bias give ∫||K'||<75, sup ||K'||<118, ∫||K''||<1900, by differentiating w² and using β≤.734²/G. The dot row has norm below |w|+.09. Differentiating the evolution once gives ||ψ'||≤.08+∫||K'||<76 since w vanishes at the initial endpoint. Twice gives

    ||ψ''|| ≤ .08² + ∫(2||K'|| ||ψ'|| + ||K''||) < 7600,

using the running bound .08+∫₀ᵘ||K'|| in the integral, and w'=0 initially. This argument uses unitarity for the homogeneous evolution and never takes the norm of H. Hence |b'|≤10, |b''|≤118+10·76<880 and |b'''|≤||K''||+2||K'||·76+(|w|+.09)7600 on smooth pieces.

Put f₁=w b. Then sup |f₁'|≤217 and ∫|f₁''|≤F₂=1870+2·74·10+880A. The total variation of the zero-extended second derivative is bounded by

    F₃=60000+3·1870·10+3·74·880
       +10(1900+2·75·76)+(3A²/2+.09A)7600.

This follows from the product rule with the jumps paid in TV(w''). The function and first derivative vanish at both ends. For backward dot evolution the excited output is the Fourier integral of f₁ against the excited modes times h. Three integrations by parts thus give transverse row norm θₑ≤sF₃/G³.

For forward evolution the excited component solves i y'=Hy+h f₁ with y(0)=0. Integrating twice and using f₁(0)=f₁'(0)=0 gives

    ||y+H⁻¹h f₁|| ≤ s(217+F₂)/G²

at every time. In the dot equation the leading term contributes −βw² b, canceled up to the truncation tail by the applied bias. Duhamel on the doublet therefore costs at most s² A(217+F₂)/G² + (β−β₀)3A²/2. At the final time the forward excited norm also obeys θₑ by the same Fourier estimate. Truncated propagators converge by the bounded contact tail argument of MLS1, with the truncated β tending to β. All estimates are uniform in the cutoff. No truncation of the physical Hilbert space is required.

## SMC3 · CONDITIONAL · Transfer to the matched disk comparison

The total failure amplitude is bounded by

    δ=e₂+s² A(217+F₂)/G²+(β−β₀)3A²/2+θₑ < .000702.

The rational certificate uses upper enclosures throughout and gives d=δ²+θₑ<10⁻⁶. Keep all other assumptions of MLS2–3, including charge-sector detunings, twelve terminal dots, fading, raw bypass, terminal counts and the confined preparation. Their binary-dilation proof uses only the bound on d, p≥1−δ² and the transverse row estimate. Consequently the passive worst-case disk risk exceeds .000115, while the interacting receiver is below .000101 at 100000 inputs. The check re-evaluates both inequalities.

At fixed Δ the sufficient duration falls from 10⁷/Δ to 10⁴/Δ. This is a comparison of sufficient schedules. At those choices the physical peak angular coupling increases by 2000 because the peak is now 2A/T instead of A/T_old. Peak slew becomes 8πA/T², a factor 8π·.00002·10⁶ over the old ramp slew. The additional peak angular bias is at most 4β₀A²/T with slew at most 32πβ₀A²/T². The integrated nuisance allowance stays unchanged so absolute static detuning tolerance rises by 1000 at the respective durations. A fixed amplitude or slew budget can force longer times. The d margin is narrow and no uncertainty in the programmed bias, gap or pulse shape has been priced.

Next determine how the uniform sector assumption scales with extensive unsaturated charge coupling and feasible peak controls. No device or priority gate is closed.
