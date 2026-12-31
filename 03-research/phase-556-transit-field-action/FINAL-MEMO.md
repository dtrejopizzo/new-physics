# CLOSED · Transit action on the absorbing graph

## Record check

[555-1](../phase-555-adaptive-flux-guard/FINAL-MEMO.md) reopens after terminal activation. [Search limitations](bibliography/README.md). Support, norm budget and pulse selected after design. All quantities use normalized graph units.

## TFA1 · PROVED · A time-dependent click map

Keep [TAB1](../phase-545-terminal-absorption/FINAL-MEMO.md) on [−T,T] with the frozen [MCW](../phase-546-matched-click-window/FINAL-MEMO.md) entrance and the fixed slot connection of SFC3. In its static gauge let P denote edgewise covariant momentum (only its squared kinetic operator with matching is used as Hamiltonian). Add real a(t,x), V(t,x) compactly supported inside finite edges away from vertices, zero at activation, Lipschitz in time into W¹∞ and L∞ respectively. Use

    H(t)=(P−a)²/64+V,    B(t)=H(t)−H₀=(−2aP+i∂ₓa+a²)/64+V.

The common domain is the static transported edgewise H² domain with unitary matching and absorbing terminal derivative iκ times the value. H(t) is not self-adjoint at the terminals. At fixed time remove a by edge primitives, transporting constant endpoint phases into the unitary mixers. TAB1 gives maximal dissipativity of the generator, preserved by bounded real V (the dissipative resolvent lower bound and a Neumann series at λ>‖V‖ suffice). The integrated flux identity gives a contraction into the direct sum of final state and emitted click amplitudes. Concatenate these maps for stepwise frozen coefficients, keeping earlier outputs in disjoint time intervals.

Here are details for the continuous limit. Integration by parts gives ‖Pψ‖²=64 Re〈ψ,H₀ψ〉 since terminal terms have zero real part. Thus B is uniformly relatively bounded with arbitrarily small relative bound by the geometric mean inequality. The graph norms N_t=‖ψ‖+‖H(t)ψ‖ are uniformly equivalent to N₀ and N_t≤(1+C|t−s|)N_s by coefficient Lipschitz continuity. A frozen semigroup contracts its own graph norm by commutation on the domain. Hence all step trajectories from domain data have uniformly bounded N₀ by multiplying these factors over ordered sample times. For two schedules the difference solves the first schedule with source −i(H_first−H_second)ψ_second. Variation of constants and the direct-sum contraction bound the final and emitted difference by the integral of the source norm: each infinitesimal injection contributes only to later outputs. For domain trajectories this follows also by differentiating the squared state norm plus accumulated flux and bounding its square-root derivative by the source norm. On a common refinement the integral tends to zero with the two meshes. Density extends the resulting isometry to L² data. This defines the measured evolution without assuming a boundary trace for arbitrary initial L² vectors.

## TFA2 · PROVED · A band-restricted stability inequality

For the unit incident signal packet take the static forward-plus-return comparison solution Φ of TAB2 on the truncated graph. At every time ‖Φ‖≤2 and ‖PΦ‖≤66. Indeed the forward spatial splitting is isometric before restriction and intertwines the first derivative on matched packets. The reversed splitting on the reflected extension has the same bound because reflection changes the derivative sign, static mixers are unitary and the reflection multiplier has modulus ≤1. Both incident and reflected spectra have |k|≤33. These estimates also hold with an untouched auxiliary space. Applying the preceding forced estimate to Φ and passing to the limit bounds the change in click amplitudes starting from Φ(−T) by

    D = ∫ [(132‖a‖∞ + 2‖∂ₓa‖∞ + 2‖a‖∞²)/64 + 2‖V‖∞] dt.

For the projected forward input add 2b, b=4·10⁻⁸, because each evolution is contractive and the initial return norm is ≤b by MCW3. This avoids a derivative assumption on the abruptly projected packet. Compare on ideal forward inputs first; admission and ramp errors transfer once by contraction through the perturbed instrument.

For a real smooth edge-interior gauge χ zero initially, (a,V)→(a+∂ₓχ,V−∂ₜχ) multiplies the solution by exp(iχ), unchanged at the terminals. To justify this also for the limiting map, multiply each step trajectory by exp(iχ(t)). The resulting generator differs from the step approximation of the transformed coefficients by O(mesh) from the common graph domain to L². Multiplication is uniformly bounded on that domain by the product rule. The same forced estimate gives equality of output limits by density. One may therefore minimize D over such gauges. In particular a pure gauge can have arbitrarily large raw coefficients with zero output change. The electric field −∂ₜa−∂ₓV is invariant. The bound is sufficient, not a lower bound on response.

## TFA3 · CONDITIONAL · Nonzero electromotive force during transit

On a unit interior subinterval of one label guide (total length 20π, padding boundaries taken as identity connections), set V=0 and a=4·10⁻⁸ sin²(πx) sin²(π(t−t₀)/2) on local 0≤x≤1 and 0≤t−t₀≤2 within the observation interval, zero elsewhere. Use a different unperturbed path to close the contour. Its additional circulation is half the peak coefficient times the temporal envelope. Its negative derivative is a nonzero electromotive force during the ramps. The temporal envelope integrates to one and the spatial derivative of the unit envelope is bounded by π. The [receipt](experiments/action.txt) bounds D below 10⁻⁷. This example is a graph connection, without a Maxwell or material realization.

For arbitrary allowed disturbances with D≤10⁻⁷ per signal and all other rails unchanged, telescope the two projected forward maps. For complete events the squared norm changes by at most 4(D_max+2b)≤720 ppb. Together with the static allowance below three ppm this fits the four ppm used in AFG. Use exact RDP transpose matching and DCL3's reallocated curvature budget. Thus under [AFG1–2](../phase-555-adaptive-flux-guard/FINAL-MEMO.md) assumptions the same unconditional wrong-report bound and conditional benchmark availability hold. The disturbance need not be constant during traversal. Nothing here guarantees arbitrary time-varying fields or pre-activation changes.

## OPEN

The time integral pays even for pulses where the packet is absent. Replace the uniform action by spatially localized dwell estimates and test extended fields reaching junctions.
