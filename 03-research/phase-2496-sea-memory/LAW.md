# A spectator changes the first informative particle sector
## Record check
[Design](DESIGN.md), [screen](bibliography/). Use [SP2492](../phase-2492-shared-phase/LAW.md), [CB2494](../phase-2494-counter-budget/LAW.md) and [FC2495](../phase-2495-full-counting/LAW.md). The new assumption is ordered coupling after uniform capture and before readout.

## SM2496A · CONDITIONAL · Continuum model
Set Q=2, R=3, l=6, k=8, d≥2. Keep the continuous phases, twirl, positive jitter magnitudes, independent thinning η and disjoint signal orbitals of SP2492. Write z=B₀², w=1/(2d+2). Hold the unknown phases fixed locally and differentiate along a unit zero-sum h. Store the captured orbitals coherently. In a separate chiral lead with filled negative Fourier frequencies choose three orthonormal real even smooth gates compactly supported inside the centered aperture. Such gates exist by disjoint symmetric supports. The negative-frequency projector compresses to Id/2 on these gates by Fourier evenness. The gauge invariant quasifree sea therefore restricts to normalized trace on their CAR algebra: normal monomial expectations are diagonal minors of Id/2, identical to independent half occupations, and these monomials span.

Let N_r count one marked orbital of each C species on rail r, summed over species. Let D count a single designated A orbital on rail 2. In temporal order apply
    exp(i θ N_1 n_1), exp(i θ N_2 n_2), exp(i π D n_minus), exp(i θ N_3 n_3),
where n_j counts bath gate j and n_minus counts (gate 1 minus gate 3)/√2. These bounded number-conserving two-body generators on CAR are defined everywhere. In the interaction picture each exponent iG is obtained from −ℏ G times a real pulse of unit integral with disjoint ordered time supports. Assume mode-selective control of stored modes including the bath gates. This models an effective interaction in a continuum lead, without claiming spatially local Coulomb realization or free propagation during storage. Trace out the bath. Compare to omitting the third pulse or moving it last.

## SM2496B · PROVED · Exact influence and information accounting
For each occupation string x let U_x be the corresponding ordered bath unitary. Each matrix element σ_xy acquires the factor Tr(U_y* U_x)/8 by conditional evolution. The third pulse when active swaps modes 1 and 3 including the fermionic sign on double occupation: the one-body reflection of the antisymmetric vector interchanges the gates, and its exterior powers implement the pulse. The factors form a positive Schur multiplier with unit diagonal, so diagonal lower comparisons survive by positivity. Sector weights and original phase-independent support bounds are preserved. All bath-only probabilities are independent of the phases because the signal diagonal is unchanged by phase shifts. The joint directional SLD information is conserved: adjoining the independent bath extends the score by identity and conjugating by the fixed unitary transports it. Any lost signal information thus requires access to correlations to recover. An inverse interaction would undo the coupling if available.

## SM2496C · PROVED · Partial kicks
At six particles only the exchange pairs of FC2495 carry derivatives. Each branch triggers exactly one distinct bath gate and D=0. The common multiplier is
    m=|(1+exp(iθ))/2|²=cos²(θ/2).
Consequently for m>0 the entire proof of FC2495B–D applies with g replaced by mg. The substituted strings there still have zero score and positive mass. For 0<η<1 the deficit relative to the reduced signal SLD is at least
    (3w/4)^3 η^6 (1−η)^6 [m z |h_i−h_j| · 2/(12·21)]²
for maximally separated i,j. The reduced directional information is
    J_sig[h]=12d w² z² m² η^6 + O(η^7).
Indeed each pair has weight 2w²η^6 times the remaining vacuum probability 1+O(η), and the squared score is m²z²(h_i−h_j)². Sum over three rail pairs and ordered distinct species. For sectors of n≥7 each derivative is O(η^n) by equal particle numbers on both strings under thinning, and each supported eigenvalue is bounded below by a constant times η^n for η≤1/2 by FC2495B with n replacing l and B above. The SLD equation in an eigenbasis then bounds that sector by O(η^n).

## SM2496D · PROVED · Parity kick and spectator
At θ=π the six-particle derivative vanishes. Seven particles require one opposite exchange and one unchanged singleton on the remaining rail: critical exchanges require eight particles and additional opposite exchanges cannot fit. If D=0 any shared kick cancels because the three parity operators commute, leaving zero trace for two distinct parities. D=1 is possible here only for the designated singleton on rail 2, with exchange on rails 1 and 3. Write S for the bath swap and P_j for gate parity. Then the two histories are identical, S P_1=P_3 S. Their multiplier is one. Each such block has diagonal
    w³ η^7 (1−η)^3
since the spectator comes from thinning four A orbitals to its designated one. Its SLD square is z²(h_i−h_j)² times identity. Therefore
    J_sig[h]=4d w³ z² η^7 (1−η)^3 + O(η^8).
The remainder follows as in C. Moving the swap after both parity kicks cancels it by cyclicity for these pairs, eliminating the seventh-order term. Omitting it does likewise. The effect is a change in the accessible interference term at fixed signal populations.

## SM2496E · PROVED · Passive information order
At θ=π select the marked A mode and six pairwise balanced superpositions of the disjoint six-orbital endpoints X,Y on rails 1 and 3. Pair corresponding orbitals arbitrarily with a fixed wedge sign convention. Count the sevenfold coincidence. Vary each superposition phase independently over the three cube roots. The Fourier component with all six exponents of the appropriate sign isolates the X,Y exchange with marked spectator, times 2^−6, by multilinearity as in CR2490B. Its derivative has leading modulus 2^−6 w³ z |h_i−h_j| η^7 for separated species, higher particle sectors contributing O(η^8). Hence the average squared derivative over settings is at least the squared modulus by Cauchy. Every coincidence probability is O(η^7) by number conservation and thinning. The recorded randomized Bernoulli Fisher information is thus Ω(η^7), matching D in order. Cycling through all distinct species pairs works simultaneously because the sum of squared differences is 2d. With m>0 the same argument on six outputs without spectator gives Θ(η^6). These are contrast statements with calibrated dynamics, without absolute-phase or exact passive efficiency claims.

## SM2496F · NO-GO · Limits of the interpretation
A vanished six-body exchange does not imply phase blindness, and the uncoupled sixth power is not universal. Conversely the seventh-order restoration does not surpass the uncoupled optimum. These signal records alone do not witness quantum memory. For histories with the same D the parity factors are reproducible by independent random signs on the three gates, permuting labels 1 and 3 at the swap. This reproduces the compared exchange factors by averaging the sign products. No assertion for unequal D histories follows. The full passive fractional gap at the seventh order remains open.

## SM2496G · NUMERICAL · Controls
[Checks](checks/control.py) enumerate the three-gate Fock representation including swap signs and compare all singleton cases and pulse orders. The grid does not establish continuum realizability of the controls or priority.
