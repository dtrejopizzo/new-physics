# CLOSED · How much synchronized side information is necessary?

## Record check

[929](../phase-929-blind-bypass-orbits/) allows an unlabelled law. Here the path phase can vary arbitrarily but a simultaneous neutral monitor carries a specified conditional state. [926](../phase-926-slew-aperture-loader/) sets the collection scale. [Search](bibliography/), [exact controls](checks/monitor.py), [receipt](experiments/monitor.txt). Priority pending.

## ENMX1 · PROVED · Tag budget

Use [927](../phase-927-paid-transfer-tomography/) with the following explicit restrictions. T is stationary, closed under overall phase in the allowed class, ||T||²≤η≤1/2. A known normalized finite-time-moment pilot f satisfies ||Tf||≥c√η with public c>0. Assume η at least inverse polynomial in d. Keep the inverse promise, vacuum loss and the 924 aligned reference. Each dedicated calibration call carries exactly one electron total in signal and bypass. Bypass phase φ can vary arbitrarily from slot to slot, fixed before private settings. No phase labels or access to lost modes. Data are independent source shots without the bypass. A tagged call additionally supplies one independent dual-rail electron conditional on the same φ, with density

    τ_φ = (I + v cos φ X + v sin φ Y)/2,   0<v≤1.

Visibility v is known. This is a physical assumption about common path noise and alignment. For example a balanced rail superposition with the same phase action and an independent random sign flip of probability (1−v)/2 gives this state. The monitor is not a second freely programmable channel use. Slots are single-pass and tagging is selected before the call.

For target expected source half trace distance O(1/d), the necessary and sufficient number of tagged calls is of order

    d²/(η v²).

Sufficiency also spends exp(O(d log(d+1))) ordinary pilot calls on the projective transfer and exp(O(d² log(d+1))) data shots. The converse grants unlimited ordinary calls and collective adaptive processing. Count one extra monitor electron per tagged call. For fixed v these costs fit the previous asymptotic total by reducing the design constant in d. For vanishing v one must budget the displayed term explicitly.

For the 926 cell loader followed by arbitrary unknown unitary output mixing, η=κ² h^(2r+1) is an upper bound. Take f=s₁. The squared output norm divided by η is the sum of squared projections of Rf on normalized cell bumps. By uniform continuity, each coefficient is √h times the center value times ∫ψ plus o(√h) uniformly. The limit is (∫ψ)² ||Rf||²>0 by Riemann sums and Rf(0)≠0. Since m is proportional to d this gives d⁵/v² for direct slew and d⁷/v² for the one-pole command. These are tag costs for these loaders, not universal minima over redesigned ports. Arbitrary upstream mixing need not satisfy the bright pilot assumption.

## ENMX2 · PROVED · Two quadratures suffice

Learn T_hat≈exp(iβ)T by BHTX2 of [928](../phase-928-bypass-harmonic-identifiability/), ignoring the bypass at detection. The unknown phases do not affect this fit. Use operator error δ as small as exp(−C d log(d+1)) and failure probability ≤1/d. Set y=T_hat f/||T_hat f||, with arbitrary fallback. Then z=⟨y,Tf⟩ differs from exp(−iβ)||T_hat f|| by ≤δ and |z|≥c√η−2δ.

On a fresh tagged call send equal amplitudes through f and the bypass. A private uniform choice of two interference quadratures on y and the bypass gives a complex score of modulus ≤2 with conditional mean z exp(−iφ) by doubling the selected signed difference and applying the corresponding factor 1 or i. Independently measure monitor X or Y uniformly, returning twice the sign times 1 or i. Its mean is v exp(iφ). The product has mean vz for every phase and modulus ≤4. These are commuting measurements on distinct rails. With P tags the mean absolute deviation of the average is ≤4/√P by conditional independence. Normalize to unit modulus (arbitrary at zero). The expected chord error from exp(−iβ) is O_c((δ+1/(v√P))/√η) by the radial normalization inequality.

Multiply the fitted transfer by this phase estimate. As in BHTX3, move the remaining scalar into the source before inversion, leaving only δ in the ill-conditioned fit. The rotation penalty is bounded by M times the electron chord since the pair chord is at most twice that chord. This gives the claimed upper cost. The distribution of the common phase need never be estimated.

## ENMX3 · PROVED · Adaptive lower bound

Randomize all phases independently uniformly, a prior on the allowed sequences. Compare transfer T_θ=exp(iθ)T with the oppositely rotated source of BHTX1. All data and untagged pilot channels are then θ-independent. For a tagged channel order the surviving output by transmitted and bypass paths. Averaging the monitor leaves diagonal path blocks tensored with I/2. The cross block from transmitted ket and bypass bra gains exp(iθ) v |1⟩⟨0|/2, since the bypass contributes exp(−iφ). The loss has vacuum output and monitor I/2. Thus the channel is a half mixture of two flagged branches: the coherent path pair (transmitted with monitor 1, bypass with monitor 0) with cross visibility v, and the complementary pair fully dephased. Flags for losses may be retained. This follows directly on arbitrary path matrix units, hence also with auxiliary systems.

We exhibit a differentiable isometry W_θ for the channel with W* W'=0 and ||W'||²≤8ηv². For 0<v≤1/2, dilate the coherent branch by attaching unit environment vectors e_T=v e_B+√(1−v²) f₀ and e_B to the surviving paths, with f₀ perpendicular to e_B. Include exp(iθ) on T. For loss use the orthogonal vacuum branch and environment amplitude (I−T*T)^(1/2) on transmitted input, independent of θ. Apply exp(−iθ H) to the surviving environment, H=|f₀⟩⟨f₀|/(1−v²). This leaves e_B fixed. Since ⟨H⟩ on e_T equals one, the derivative overlap vanishes, and the derivative squared norm is bounded by η v²/(1−v²) from the variance of H. The dephased branch can be constant. Use orthogonal environment flags to combine isometries with weights 1/√2 and discard unused flags.

For v>1/2 grant the noiseless T_θ channel on the signal with identity bypass. The noisy experiment is fixed postprocessing by random bypass phase and monitor attachment. Write A=T*T. Keep the surviving phase and multiply the lost environment amplitude √(I−A) by exp(−iθ A(I−A)^(−1)). The derivative overlap cancels iA, and the squared derivative operator on the input is A+A²(I−A)^(−1)=A(I−A)^(−1)≤2η I. This proves the stated bound also at v=1.

Purify all processing, retaining classical histories coherently with orthogonal outcome flags. Applying W to a differentiable input vector adds at most 8ηv² to the squared derivative norm since the two derivative terms have zero inner product by W*W'=0. This also holds for conditional controls, weighted by the probability of calling the tagged channel. Fixed maps add nothing. One may group arbitrary parameter-independent calls between successive tagged calls and pad to P. Thus the final trace distance between parameters 0 and θ is ≤|θ|√(8Pηv²) by integrating purification speed. The vacuum/pair witnesses of 928 have distance 2√(p(1−p)) |sin θ|. Taking θ=min(π/4,1/(2√(8Pηv²))) gives a lower risk of order min(1,1/(v√(Pη))) by the common-mass argument. For zero tags take θ=π/4. This proves necessity for arbitrarily sophisticated pilot readout, subject to the stated path resource.

## ENMX4 · NO-GO · One fixed binary monitor setting

If the monitor is irreversibly reduced to the same two-outcome POVM before any joint operations, its outcome probability is a constant plus a linear functional of (cos φ,sin φ). Choose two opposite phases perpendicular to that functional, equally likely independently per slot. Both give the same outcome distribution. The resulting first harmonic vanishes even conditional on that bit, so all averaged pilot channels lose the global transfer phase. The PTTX4 source pair again gives a constant floor. This is a minimax obstruction to a single fixed binary setting, not to a randomized setting recorded with its outcome. Nor is it evidence of contextuality: ENMX2 uses only conditional product statistics.

Next test common-phase mismatch between the two rails and the bypass, including whether causally delayed monitoring can supply the required correlation.
