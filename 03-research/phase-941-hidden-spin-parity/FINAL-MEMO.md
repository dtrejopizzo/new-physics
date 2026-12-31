# CLOSED · A common hidden spin sign replaces a known spin input

## Record check

[940](../phase-940-spin-assisted-rail-reset/) assumes fresh spins, [939](../phase-939-same-orbital-calibration/) transfers a projection test, [937](../phase-937-blind-axis-audit/) controls a common hidden sign. Here the detector may depend on the requested setting, and the initial spins need not be independent of anything. [Search](bibliography/), [exact control](checks/parity.py), [receipt](experiments/parity.txt). Priority pending.

## HSPX1 · PROVED · Randomized experiment

Take an arbitrary normal state on the two rail qubits R, two spin qubits S and hidden von Neumann algebra H, identical before private role and setting choices. Use the score of 936, with independent pilot and rail-only encoding. Write C=√η/(2√2), η>0. Fix a common spin basis and let Z_S denote the product of the two spin Z operators, not electron number parity. Choose a rail observable O from A=XZ, B=ZX and J=YY with weights 1/4,1/4,1/2. The binary detector may be different for every O, see H and read spins, but must be identical across roles at a given O. It has no key or auxiliary branch label.

On data trials privately depolarize both spins with independent uniform Paulis, as in SARX1, and record detector sign. Let q be the probability of a negative report. On calibration trials dephase the two spins in the common Z basis by private random Z gates. Independently choose fair signs b₁,b₂. Flip spin i by X if b_i is negative and rotate its Z eigenbasis to the corresponding local eigenbasis of O. Swap spins and rails within each guide. Depolarize the outgoing spins exactly as on data. Let p be the probability that the detector disagrees with b₁b₂. The original spin outcomes are never supplied to the experimenter or detector as classical labels.

After the final erasure the detector is equivalent to one effect F_O on R and H for negative output. For analysis only, condition on the two original spin Z outcomes s₁,s₂, with σ=s₁s₂. On data this virtual conditioning is valid because the original spins are traced out. On calibration it is valid by dephasing. The same conditional rail-environment state therefore enters the two branches before replacement. On calibration the new rail eigenvalues b_i s_i are independent fair signs. Its ideal target for comparison is σO, since its eigenvalue is b₁b₂. The original rails are erased. Thus, conditionally, this is exactly the product probe of 939 for the negative projector of σO, of rank two. This reduction does not require conditioning to be operationally accessible.

## HSPX2 · PROVED · Soundness without a polarization bound

Let q₀ be the original probability that a measurement of O disagrees with Z_S, averaged over settings. Apply SOAX1 conditional on the spin outcomes and setting, then use the weighted Euclidean triangle inequality. This yields

    √q₀ ≤ √q + √(8p).

With W=(A+B+2J)/4 on rails, 1−2q₀=⟨W Z_S⟩. The operator identity |W|=I/2+(A+B)/4 gives

    (⟨A⟩+⟨B⟩)/2 ≥ 1−4q₀.
    S_rail/C ≥ max(0,1−4(√q+√(8p))²).

The score bound uses the fixed graph decoder in 933. The complementary orbital gain is bounded by C minus the certified rail score, by 936. A signed lower bound above 1/2 also excludes separable rail reductions. These conclusions tolerate arbitrary initial spin-rail entanglement and arbitrary H. They require ideal trusted preprocessing; an implementation allowance is given below.

Two settings would not suffice for these statistics. Mix G with Z⊗Z applied to G in equal proportions, correlating the branches with a perfectly readable hidden sign σ=+1,−1 respectively and the same spin parity. Let the detector report σ times the measured O. For O=A,B both p and q vanish. The rail harmonic vanishes by the opposite contrasts and blind marginals. J has eigenvalue +1 on both, so the third setting exposes the sign reversal.

## HSPX3 · PROVED · When can a detector pass calibration?

Define positive subnormalized hidden functionals ω_± by weighting the state with the two Z_S sector projections and restricting to H. Put Δ=ω_+−ω_−. Over all detectors in the stated model the minimum calibration disagreement alone is exactly

    p_min=(1−||Δ||)/2.

For a Hermitian detector sign contraction D on R and H, the expected mask times report is Δ(K), K=Tr_R[(O⊗I)D]/4, by averaging the uniformly masked product eigenstates. K is a Hermitian contraction by diagonal compression in the O basis. Every such K occurs via D=O⊗K. The norm of a Hermitian functional is its supremum on Hermitian contractions by taking the real part after phase rotation; the maximum exists by normality and ultraweak compactness. This proves the formula. It need not minimize q simultaneously.

An independent maximally mixed pair has Δ=0, so no detector beats chance on this calibration. However an equal incoherent mixture of ↑↑ and ↓↓ independent of the rails has two maximally mixed individual spins and Δ of norm one. With G and the ideal O detector both tests then pass exactly. Perfect joint passage requires the negative branch to be absent, since W has minimum −1/2. Thus distinguish perfect calibration from joint success. In fact, writing π_- for the original negative spin-parity weight, 1−2q₀≤1−π_-/2, hence π_-≤4q₀. A maximally mixed pair permits perfect calibration with an accessible parity flag but forces q₀≥1/8. The audit can abstain on unsuitable sources. It does not manufacture a usable reference from a completely random pair.

## HSPX4 · PROVED · Conditional physical schedule

For each key the entire calibration transformation on each guide is one four-dimensional charge-preserving unitary. The same is true of spin erasure on data trials. Any four eigenphases have a circular gap ≥π/2. Center the complementary arc to obtain a logarithm of norm ≤3π/4 up to an irrelevant global phase. Thus the 940 localized generator and its peak and slew estimates apply to either role, assuming the same internal-mode control resource. If the rms purification-vector errors across the two ensembles of keys are at most e_c and e_d, the same square-root effect argument as SARX2 gives

    √q₀ ≤ √q_obs + e_d + √8 (√p_obs + e_c).

For the smooth midpoint class of 940 use the rigid translation comparison on both roles with d-dimensional spectator replaced by any spectator Hilbert space (the derivative bounds are vector norms). Ideal free translation acts on H identically across roles. For K=40000, exact control profiles, a unit slot and each demodulated pure second derivative norm ≤8 give e_c=e_d=0.0002 as in 940. No fresh spin preparation is counted. Spin-independent rigid transport and a trusted common axis for the gates are still assumed.

Under independent identical preparations take 20000 calibration and 20000 data-sign trials, reserving 60000 angle trials. Passing at most 3 mask disagreements and 20 data negatives gives p_obs<0.0012 and q_obs<0.003 except for a false-certification probability below 10^(−6) by SOAX4. Count misses adversely with the same binary fallback. Then √q₀<0.155 and the certified score exceeds 0.90 C. These are conditional implications, not experimental observations. No coverage test is included in this allocation. The exact algebraic theorem needs no smoothness if preprocessing is trusted directly.

Next ask whether arbitrary unknown spin signs can be used without near-deterministic parity by probing multiple spin components or reading an independently protected parity label.
