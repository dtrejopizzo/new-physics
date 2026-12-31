# CLOSED · Continuous estimation from two passive ports

## Record check

[648-1](../phase-648-absolute-passive-gain/FINAL-MEMO.md) reopens by pricing calibration and estimating a continuous parameter. [634](../phase-634-finite-risk-gap/FINAL-MEMO.md) supplies the prior technique. [Search limits](bibliography/README.md). Schmidt extension, readout basis, tolerances and allocation selected during analysis. A conservative certificate at .92 efficiency gave .490 against .474 and was inconclusive. A preliminary .64 amplitude check failed with separately maximized factors; the proof below uses their exact sum constraint. [Rational check](checks/risk.py), [receipt](experiments/risk.txt). No priority claim.

## CPR1 · PROVED · Single-mode Fisher law

Use [647](../phase-647-passive-amplification/FINAL-MEMO.md)'s family ψ(t)=cos(t)Ω+sin(t)Φ on the sharp continuum sea. Let λ_j be the squared Schmidt coefficients of the normalized one-pair vector, so Φ is a sum of orthogonal promotions from occupied h_j to empty p_j with coefficients √λ_j. Phases are absorbed in the orbitals. Every single occupation, even on the full line, has classical Fisher information at most 4 max λ_j at every regular t.

Indeed the one-body covariance is block diagonal in those pairs, with untouched sea elsewhere. In (h_j,p_j) order each block has diagonal 1−λ sin²t, λ sin²t and real off-diagonal √λ sin t cos t by the CAR (different promotions differ in two occupations). A normalized mode samples a parameter-independent mixture of binary laws from its block components, so Cauchy–Schwarz bounds its Fisher information by the weighted average. Each block has Bloch vector r=(√λ sin 2t,0,1−2λ sin²t). On unit axis u the information is (u·r′)²/(1−(u·r)²). By Cauchy–Schwarz in I−rrᵀ this is at most

    |r′|² + (r·r′)²/(1−|r|²) = 4λ.

Here 1−|r|²=4λ(1−λ)sin⁴t and the second term is 16λ(1−λ)sin²t cos²t. At pure points use r′ perpendicular to r and the same bound on positive-probability scores; deterministic outcomes have zero ordinary derivative and regular limits obey the bound. Equality is achieved on a maximal block by choosing u along (I−rrᵀ)⁻¹r′ in the interior and along r′ at pure points with nonzero velocity. This sharpness grants arbitrary full-line modes and local design at the true t. Loss or parameter-independent postprocessing cannot increase information.

## CPR2 · PROVED · Two local occupations attain full information

Use the APG3 equal pair sum with c,d in [.23,.27], c+d=.5. Each plane eigenmode is √c h₁+√(1−c)p₁ or its d counterpart, with orthonormal occupied and empty projections after normalization. The global state has exactly one electron per such two-dimensional block relative to the unchanged spectators. In block notation it is

    cos t |hh⟩ + (sin t/√2)(|ph⟩+|hp⟩).

Choose pair ordering so the two promotions have positive coefficients. Counting the local eigenmode in each block resolves a real orthogonal basis of that block's one-electron sector, since absence identifies the perpendicular orbital there. This requires no readout of the nonlocal perpendicular orbital. The four record probabilities are squares of real amplitudes b_i(t). At t=0 all absolute amplitudes are ≥.23, and each changes by ≤|t| since the state derivative has norm one. For |t|≤.03 all four are nonzero, giving Fisher information 4Σ(b_i′)²=4. This is the unrestricted pure-state optimum: for any POVM, Cauchy–Schwarz on the effect square root bounds each squared probability derivative divided by probability by four times its derivative-vector expectation, summing to four (likewise by finite partitions). CPR1 limits any one mode to two. This is a same-source comparison, not a binary promise.

## CPR3 · PROVED · Finite calibrated minimax separation

Take |t|≤a=.03 radians. Energy is below .279 ℏ/T by APG3's pair bound (at zero it vanishes). The known source and matched plane are assumed implemented. The estimator below needs only the stated occupation bounds and sum. The two ports have fixed unknown efficiencies η_i in [.95,1], no false positives and independent Bernoulli thinning across ports and shots. Calibration uses the same loading response. N=100000 independent attempts include k=15000 double-occupied standards, leaving n=85000 live trials. Loss is N times squared error in t. The energy bound applies to live inputs; preparation and standard energies are not priced.

Lower bound: allow a single-mode receiver any mode per attempt with arbitrary classical adaptation, perfect efficiency and even knowledge of c,d. No coherent pooling. The full record Fisher information is ≤2N by CPR1 and conditional centering. Under the normalized prior cos²(πt/(2a))/a, integration by parts gives expected product of estimation error with the joint prior-record score equal to one (clip to the interval first). Conditional binary probabilities are smooth along each fixed history, zero probabilities have zero derivative, and private randomization can be conditioned upon. The prior vanishes at both endpoints and contributes π²/a². Thus worst scaled risk is ≥N/(2N+π²/a²)>.473.

Upper bound: write m_i for the ideal single-port means, m for their sum. By CPR1,

    m(t)=.5+.5 sin²t + S sin t cos t,
    S=√(2c(1−c))+√(2d(1−d)).

Concavity and the sum constraint imply |S−1.223|≤.002. Replace S by 1.223 to define m₀. Its derivative is ≥L=1.223(1−2a²)−a, and the mismatch is ≤.002a. Each m_i≤.30 by the pure-state derivative bound or trace distance to the initial vector. For ideal total count Y,

    Var(Y) ≤ E[(Y−.5)²] = .25+2 Pr(Y=2) ≤ V=.25+2(.25+.64a)².

Indeed the double amplitude has initial magnitude √(cd)≤.25 and the promoted component magnitude is ≤√((1−c)d+(1−d)c)≤.64 by Cauchy–Schwarz.

Let B_i be the observed live click average and H_i the standard average. If either H_i<.8 return zero. Otherwise project Σ B_i/H_i onto the m₀ range and invert. Put X_i=B_i−η_i m_i, D_i=H_i−η_i, ρ=.05/.95. The linear error Σ(X_i−m_i D_i)/η_i is centered with variance at most

    (V+2·.30ρ)/n + 2·.30²ρ/k.

The first term uses conditional thinning variance plus the ideal total variance, retaining port correlations. Standards are independent of live records and each other. On the good event each remainder equals (−X_i D_i+m_i D_i²)/(η_i H_i). Independence, Var(X_i)≤1/(4n) and E D_i⁴≤1/k² by integration of Hoeffding tails give combined restricted RMS at most

    2(√(ρ/(4nk))/.8 + .30/(.95·.8k)).

Add the linear RMS, remainder and mismatch before dividing by L and squaring. Charge the lower calibration tails by 8a²·2^(−600) before scaling, since 2k(.95−.8)²≥600. The receipt bounds worst scaled risk **below .440**, strictly under the single-mode lower bound. The comparison is uniform on this small continuous interval, not a global phase reconstruction result.

## OPEN

Price uncertainty in mode matching, preparation, false positives and shared memory. The competitor is one occupation per attempt, not all two-plane or signal-subspace strategies. Extend to multiparameter reconstruction and calibrated Holevo comparisons.
