# CLOSED · What the sensor can distinguish about its bath
## Record check
[Screen](bibliography/). Reopen [1685 D](../phase-1685-switch-frame/FINAL-MEMO.md) by switching the bath frame instead of factoring a memory sign. The two-gap correlation, four-gap inversion and exceptional iid test were chosen during analysis. Priority OPEN.

## RE1686A · PROVED · Exact operational equivalence
Take a separable bath, involution Z=Z*, unitary A, controlled phase diag(I,Z) after the bath rotation, and independent discarded bath Z monitoring with probability δ after each gap. This monitoring is the channel D_δ mixing identity and conjugation by Z with weights 1−δ/2 and δ/2. Use the stationary fair switch b_t of 1684 with independent XOR increments of probability p≤1/2. Rotation t is Z^{b_t} A Z^{b_t}. The initial bath is independent of the switch. Only the memory and electronic systems are accessible.

Transform the state after gap t by bath conjugation with Z^{b_t}. This commutes through both controlled phase and monitoring as well as every accessible instrument, including each outcome map separately. For t≥2 the transformed rotation is A preceded by Z to power b_t XOR b_{t−1}. Those increments are independent of the preceding transformed history. For the first gap simply twirl the initial bath by D_1 since the first bit is fair. Thus the entire transformed process has fixed A and, between consecutive controlled interactions, combined monitoring
    D_d = D_{2p} D_δ,     1−d=(1−2p)(1−δ).
The extra dephasing can be moved to the end of the preceding gap since it acts on the bath alone. After the last gap bath-only trace preservation suffices. This proves equality of all adaptive transcript laws, including coherent accessible ancillas, with the fixed model initialized by the twirl. It does not give the controller the switch path. For a fixed initial state the twirl is the same for all p,δ. In particular no record can separate pairs with the same d.

## RE1686B · PROVED · Reading law for reflected continuous bands
Assume additionally ZAZ=A*. On the rotation fibers of [1682](../phase-1682-spectral-monitor/FINAL-MEMO.md) the pair is θ and −θ, giving arbitrary separations modulo π, with a prescribed center. For the continuous calibrated square and the one-qubit resource model of 1681, minimax over independent normal initial bath states, the optimal binary reading order for O(1/n) risk is
    Θ(log n + nd ‖[Z,A*ZA]‖²/4).
Use A and 1682 B–C with a known upper envelope of the effective loss within a constant factor. The initial twirl does not spoil the converse: the spectral set of sin²(2θ) above half its essential maximum is invariant under Z. A normalized vector there stays supported there after twirling, and the uniform conditional Fisher bound applies. Zero loss uses the silent-line floor. This order result is for reflected bands. It does not replace the translated-band problem by a claim of angular universality.

## RE1686C · PROVED · Resolving a known translated pair
Now fix two known real rotation angles θ₀,θ₁ modulo π. Unknown p and δ are constant over runs. Identifiability here means from exact accessible record laws, with any initial spin independent of the stationary fair switch. Define c_i=cos(2θ_i), s_i=sin(2θ_i), bars as the equal mean and Δ as half the difference, and r=1−2p.

Prepare memory +X, idle for two gaps, read X. Conditional on the angle path the sign mean is c at the second gap, for every incoming spin. Indeed use the discarded-monitoring sign representation of A. The two bath paths have factors Z^{e_j}A_j and Z^{1 XOR e_j}A_j, with e_j independent Bernoulli(δ/2). The relative matrix is a real rotation since the determinants agree. Its Hermitian part is its cosine times identity. Moving reflections to the right shows the first angles cancel and the difference is ±2θ at the second gap. Repeat on the next two gaps after resetting the memory. Conditional means still hold after the first outcome, so the product mean is
    P = E[c_{b₂} c_{b₄}] = bar(c)² + Δc² r².
The last equality follows from two independent increments. Hence if c₀≠c₁ the nonnegative r is determined even with unknown monitoring.

On a separate preparation use the four-gap X echo of 1677, with paths 0011 and 1100. Again the relative matrix is a rotation. In the signed angle sums only suffixes of odd length differ, at positions 2 and 4. Their relative signs oppose for e₂=e₃ and agree otherwise. The cosine is c_{b₂}c_{b₄}+(−1)^{e₂ XOR e₃}s_{b₂}s_{b₄}. Thus the mean is
    E_echo = P + (1−δ)² S,     S = bar(s)² + Δs² r².
For S>0 this determines δ by the nonnegative square root. [Exact checks](experiments/local.txt) cover all four-bit switch and noise histories for four rational rotation pairs. The probes cost two binary readings for P and one for the echo per repetition, each using four idle gaps. No finite-sample precision guarantee or free calibration is assumed.

## RE1686D · PROVED · Classification of the exceptional records
For unequal c values and S=0, δ is invisible to every allowed record. If r>0 both s values vanish, so both rotations are signed permutations of the Z basis. Off-diagonal bath blocks never feed diagonal ones. If r=0 each fresh independent rotation averages the bath X,Z plane to the scalar bar(c) times identity on that plane because bar(s)=0, and fixes Y. Thus diagonal and off-diagonal bath spaces again evolve separately. Controlled phase, accessible instruments and discarded monitoring respect the separation, and monitoring fixes the diagonal part. Only that part contributes to any transcript.

If c values agree, angles coincide or are negatives modulo π. Coincident rotations hide p entirely. The echo determines δ when the common sine is nonzero, otherwise neither parameter appears. For distinct reflected rotations the common cosine and opposite nonzero sines give E_echo=c₀²+s₀²(1−d)², so d is identifiable and A proves it exhausts parameter dependence. Thus the joint parameter map is globally injective exactly when c values differ and bar(s)≠0. This criterion assumes known angles and the specified memory access. It is not a lower bound for arbitrary instruments with direct access to the bath.

Next price continuous-source reconstruction away from reflection symmetry, where the two probes identify noise parameters but do not yet imply an optimal signal schedule. Interacting physical realization and all gates OPEN.
