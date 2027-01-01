# Direct conditional pair addition and the observable excess kernel

## Record check
[2308](../phase-2308-centered-sea/LAW.md) deliberately separated source and sea. Here particle addition acts on the occupied rails. Retain the [2306](../phase-2306-blind-gain/LAW.md) drift contract and [2307](../phase-2307-sea-phase-calibration/LAW.md) profile assumptions. [Screen](bibliography/) is incomplete. The preparation norm restriction is explicit and tested below.

## HP2309A · CONDITIONAL · A preparation instrument
The two independent gauge-invariant quasifree rails have fixed unknown occupation multipliers C_j in the centered class of 2308A. Require C_j≤1/2 on positive frequencies, including thermal populations at the specified origin. Write H_j=I−C_j, H=H₁⊗H₂. The intended source parameter ρ=Σ p_l |ψ_l><ψ_l| obeys the positive-frequency energy and aperture bounds of 2295A. It describes the preparation, not a separate input copy. Use a countable ensemble with Σ p_l (Σ_k s_lk)²≤4 where s_lk are Schmidt coefficients of normalized ψ_l. For ψ=Σ s_k u_k⊗v_k define

    Aψ = Σ s_k a₁†(u_k) a₂†(v_k).

The series converges in CAR norm by absolute summability and is the continuous extension of the bilinear creation map in the projective tensor norm. Apply unobserved success Kraus operators √p_l Aψ_l/2 and failure operator (I−Σ p_l Aψ_l* Aψ_l/4)^(1/2). Norm convergence and positivity follow from ||Aψ||≤Σ s_k and the assumed bound. The only source-side record is a perfect success flag Y. This even instrument is an explicit CP model, not a synthesized Coulomb Hamiltonian. In each matched block count one attempt and one independent blank. Ignore all failure outputs except the flag. No retries or free good copies. The preparation and occupations are stationary; scalar detector drift remains allowed.

## HP2309B · PROVED · Flag versus excess
Write n_v=a†(v)a(v) for a possibly subnormalized capture vector v and μ_v=⟨v,Cv⟩. The quasifree four-field expansion gives

    ω(a(u) n_v a†(u')) = ⟨u,H_j u'⟩ μ_v + ⟨u,H_j v⟩⟨v,H_j u'⟩.

Indeed the adjacent contraction gives the second term, the outer contraction the first, and anomalous contractions vanish. For the identity observable only the outer contraction remains. For even local observables the two rail expansions multiply without a sign (moving each outer rail field over an even number of other-rail fields). Extend finite expansions by A's norm convergence. Consequently

    Pr(Y=1) = Tr(ρH)/4 ∈ [1/16,1/4],
    E[Y (X₁−B₁)(X₂−B₂)] = η₁η₂ ⟨v₁⊗v₂,HρH v₁⊗v₂⟩/4.

Here X_j is the attempted terminal bit, B_j its blank, efficiencies thin independently, and v_j includes the profile and capture attenuation but not efficiency. The identity follows by subtracting the blank mean in each rail under the unnormalized success functional. The observed product is an excess coincidence, not the conditional covariance about the successful ensemble's own mean. In particular, for a single occupied-mode pair with hole probabilities h,k and unit detection, the flag has probability hk/4 and the weighted contrast is h²k²/4. Dividing by successes alone would not remove the second filter.

## HP2309C · PROVED · Uniform transmission
Let Q restrict both time variables to the unit aperture. The target is

    R_H=Q HρH Q*,     τ_H=R_H / Tr R_H.

On the positive quadrant H is between 1/4 and 1, hence ||H−5I/8||≤3/8 there. By the Hilbert-Schmidt triangle inequality

    √Tr R_H ≥ (5/8)||Q√ρ||₂ − 3/8 ≥ (5/√2−3)/8 >0.

The positive multiplier commutes with the two frequency operators and is contractive, so the unnormalized squared derivative moment is at most B before restriction. This proof uses the original pair transmission floor, not independence of its orbitals. A different lower bound on hole availability would require rechecking the strict inequality.

## HP2309D · PROVED · All-attempt upper bound
Use the blank bits, irrespective of the flag, for the 2308 calibration group, with sea prefactor one in place of 1−q. The hypotheses there hold for these fixed centered occupations. Use four times the flag-weighted product in B on the remaining blocks. The second moment bound of 2301D survives: the projection effects on two orthogonal rails have product norm bounded by ||v₁||²||v₂||², including on any conditional state. Mixed signal-blank terms satisfy the same bound by independence. Multiplication by the flag never requires dividing by a small random count. Thus the rounded polarized estimator has the same order of noise per attempted block.

The mean identity in B replaces the original matrix by R_H throughout 2306C–E. No commutation between the profile, aperture and hole filters is used: the drive profile multiplies the already restricted excess. C supplies a known floor for the common reference after allowing for the lower profile modulus and choosing a sufficiently fine fixed hat mesh. The upper gradient bound and weak product rule still apply. Hence 2307E and 2308E give expected half trace error O(n^−1/10) for τ_H with n attempts and n blanks, including O(n^(4/5)) calibration blocks. The 2304G preset count O(log log n) plus one calibration setting suffices. These bounds concern the normalized excess only.

## HP2309E · PROVED · Converse check
At zero temperature H is identity on the source space. The success probability is the constant 1/4, and success adds the source to the occupied negative sector without overlap. Equivalently B and its one-bit expansion give exactly the clean added-pair terminal laws conditional on success. Failure supplies no parameter information under A. The 2301F family lies in the preparation class because its Schmidt sum is at most 1+√m/(4000m)<2. Thus 2301G–H apply with no larger Fisher trace, and the minimax order is sharp over this thermal class including the step.

The 2305D menu family also qualifies: the baseline contributes at most one to the squared-sum budget, and the r unnormalized components together contribute at most (a+b√j)² since each low vector is product and each high unitary vector has Schmidt sum √j. This is less than one with the constants there. The same preset converse therefore holds. Neither argument gives a fixed strictly positive temperature converse.

## HP2309F · NO-GO · Energy cannot replace the norm condition
Take g of 2295D on both rails. In a fixed positive band (0,1) choose m orthonormal orbitals orthogonal to g on the line. Put Φ_m=Σ u_k⊗u_k/√m and ψ_m=√(1−ε²)g⊗g+εΦ_m with ε=1/20. The pair derivative norm is at most 10+ε√2 and the aperture norm at least √(1−ε²)·13/15−ε>1/√2 since the one-rail mass equals 2 arctan(5)/π>13/15, and this mass is the pair aperture norm.

In the finite-mode CAR representation put the g modes in vacuum and each matched u pair in the equal superposition of empty and paired. The commuting even pair creators each have expectation 1/2 with phases chosen in creation order. Thus ||Aψ_m||≥ε√m/2. No universal nonzero prefactor turns every such creation operator into a contraction under the 2295 source bounds alone. This does not preclude other injection instruments.

## HP2309G · NUMERICAL · Finite control
The [check](checks/control.py) compares all matrix elements of the success and centered observations on two modes per rail with exact rational Fock-space operations. It includes off-diagonal source terms and nonuniform occupation. It is a sign and normalization check only.

## HP2309H · OPEN · Next target
Does the finite-aperture record permit stable recovery of the unfiltered QρQ* when the hole multiplier is separately known? The identity H≥1/4 on positive frequencies gives a bounded inverse on the line. It does not commute with Q. This distinction must be resolved before claiming recovery of the injected packet.
