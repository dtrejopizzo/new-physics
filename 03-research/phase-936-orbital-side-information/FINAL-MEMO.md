# CLOSED · A sharp orbital audit for first-harmonic decisions

## Record check

[069](../phase-069-normal-envelope/) optimizes finite actions. [112](../phase-112-restricted-recovery/) uses branch vectors for coherent recovery. Here the objective is a continuous angle report for arbitrary input ensembles and the obstruction is quantified on [932](../phase-932-correlated-monitor-contrast/)'s model. [935](../phase-935-localized-monitor-echo/) tests an intermediate state. [Search](bibliography/), [controls](checks/flags.py), [receipt](experiments/flags.txt). No priority assertion.

## OSAU1 · PROVED · Restriction loss as a complementary-state test

Take a normal phase ensemble on a von Neumann algebra M with Bochner integrable predual states ρ_θ and any prior. Put f=∫ exp(iθ)ρ_θ dπ. For a unital von Neumann subalgebra N, the optimal expected cosine over angle POVMs in N is S_N=||f restricted to N||. Indeed the first negative Fourier moment of a POVM is a contraction by Cauchy–Schwarz on effects. Conversely every contraction X in N is the top left corner of the unitary

    [ X              √(1−XX*) ]
    [ √(1−X*X)           −X*  ]

in two by two matrices over N (intertwine the roots by polynomial approximation). Compress its spectral measure with phase convention exp(−it). The resulting effects lie in N. The maximum real part is attained by ultraweak compactness. This applies without a trace or modular gap.

For an explicit complementary test take a laboratory ensemble of trace-class densities on a Hilbert space H and let the full algebra be B(H), with arbitrary concrete N, including type III. Assume S_full>0. Write the trace-class harmonic as Σ s_j |a_j⟩⟨b_j| in singular form. With ancillary orthonormal labels j set α=Σ √(s_j/S_full) a_j⊗j and β analogously from b_j. Write A=N⊗I. Then

    2(1−S_N/S_full)
      = min_(X in A, ||X||≤1) [ ||β−Xα||² + ⟨α,(I−X*X)α⟩ ].

This follows by expansion. Equality of scores holds iff α and β induce identical states on A'. Necessity follows because a minimizing X must send α to β with X*Xα=α. Conversely equality of complementary states makes Yα ↦ Yβ for Y in A' an isometry on the cyclic subspaces. Extend by zero on the orthogonal complement. Both subspaces reduce A', and the extension intertwines A', hence lies in A by bicommutation. Quantitatively the complementary state distance (supremum difference over effects) is ≤√(1−(S_N/S_full)²): apply the unitary completion to (α,0), compare to (β,0) by the pure-vector trace distance formula, and restrict to identical diagonal copies of A'. These are auxiliary states of the harmonic, not necessarily the actual orbital marginals. This test does not imply recovery of the full statistical model.

## OSAU2 · PROVED · A separable orbital key

Keep the product pilot and uniform independent phases of 932. Any additional orbital degrees of freedom belong to the monitors, are prepared independently of the pilot and are acted on trivially by the encoding. Allow arbitrary joint readout. The full optimum never exceeds C=√η/(2√2) by 933's sector bound, with each sector now including all orbital multiplicities. The pure-state argument is unchanged and trace-norm continuity passes to mixtures.

Draw two independent uniform two-bit strings r,s. Put them in orthogonal local orbital packets on A and B respectively. Use |+⟩ or |−⟩ on A according to the first bit of r xor s, and on B according to its second bit. This is a separable mixture across the two complete monitors. Each complete local state is maximally mixed in its rail independently of its local packet. The joint rail state is I/4, hence the rail-only score is zero. The complete one-body density equals that of independent local preparations because cross-group hopping leaves the one-per-group sector. Yet a joint readout of packet labels followed by conditional Z corrections restores |++⟩ after encoding, attaining C by 933. The flags can be disjoint smooth normalized compact position packets of finite kinetic energy, or orthogonal compact positive-band modes. Each mixture component is a Slater determinant. This construction requires no entanglement. It does require access to the labels; a receiver constrained to act trivially on orbitals cannot use them.

## OSAU3 · PROVED · Sharp dimension-free audit

Let r₁=⟨XZ⟩, r₂=⟨ZX⟩ on the pre-encoding rails, without imposing blindness. For rail-only and complete optimal scores,

    0 ≤ S_full−S_rail ≤ C (1−√((r₁²+r₂²)/2)).

Indeed in 933's harmonic formula the sum of the two vector lengths ||l+c||+||l−c|| is at least 2||c|| by triangle inequality, with l the local means and c the transverse-Z contrasts. Thus S_rail≥√η √(r₁²+r₂²)/4. This uses only two marginal expectations from different local settings. They commute globally. It also bounds how much an actual full receiver can exceed the best rail-only strategy. It does not identify the receiver's internal mechanism.

Sharpness holds at every point of the square [−1,1]². Mix the four sign variants Z_A^i Z_B^j G of the graph state, with independent sign means r₁,r₂, storing orthogonal flags. The local means vanish, transverse-Z contrasts are real with exactly the desired signs in each branch, and 932 gives equality for S_rail. The flags enable phase-commuting correction, so S_full=C. In particular, orbital access can contribute at most C times the measured shortfall of the signed-product statistic from one, since the rms dominates its arithmetic mean. The bound accommodates arbitrary inaccessible dimension, correlations and orbital entanglement but requires phase-blind orbital action and no pilot side channel.

## OSAU4 · PROVED · Paid audit and its limits

Replace the 20000 signed-product trials of 935 by 10000 XZ and 10000 ZX measurements, keeping 20000 local checks and 60000 angle trials. Use independent identical sources and private branches. For a trusted rail measurement with per-mean systematic error ≤0.008, the empirical mean m of the 20000 signs certifies (r₁+r₂)/2 ≥ m−0.008−0.04 except with probability ≤exp(−16) by the bounded score proof of 933. If m≥0.97 this gives S_rail≥0.922 C and S_full−S_rail≤0.078 C, independently of orbital dimension. It excludes separable rail reductions since |r₁|+|r₂|≤1 for them. It is not a Bell test. For ideal G and total failure-sign probability at most 0.004 per trial, reaching m<0.97 requires at least 300 negative signs. Exponential Markov with factor 3 gives probability ≤exp(160)/3^300 by independence. No actual counts are claimed.

A device whose local rotations themselves depend arbitrarily on hidden orbitals need not measure the named Pauli operators. The certificate therefore replaces the orbital assumption in the score bound with a trusted observable assumption in the audit. It does not erase the calibration problem. Next test whether independent local choices can certify a score without trusting those orbital-insensitive axes.
