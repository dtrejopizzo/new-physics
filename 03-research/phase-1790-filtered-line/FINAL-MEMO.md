# CLOSED · Nonlinear current grades and a common gapless line
## Record check
[Screen](bibliography/). Reopen [1789](../phase-1789-current-echo/) without harmonic return or a finite photon-mode count. The finite ratios below were chosen after derivation. Priority OPEN.

## FL1790A · PROVED · Only the first driven grade needs a detuning bound
Use the two filled charge sectors and excitation grading of 1789 A. Allow any charge-preserving, grade-preserving self-adjoint drift K with vacuum energy zero in each sector (subtract a common constant), nonnegative finite Hermitian blocks and eigenvalues ≥Δ>0 on grade one. Use the direct sum domain with square-summable block images. This includes the coupled drift of 1789 plus a normal-ordered single-particle correction with dispersion β j³, β>0, identical on both rails. Indeed on each determinant the extra energy relative to its filled charge vacuum is the finite sum of β times occupied cube differences from the ordered vacuum sites, nonnegative by the partition description. The two vacuum offsets agree by rail exchange. It is diagonal by grade, not assumed diagonal in current modes.

Apply the same m=1 drive θg(t)(Q₁+B), B=(a+a*)/2 with a=J_{1,1}, g=(1−cos(2πt/T))/T and |θ|≤π. Remove the commuting charge phase exactly. In the drift frame B(t) only connects adjacent grades. On vectors supported through grade h its norm is at most √(h+1) by the occupation bound. Thus the interaction Dyson series from grade h has terms bounded by |θ|^j √((h+j)!/h!)/j!. It converges also with one extra grade factor. Finite grade cutoffs converge on this core termwise, forward and backward, defining a unitary propagator by density. This uses the closed oscillator position quadrature (multiplication in the Hermite representation) and the interaction equation, without assuming a uniform relative bound against an arbitrary higher-grade drift.

For a unit vacuum-sector vector ψ, possibly entangled with spectators, put b=Bψ and use the comparison vector
    w(t)=ψ−θ g(t) exp(iKt) K₁⁻¹ b,
where the inverse acts only on grade one. It agrees with ψ at both endpoints. In (i∂−θgB(t))w the terms θg exp(iKt)b cancel. The residual norm is bounded by
    (|θ| |g'| + θ² g² √3/2)/(2Δ).
Indeed ‖b‖=1/2, and on grade one the raising and lowering outputs are orthogonal with norms bounded by √2/2 and 1/2. Integration on finite cutoffs through grade at least two and passage to the limit give final vector error
    ε=(2π+3√3 π²/8)/(ΔT).
This is a sufficient slow-pulse bound, not exact closure. It does not cover drift that mixes different total grades. The spatial gate still covers the circle and has the peak and slew prices of 1789.

## FL1790B · PROVED · A common line dominated by independent signals
Assume a classical ideal voltage source, linear parasitic branch into a vacuum matched line, and no feedback onto the gate. Use a sign pulse of voltage πℏg/e versus zero, with e the positive elementary charge. In this model a traveling voltage V has energy ∫V²/Z dt for real impedance Z. With Fourier transform G(ω)=∫g(t) exp(iωt)dt, positive-frequency Parseval and energy ℏω per photon give the coherent amplitude density
    f(ω)=√γ H(ω)G(ω)/√ω,   γ=πℏ/(Ze²),   ω>0,
up to a shared phase, where H is the leakage transfer function. A series capacitance C into Z gives magnitude ωτ/√(1+ω²τ²), τ=ZC, by the impedance divider. Only |H|≤ωτ is required. This filter acts on the unwanted outgoing branch, not the intended gate. The line is assumed conditionally coherent and independent of the electronic outputs given the settings. No arbitrary prior side channel is allowed.

Let the N incident pulses have disjoint time supports, starts t_j, and leaked amplitudes f_j=exp(iωt_j) f. For arbitrary complex coefficients c_j form h(t)=Σ c_j g(t−t_j). Even if all filtered tails overlap,
    ‖Σ c_j f_j‖² ≤ γτ² ∫₀^∞ ω |Fourier(h)|² dω
                   ≤ 2π γτ² ‖h‖₂ ‖h'‖₂
                   = d² Σ |c_j|²,    d²=2π²√3 γ (τ/T)².
The inequality uses full-line Parseval after Cauchy, retaining complex coefficients. Disjoint supports give ∫g²=3/(2T) and ∫|g'|²=2π²/T³.

Hence the linear map sending orthonormal labels e_j to f_j/d is a contraction for d>0. Append its defect square root as a second output to obtain an isometry. On bosonic Fock space apply its symmetric tensor powers in each number sector. By the exponential-vector series a coherent input maps to a product of coherent states in the two outputs. Discard the defect output. This simulates the actual shared line from independent coherent symbols of amplitudes 0 or d for every string, with the same channel. For d=0 the output is vacuum. Any collective reader can therefore be bounded on the independent symbols. Their half-distance is √(1−exp(−d²))≤d by the coherent inner product. The argument needs no spectral gap or finite volume.

## FL1790C · NO-GO · Slowness alone
If H=1 on [ω_min,1/(2T)] then |G|≥1/2 there by |exp(iωt)−1|≤ωT. The photon number is at least (γ/4) log(1/(2Tω_min)). With a sufficiently low cutoff the two coherent symbols thus become nearly orthogonal even though total pulse energy is proportional to 1/T for an unfiltered line. At zero cutoff the assumed vacuum Fock displacement is not square integrable. This is a family of finite-cutoff obstructions, not a claim about normal coherent vectors at infinite photon number. At fixed positive cutoff the argument ceases to apply when the pulse is sufficiently long.

## FL1790D · CONDITIONAL · Joint test
The recovery target is the actual electronic state including neutral excitations and hidden environment, from the reduced charge qubit. Radiation is reader leakage, not part of that target. For independently reset loop inputs the ideal comparison of 1787 A gives actual uniform trace error e_actual≤1−V+4ε by contractivity on the input and output of the ideal recovery map. At sign zero the electronic error vanishes. The reader gets charge and neutral modes but not the hidden environment. The ideal pair half-distance is V. By A and B the independent dominating experiment has half-distance D≤V+ε+d. Consequently
    e_actual ≤ 1−D+5ε+d.
This uses only half-distance ≤ε on a single actual electronic output, not a product approximation on N copies.

The numerical budget must charge all five terms unless the charge marginal is exactly preserved. Use the five-term bound even for charge-dependent excited blocks. Count 100000 private signs, accept at most 250 errors and force guesses on every miss as in 1787 B. False certification of e_actual≤.0062+5ε+d has probability below .01, since violation forces (1−D)/2>.0031. The total gate time is at least 100000 T plus preparation and reset if serial. No claim is made that coherence or isolation can be maintained for that duration.

## FL1790E · NUMERICAL · Decision
[Replay](experiments/local.txt) uses ΔT≥20000, T/τ≥100000 and γ≤300, giving uniform trace error below .0104 on the certified region. An initial budget used the three-error transfer of 1789, which assumes a common neutral displacement independent of charge. It was replaced by five for the nonlinear model. OPEN — derive attainable timing including decoherence and return currents, and test a line with back-action. No measured device parameters or priority clearance.
