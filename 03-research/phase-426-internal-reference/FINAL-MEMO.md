# CLOSED · Two internal registration signals

## Record check

[425-1](../phase-425-exchange-scores/FINAL-MEMO.md) reopens for joint registration. [Search](bibliography/). Priority OPEN. The squared unit-phasor correction and energy guard were added during the derivation. No laboratory records were fitted.

## IRG1 · PROVED · Reference observables

Keep XSC1–3 including independent isolated pairs, known d=9/4, β=4/9 and nominal e₀, uniform unknown efficiencies ≥.8 per detector and centered independent time jitter of RMS ≤.002. Add fixed reporting offsets t in [−1,1] in units T and βr with |r|≤1/8 in units Δ. Positive offsets add to the coordinates. The energy error is a common translation before digitization. Extend each nominal band by one cell of width β/8 at both ends. The three extended bands are disjoint. Keep the correct band label and allow stationary independent-trial cell corruption with probability ≤.001 conditional on band and retention, within the ten cells of that band. The reported time gate is as in XSC2. Detector scales, packet width, delay and approximate registration remain input information.

Let ν=β/4, δ=2ν. Before time clipping and jitter the time transform at ν for every band is

    C exp(−2πiνt),   C=(3/4)(1−i)/2.

Only the constant harmonic contributes because β<1/2, and the two translated slots give the factor (1−i)/2. Average the XSC2 midpoint-corrected V(ν)/C on m pilot coincidences, calling the result Z. Estimate c_t=exp(−2πiδt) by the square of the unit phase of Z, using phase one at zero. For |u|=1,

    |phase(Z)²−u²| ≤ 2|Z−u|.

Indeed the left side is twice the absolute sine of the angle and distance to the line through Z bounds that sine from above by |Z−u|. The zero case is immediate. This avoids phase unwrapping for orbit loss.

The full-line split energy law given k is uniform in its band. In EXI2 the interference integrates to zero since the envelope transform vanishes at zero by orthogonality and at every other integer by support. The signed edge variable J, +1 in the upper extension, −1 in the lower extension and zero inside, thus has mean r and second moment |r| before time truncation and corruption. Use its empirical mean to estimate c_e=exp(2πir) by exp(2πi mean J). In the reconstruction, evaluate U on all ten cell centers. The two extra centers fold periodically to the opposite edge of the original grid since dβ=1. For any shift the integral against each energy harmonic in EXI2 spans exactly one period. Changing variables to reported energy thus preserves the XSC2 midpoint correction and multiplies both exchange means by c_e. No incident state knowledge enters either pilot.

## IRG2 · PROVED · Calibration error without additional pairs

Use XSC2's τ with L=R−2 to allow the unknown clock shift in addition to one unit for the jitter tail. This remains a band-uniform bound. Write r_b(f,N,I) for XSC3's RMS expression with amplitude b, frequency bound f, N observations and exchange flag I. Then the RMS phasor errors obey

    e_t = 2 r_{4√2/3}(ν,m,0),
    e_e = 2π √{ [1/(8(1−τ))+.001]/m + [9τ/(8(1−τ))+.002]² }

as upper bounds. The first follows by IRG1 and the XSC2 alias calculation. For the second, dropping a τ fraction changes the conditional mean by at most τ(1+|r|)/(1−τ) and the second moment is at most |r|/(1−τ) before corruption. Corruption changes these by at most .002 and .001 respectively. Apply the chord bound for the exponential. Dependence between the two pilots is permitted.

Of the first 15000 retained marks use m=5000 for both pilots and n=10000 for estimation. Condition on obtaining enough marks as in XSC3. Multiply both h scores by the conjugate of the estimated c_e c_t and multiply v by the conjugate of estimated c_t. Leave s unchanged. Use the XSC1 row rule and density projection. With true corrections the remaining upper entries are rotated by exp(−2πit) for the adjacent entries and its square for the outer entry. This is precisely one allowed band ramp.

For fixed pilots compare first against ideal untruncated noiseless means with those same pilot corrections. Let γ be the residual unit exchange factor after removing the target ramp. It differs from one in RMS by at most e_t+e_e. In each band, the ideal normalized adjacent row products A,B undergo the map

    (A+iB,A−iB) → (γ(A+iB),conjugate(γ)(A−iB)).

The transformation to these coordinates divided by √2 is unitary. Positivity gives |ρ_ki|²≤p_k p_i, hence |A|²+|B|²≤p₁(p₀+p₂)≤1/4. The row decision can duplicate one error into two adjacent entries, costing at most √2. The Hermitian squared error for these entries is therefore at most |γ−1|². The outer coherence has modulus ≤1/2 and contributes at most half the squared clock phasor error. Mixing over k preserves this bound by convexity.

For the remaining noise about these pilot-dependent means the XSC3 calculation still applies. The pilot multipliers have modulus one and the rotated normalized A,B means still have modulus ≤1/2. The conditional time law is independent of k even after the common time shift, so the diagonal is unbiased. Apply the RMS triangle before nonexpansive projection. With r_A,r_s,r_v evaluated at n as in XSC3, the final expected squared orbit risk is at most

    [√(1/n+2(r_A²+(r_A+r_s)²+r_v²)) + √((e_t+e_e)²+e_t²/2)]² + 2/(2.7)^12.

The [rational check](checks/pilot.py) verifies the count tail and 65 exact edge cases. The [receipt](experiments/pilot.txt) lists R, risk, estimation RMS and both phasor RMS bounds rounded up in millionths. At 50000 pairs R=48 gives .105228 and R=64 gives .087535. The latter requires a reported aperture 130.25T, 1563 time cells and 30 energy cells, plus null. At R=32 the bound .158866 is inconclusive against the design target .125. This is not the absolute-frame guarantee of XSC3 and .125 is not a lower bound on this changed experiment.

## IRG3 · NO-GO · Removing all energy registration

If an unknown translation can differ by one full band spacing, prepare a density supported solely on band zero with shift +1 or solely on band one with shift zero, with the same clock. Both reported energy and time laws agree in the mixed-arm experiment. Indeed raising the actual band by one multiplies each time row by exp(−2πiu), while the delayed column picks up exp(2πid) in both rows at matched energies. Thus determinant moduli agree. The two diagonal projectors have squared orbit distance two, forcing minimax risk at least 1/2 for these labelled targets. This argument assumes the apparatus supplies no independent band label beyond reported energy. It does not assert that the one-cell guard is optimal.

## OPEN

Can these internal references still separate instrumental drift from preparation changes when the offset varies between pairs? The fixed-delay, isolated-pair and post-jitter gate assumptions still require testing.
