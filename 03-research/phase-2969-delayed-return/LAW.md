# Four-level capture with one delayed return
## Record check
[Design](DESIGN.md), [screen](bibliography/), [action](../phase-2966-aperture-action/LAW.md), [padding](../phase-2967-joint-control/LAW.md), [prefix](../phase-2968-temporal-dual/LAW.md). Reopen 2968-7 by retaining the previously discarded field. Phase 2024 prices parallel paths. The first-action refinement below was added after the rational check.

## DR2969A · CONDITIONAL · Contract
Use AA2966A twice on the same four levels, no detuning, unit normalized duration each. Store the entire scattered line for T in a dispersionless coherent delay of intensity transmission ρ in [0,1] with vacuum loss. Switch to that line at T, read at 2T. Only the first aperture receives signal. This prices latency and loss but grants ideal switching and continuum storage. Peak and slew refer to bank envelopes.

## DR2969B · PROVED · Seeded cancellation
Let f be the row of four orthonormal temporal templates, Lipschitz with zero ends. For diagonal 0<E<I use AA2966C with terminal kernel √E f*. On template coefficients the first bank ends at √E and the scattered row g=f−H₁*Z₁ has Gram I−E by flux, where Z₁ maps coefficients to the instantaneous bank. Set b=√ρ g. On pass two solve

    Z(0)=√E,   H₂=Z^{−*} b*,   Z'=H₂ b/2.

Then H₂*Z=b, so this is exactly the driven bank equation with zero outgoing signal. Local uniqueness follows by smooth dependence on invertible matrices. Since (Z*Z)'=b*b, neither norm nor inverse blows up. Thus terminal Gram is E+ρ(I−E). These controls are precomputed independently of the unknown coefficients. Orthogonal input has zero first bank and scattered wave orthogonal to g by polarized flux. On pass two it therefore ends orthogonal to the entire terminal bank image, hence at zero. A final unitary removes the polar factor.

## DR2969C · PROVED · Sharp first-pass action infimum
For ρ<1 and 0<u<λ₄(W), put e_j=max(0,(u/λ_j−ρ)/(1−ρ)). The first action infimum with unrestricted finite second controls is Σ −log(1−e_j). Indeed for incident four-frame restriction F with Gram G, terminal common intensity implies

    u I ≤ ρG+(1−ρ)F*K*KF

by energy balance with first loader K. Compress K*K to FG^{−1/2}. Its eigenvalues dominate the positive parts of those of (uG⁻¹−ρI)/(1−ρ) in descending order by positivity and min-max. Ordered eigenvalues of G are at most λ_j. Apply AA2966B's determinant identity. Conversely take the first four normalized temporal singular images with diagonal E just above the e_j. B gives all squared singular values strictly above u. Approximate templates by smooth interior orthonormal frames and incident packets by smooth band frames, preserving strict slack by continuity of the explicit terminal map. Pad via JC2967B in the infinite kernel to equalize. First action tends to the bound. This does not minimize total action.

## DR2969D · PROVED · Uniform peak with perfect return
Use E=I/2. For ε=W−W₀ small positive taper as in AA2966D with ramp ε/(4W), inner width W₀+ε/2, inner Gram above L I for u₀<L<λ₄(inner width). Take f=mF(F*m²F)^{−1/2}. The squared overlap Gram with F dominates F*mF≥L I by inverse order since m²≤m. B thus guarantees intensity at least (1+ρ)L/2 before equalization.
Bounds on f and its derivative are D=√(W/L) and D'=D(4W/ε+πW) by band evaluation. AA2966C gives first peak A=D and slew S₁≤D'+A³/2. Flux gives ‖Z₁‖≤1, hence g has bounds G₀=D+A and G₁=D'+S₁+A(A²/2+AD). Second peak is at most B=√(2ρ)G₀. Differentiating the inverse adjoint using Z'=H₂H₂*Z/2 bounds second slew by √(2ρ)G₁+B³/2. Both couplings vanish at endpoints. For ρ=1 this supplies bounded peak and O(1/ε) slew, evading the single-pass orders.

## DR2969E · NUMERICAL · Charged example
[Rational replay](checks/control.py), [output](experiments/control.txt). AA2966D–E permit W=6, L=.99 and ramp 1/120 (replace 4W/ε by 120). At ρ=.99 the guaranteed intensity floor .98505 exceeds .985 and u₀. Peak ≤7.1 and slew ≤1250 suffice in normalized units. This checks inequalities only.

## DR2969F · NO-GO · Fixed loss
At fixed ρ<1 the fourth term in C diverges as W approaches W₀ from above at u=u₀. A bounded first peak bounds action by its square. No amount of second-pass control repairs this loss uniformly.

## DR2969G · OPEN · Statistical closure
Loading alone supplies no calibrated reconstruction guarantee. Return to the matched II and III audit and test joint risk under random acceptance and noisy readout. No independent priority verdict.
