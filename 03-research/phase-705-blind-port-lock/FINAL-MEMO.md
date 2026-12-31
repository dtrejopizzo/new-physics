# CLOSED · Locking without a calibrated readout multiplier

## Record check

[704-1](../phase-704-thermal-threshold/FINAL-MEMO.md) admits unknown gains and sign asymmetry. [Search](bibliography/README.md). The finite scrambling set and distortion margins were selected during analysis. At command-dependent gain deviation .0003 an exploratory bound with upper alignment factor 1.001 gave .010288 after rounding up, missing the target. This was a failed certificate, not a converse. [Exact checker](checks/blind.py) adapts 704 with [receipt](experiments/blind.txt). No priority claim.

## BPL1 · CONDITIONAL · A four-bit instrument with unknown mode efficiencies

Retain the filled source, causal loader, timing, 48-mode thermal reset, high capture and lock box of [704](../phase-704-thermal-threshold/FINAL-MEMO.md). In bin s there are two logical analyzer signs and two physical ports. Each sign has 12 modes. For each shot after loading, randomly swap the signs with probability one half, keeping the bin labels. Independently draw a common 12-mode unitary U from the 144 cyclic shifts times diagonal phase ramps (diagonal entries exp(2πi j k/12) for mode j and uniform k). Apply U within each sign. Both bins may share the same draws. Undo the sign permutation on the classical bits. Use the difference times y_s=(1,s), divide only by the commanded loading transmission η=.90 and apply the signed interpolation of 697. Retain every shot. This needs a trusted permutation, controlled phases and local classical randomness, with no extra carriers in the statistical model.

For a physical port let Q be its unknown single-particle acceptance effect with .98 I≤Q≤I and p its independent dark probability in [0,.001]. Assume vacuum attenuation followed by threshold counting as in TMR1, allowing an unknown passive eigenbasis and different efficiencies for each mode. The rate bounds there suffice mode by mode. The response can depend on history and bin and may differ between ports. It must be independent of the private routing draws and current packet conditional on the selected waveform and history. Control operations are ideal and do not introduce additional loss. The initial target f≤.001 is common and predictable before the waveform draw. Reserve the actual reset error for BPL3.

For the chosen waveform C is the background compression of TMR2, common to the two signs. Let v be one packet sign vector. Write H=U* Q U and

    J(H,C)=sqrt(H) adj(I−sqrt(H) C sqrt(H)) sqrt(H).

The click probability is a packet-independent constant plus (1−p) v* J(H,C) v by the no-click determinant of TMR2 after attenuation. Averaging the swap cancels the entire constant for each physical port separately. The effective response matrix in the sign difference is the average of (1−p)J over both ports and U. This uses only marginal click probabilities. Joint clicks need not be independent.

## BPL2 · PROVED · Unknown gain enters the restoring force

Let C₀ be the nominal thermal block of TMR3, 0≤C₀≤f I, with D=det(I−C₀)≥1−12f. Set h=12f(1−.98). For each H the determinant of I−sqrt(H) C₀ sqrt(H) lies in [D,D+h]. Indeed use det(I−AB)=det(I−BA) to place H between the two square roots of C₀. Its difference from C₀ is ordered and has trace norm at most h, so determinant monotonicity and the TMR3 Lipschitz bound apply. The inverse of the original matrix lies between I and I/(1−f). Also its adjugate is ≤I by the products of eigenvalues. Therefore

    D H ≤ J(H,C₀) ≤ U₀ H,    U₀=min(1,(D+h)/(1−f)).

The phase average cancels all off-diagonal entries of H and the shift average equalizes its diagonal. Thus its average is tr(Q) I/12. Put γ equal to the two-port average of (1−p) tr(Q)/12. The nominal effective matrix has the following scalar center and operator error bound

    g=γ(D+U₀)/2,     error ≤ [(1+h)/(1−f)−1]/2.

Here the displayed g defines the center. We have .967≤g≤1, since .98×.999×.988>.967. The actual background changes the bound by at most t+24ef, with t=(.00759+7e)² and loading error e=.0001, by TMR3's trace-norm bound and adjugate compression argument applied after attenuation.

For each bin assume there exists a predictable g_s in [.967,1] within δ=.0001 of each waveform's center g. This is automatic with δ=0 when readout parameters are fixed before waveform selection, however much they change with earlier history. The controller never needs g_s, D, p, Q or f. For setting-dependent responses the δ premise requires separate justification. The effective matrix is within

    d=[(1+h)/(1−f)−1]/2+t+24ef+δ

of g_s I. The bound does not estimate absolute detector efficiency from the record.

## BPL3 · CONDITIONAL · Risk without a scalar calibration run

The predictable g_s commutes with interpolation over the ten physical commands because it is fixed before that draw. Thus it multiplies the ideal sine restoring term separately in each bin. The alignment matrix of TMR4 now has scalar k in [.967×5/6,1] including this gain. Checking the same 48 endpoints gives μ=.241. Indeed each bin matrix is separately affine in k and normalized absolute time and its conditional average belongs to the vertex hull. The two masses lie in the same triangle. Positivity after subtracting μI is convex, and the checker verifies both diagonals and determinant. This treats gain variation as a change of convergence rate.

All other error terms of TMR4 remain valid with scalar cap G=1/η and distortion d from BPL2: factors g_s≤1 only shrink the absolute per-bin bounds. For the waveform and loading errors this follows by replacing the score multiplier in each disjoint time cell by g_s times itself. Its operator bound does not increase and it still commutes with the finite cell projection. The second moment uses only the number of clicks and remains bounded since every acceptance effect is contractive. With r=10⁻⁶, C₃=.801×15/(4×.19996)+3×.801²+.801³ and W=40/31 the checker uses

    ε=.000048+8/(7×4^7)+1.415 C₃/32³+.0001415+[2e+(.90+2e)d]/η+4Gr,
    B²=2(3/32768+W ε)²,
    V=2(WG)²(η+2e+t+48f+4×.001+2r).

The clipped update with step 1/[μ(n+1)] and β=.18 in TMR4 gives

    4[V/((1−β)μ²×50001)+B²/(β(2−β)μ²)] < .009671.

Hence energy-shift RMS is below .099 ℏ/L with 50000 signal and 50000 reference emissions and no additional scalar normalization shots. This remains conditional on the hardware envelopes, swap and phase accuracy, equilibrium and isolation assumptions. It does not pay for independent verification of those premises.

## BPL4 · NO-GO · Arbitrary waveform dependence need not preserve a lock point

Consider just the ideal signed interpolation score, unit incoming capture on the measured bins, no background or dark counts, and true and estimated coordinates zero. At slope zero the interpolator uses the central slope exactly. Its two intercepts ±A, A=1/4, have coefficients 1/(2 cos A). If both ports accept with q₊ on the positive intercept and q₋ on the negative one, the expected intercept update before the positive loading normalization is

    (q₋−q₊) tan(A)/2.

The result persists multiplied by any positive total measured mass, so unit capture is unnecessary. Even .98 and 1 give a nonzero mean at the correct parameter. Routing and scrambling cannot remove a scalar common to both outputs that tracks the chosen waveform. This counterexample concerns the score, not every possible inference method.

## OPEN

Eliminate or price trusted scrambling, test responses coupled to the waveform and quantify the timing and mismatch of the added routing operations. The required calibration of the phase line and loading map is distinct from the removed detector normalizers.
