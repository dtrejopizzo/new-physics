# CLOSED · A finite emitter, causal phase bank and receiver

## Record check

[282-1](../phase-282-preparation-action/FINAL-MEMO.md) reopens with propagating packets. Use [PIF1–3](../phase-274-packet-interface/FINAL-MEMO.md), [CSC1](../phase-258-causal-source/FINAL-MEMO.md) and [CRP1–2](../phase-281-contrast-robustness/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN. After design, added a causal delay interferometer to avoid assuming an exact frequency projection. The first accounting draft omitted packet variation in the second moment. The registered check includes it.

## EMR1 · PROVED · Causal source duality

Use CACT1 units of aperture T and zero one-body Hamiltonian. For any synthesized capture row K with kernel W(x)b(x), reverse time about the aperture midpoint and use source coupling −b(−x). Its homogeneous propagator from the initial endpoint is W(−x)* by the differential equation and initial condition. With the source output sign of CSC1 the emitted column is therefore b(−x)*W(−x)*. To emit K* on the original time axis, first synthesize the time-reflected capture kernel R(−x), then reverse its coupling as just described. Reflection preserves the Gram integral, action and the PIF2 peak and slew estimates (the kernel still vanishes at both ends). This is preprogrammed forward dynamics. The source scatters the incident sea as part of the unitary.

Use PIF2 packets with angular half-width 2000 and centers jΔ for j=1,2,3, Δ=600000 in units 1/T. Set δ=10⁻⁷. These are auxiliary spectral coordinates for analysis, not physical hard truncations. With J the ideal band isometry, PIF2 gives

    K*=√(1−δ) J + E,    J*E=0,    ||E||²≤e/(1−e),

since KJ=√(1−δ) I and KK*≤(1−δ)I/(1−e). Here e=3·10⁻¹⁵ bounds the fourth-derivative tail by the [check](checks/emitter.py).

Each three-mode coupler has total action below 51, peak below 210000/√T and slew below 5·10¹⁵/T^(3/2). Substitute gap 9·10⁻⁸, kernel peak 46 and Lipschitz bound 10⁸ in PIF2. These sufficient bounds are very loose.

## EMR2 · PROVED · Finite delay phase bank

Assume ideal lossless path splitters, delays and path phase shifts. Use seven ternary path digits, hence 2187 spatial modes, the other inputs independent of the source. On one digit prepare a uniform split, delay branches by 0,d,2d with d=2π/(3Δ) in aperture units, then apply the discrete Fourier transform with sign chosen to decode the band center modulo three. At offset ω from the center the correct amplitude up to phase is (1+2 cos(ωd))/3. The wrong probability is at most q=(2/3)(6.3/900)² on the band by the cosine bound. Apply the tensor product on the digits, realized by sequential layers. Label each path by majority digit with arbitrary tie breaking. Apply the desired phase to every path of its label, then undo the splitter network with all inverse delays made causal by a common 2d delay per digit. The net common delay 14d is removed by shifting the capture clock. All replicas of a phase must implement the same parameter. This assumes a parallel phase plate, with only one phase traversal per particle.

The return-port multiplier M at fixed frequency is the phase average with weights given by the squared path amplitudes, because the reverse network is the adjoint up to common delay. Wrong labels have weight at most f=35q⁴<10⁻¹⁶ by the four-error union bound on the product weights. This is coherent processing without measuring the path. Thus M is contractive and differs from the desired phase by at most 2f on each band.

For diagonal phase U the composed source-to-register matrix A=K M K* satisfies

    ||A−(1−δ)U|| ≤ 2f + 4f||E|| + ||E||² < 2·10⁻¹⁴ = ξ.

Indeed the mixed terms vanish for an ideal band multiplier by orthogonality, and only the band error enters them. No claim on spectral response outside the bands is needed.

## EMR3 · CONDITIONAL · Same physical packet link in both risk bounds

Assume independent resets with an arbitrary even state on the environmental inputs, independent of the local source and its reference. Keep the separate herald and receiver of CRP1, without side information from discarded ports. The full scattering is unitary by CSC1 and the path construction. The terminal row on all other inputs has Gram I−AA*. In singular coordinates of A this gives three independent rotation planes in the one-particle space, with possibly correlated environmental states. With λ=1−(1−δ−ξ)² every sine is at most √λ. Zero residual rows require no auxiliary mode. The parity and second derivative proof of PIF3 bounds reduced trace distance to the polar unitary by 9λ/(1−λ): the norm of the joint rotation generator is at most three times the largest angle. The polar factor differs from U by at most 2ξ/(1−δ) in operator norm by subtracting A/(1−δ) and bounding singular values. On the one-electron code this also bounds trace distance with any reference. The resulting uniform error is below ζ=.00000181. Replace other charge sectors by the usual dummy. This composition never assumes an independent sea at the *intermediate* packet output.

Retain PSA3's preparation allowance and .000239 common post-plate variation (.00018 rail bath plus .000059 other operations). Compare first with the same prepared state passed through the ideal plate, then apply PSA3. Because the packet error may depend on the switch, add 6.4ζ directly to the RMS bias and 5.2ζ to the second moment, using the score diameter and factor two for switching. The [receipt](experiments/emitter.txt) bounds integrated risk above by .000196091 rad² at 100000 attempts.

For the converse use CRP2's physical lower corner with vacuum packet environment and ideal remaining operations. The observed code map is a one-electron branch A and a complementary vacuum branch, by particle conservation. Replacing A by (1−δ)U changes the one-electron density by at most 2ξ in trace norm by telescoping contractions, including a reference. The vacuum reference block changes by at most the same amount by preservation of its total marginal.
The replacement is an ideal phase followed by input-independent erasure, so even revealing that coin preserves the separable information ceiling. Conditional total variation at most 4ξ per attempt costs at most 4ξ·100000 in the full adaptive law by conditioning at each common history. Project estimates to the radius .2 target disk, so loss is at most .16 rad². The resulting penalty is below 2·10⁻⁹ rad², leaving a floor above .000196799. This is integrated risk over the prescribed prior, not a claim of pointwise dominance.

## OPEN

Can the paths, time-bandwidth product and slew be reduced together? No claim of realistic speeds, independent access to copies of unknown external phases, resistance to path mismatch, or full implementation of the fixed code-controlled receiver is made.
