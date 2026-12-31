# CLOSED · Temporal distortion and false coincidences

## Record check

Reopen [1189](../phase-1189-randomized-bank-controls/FINAL-MEMO.md) and [1188](../phase-1188-six-mode-control-budget/FINAL-MEMO.md) with a stationary distorted capture kernel. Extend [116 UCR1](../phase-116-uncertain-register/FINAL-MEMO.md) to coupling errors. The planned full bank frame reduces to four Alice phases because the label is uniform and the pilots cancel a common complex multiplier. See [search](bibliography/) and [receipt](experiments/channel.txt).

## CCT1190A · PROVED · A phase average for arbitrary accepted channels

Let D=4. Prepare the [1185 disk](../phase-1185-late-weyl-record/FINAL-MEMO.md) with the Alice tail multiplied by an independent uniform fourth root of unity, undoing it in Alice's measurement basis. This is an extra source capability, independent of the delayed label and compatible with the unknown common phase because diagonal rotations commute. Use it also on pilots. Give the frame to both arms without revealing the label.

Let Φ be any fixed completely positive trace-nonincreasing map from the input pair to the accepted one-per-bank sector, including unwanted electrons and losses. It must be independent of the frame, label, slot type and quadrature. Put B=|1⟩⟨0|⊗U and write

    s=Tr Φ(I)/(2D),    z_U=Tr B*Φ(B)/D,    z=average_U z_U.

Averaging the encoded map followed by decoding preserves Alice block charge: the characters 0,1,−1 are distinct modulo four. Thus the constant input contributes no off-diagonal block, and the x term remains entirely in the lower block. Acceptance has probability s. The two product settings X⊗U and Y⊗U give conditional means Re(zx/s) and Im(zx/s) after averaging U, for s>0. Bob depolarization multiplies these by the slot visibility. This also applies when phase drifts rotate x before encoding.

For a Kraus matrix K written with diagonal blocks A,H, the contribution to Dz_U is Tr U* H U A*. Hence |z_U|≤s by Hilbert–Schmidt Cauchy–Schwarz and arithmetic averaging. The difference between s and Re z_U for this matrix is the sum of the squared norms of H−UAU* and of both off-diagonal blocks, divided by 2D. In particular if ||K−pI||≤h for scalar p, this difference is at most 2h², by subtracting pI and bounding the squared difference by twice the sum of squares. For any other component of total weight b the difference is ≤2b. These are unnormalized inequalities. A stationary complex phase of z is removed by the pilot product even if unknown.

## CCT1190B · PROVED · Perturbation of the incident map

Use the normalized capture interval of 1188. Let the coupling change from β to β+u, damping matrix from γI to Γ≥0 and internal angular generator from zero to Hermitian H. Assume

    ||u||_L² ≤ 1/5000,   ∫ (||H||+||Γ−γI||/2) ≤ 1/10000.

Then the operator norm error of the incident-to-terminal map is ≤δ=1/2500. Indeed for unit input y let x be the nominal trajectory and y_out=y−β*x. Energy conservation with loss gives sup||x||≤1 and ||y_out||_L²≤1. The difference evolves with the actual homogeneous generator and forcing

    u(y+y_out)/2 − (β+u)u*x/2 − (iH+(Γ−γI)/2)x.

The actual propagator contracts, so the first and last terms cost at most ||u||_L² and the integral above. The middle term is the actual input map applied to −u*x/2, costing at most ||u||_L²/2 by passivity. This proves the claimed bound without inverse singular values. For example a normalized line time error Δτ from the programmed first-order response gives ||u||_L²≤21000|Δτ| by the 1188 derivative bound and convolution with a unit-mass exponential, for zero initial error and nonnegative actual time constant. Hence |Δτ|≤1/105000000 suffices for that error alone. This conservative tolerance concerns the response model, not a measured bandwidth.

## CCT1190C · CONDITIONAL · Stationary thermal capture

Retain the independent input model, known nominal pulse and cold loss ports of 1188. Use the five-T timing, stationary downstream unitary W with ||W−I||≤1/200 and uniform losses of 1189. Replace its randomized capture programming by the source phases in A. Assume the same actual capture map each shot. Bob depolarizes on the accepted one-particle register after the fixed loss channel, with the 1189 visibility path. Only final one-per-bank counts are retained.

Set p=0.985/2. The signal block F entering the six stored modes differs from √p I by at most δ. In particular I−FF*≥I/2. Combine all remaining columns into a row map R, so RR*=I−FF*. The normalized environmental rows (I−FF*)^(−1/2)R define six orthogonal modes independent of the signal. Their joint probability of nonvacuum is at most

    b=12(δ+10^(−9))².

Indeed before normalization each row has thermal covariance square-root norm at most δ+10^(−9) by the triangle inequality, contraction of the square root, B and the nominal 1188B total occupation bound below 10^(−18). Changes in empty loss columns contribute zero. Normalization costs at most two in squared Hilbert–Schmidt norm. Gauge invariance gives a vacuum mixture component. This is a per-shot channel decomposition, without replacing an entire run by vacuum.

On that component acceptance requires both signal particles. Before storage loss the accepted Kraus matrix is the one-per-bank compression of the exterior square of WF. Put

    r=δ(1.404+δ),   h=p/100+r,   s₀=(p−r)²−h².

Since √p<0.702, the exterior square differs from p times the exterior square of W by ≤r by telescoping. The latter differs from pI by ≤p/100. Thus the full output norm on a unit pair is at least p−r and leakage out of the bank sector is at most h in norm. Accepted probability is at least s₀. Uniform loss during the mixing wait commutes with passive mixing, and later bank loss cannot create a coincidence from two in the same bank. The vacuum branch survival factor is at least 1995/2000. Using A, including the nonvacuum branch with unrestricted accepted statistics, gives

    s ≥ η=(1−b)(1995/2000)s₀,    |z|/s ≥ 1−2(h²+b)/η.

The numerator uses survival at most one. A preliminary expression multiplied h² by a survival lower bound, which was corrected before certification.

The [rational program](checks/channel.py) gives η>0.241367 and contrast >0.999734. Use the [1187](../phase-1187-interleaved-phase-reference/FINAL-MEMO.md) estimator with that exact contrast floor times 0.999 and the same slot count and arc bound. The unknown multiplier is a fixed contraction, so the diameter assumption still holds. The normalized risk is <2.273147 versus >2.280070 for the oracle classical comparator with 0.01 bit of advance label information. The latter still sees only the original six ideal outputs, with the 1188 thermal correction. The actual distorted temporal functions can access a slightly different subspace, so this is not a converse for arbitrary reoptimized collection. Both arms use the same prepared input. No source-frame synthesis cost in energy is established.

## CCT1190D · PROVED · Matched collection converse

The comparison also holds when the classical arm receives the very same distorted six-mode register immediately after capture, before storage loss. Grant it the calibrated channel, the vacuum mixture flag of C and all 100000 signal attempts. On the vacuum branch the passive map F can be simulated by uniform independent one-particle transmission p_max=(0.702+δ)² followed by the contraction F/√p_max with fresh vacuum, by composing the row isometries. Grant the transmission flags. Only double transmission carries x since either bank alone is constant. On the other branch grant the complete source itself, from which the calibrated channel can be simulated by adjoining the conditional environment. All flags are independent of the label and parameter, and not supplied to the advance hint generator. Therefore the conditional center trace bound in 1187 is still valid with P=1/4, since p_max²+b<1/4 by the same check. The affine denominator argument is unchanged. The classical lower bound thus holds even without subtracting the nominal thermal allowance. This resolves the same-channel comparison, not arbitrary independent access to additional aperture modes.

## Next decision · OPEN

Price the source frame and test gain against reoptimized collection on the full aperture. Distortion correlated with source settings, experimental tolerances and priority remain open.
