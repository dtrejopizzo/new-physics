# CLOSED · An unconditional four-counter witness

## Record check

[Design](DESIGN.md), [Gaussian criteria](bibliography/), [FR5](../phase-081-four-rail-correlation/FINAL-MEMO.md), [ES1](../phase-078-environment-stability/FINAL-MEMO.md). The geometric criterion has prior art. This is a different preparation and measurement task from the disk estimation benchmark. The 80 percent is total signal transmission to four captured modes.

## GW1 · PROVED · Bound with fluctuating particle number

Order modes as A0,A1,B0,B1. Within the one-particle-per-side sector write |ij> for the ordered creation product A_i* B_j* on vacuum. Define Phi=(|00>-|11>)/sqrt(2), F its projector expectation on the entire Fock space, and p_j total number probabilities. For every mixture of even quasifree states (parity invariant, allowing either parity sector and pairing),

    2 F <= p_2 + 2 sqrt(p_0 p_4) <= 1.

For completeness, a mixed quasifree state is a mixture of pure occupation strings in a Majorana normal basis by the two-plane product formula of MS1. Each pure term is quasifree and has definite parity. Odd terms have zero overlap. For a pure even Gaussian write its amplitudes as a on vacuum, z_ij on the six ordered two-particle words with 1<=i<j<=4 and b on the filled word. They obey

    a b = z_12 z_34 - z_13 z_24 + z_14 z_23.

Indeed four independent Bogoliubov annihilators kill the state. If a is nonzero their annihilation coefficient matrix is invertible, since a nonzero pure creator would produce a nonzero one-particle component. Row reduction gives annihilators a_i - sum_j Z_ij a_j* with Z skew by CAR (here a_i denotes a mode). Their joint vacuum is proportional to exp(sum_{i<j} Z_ij a_i* a_j*) applied to the vacuum, by commuting each annihilator through the exponential. Uniqueness follows in the original canonical basis of annihilators. Expansion gives the relation. For zero vacuum amplitude select a nonzero even word coefficient. Rotating its occupied modes in disjoint pairs by small pair creation minus annihilation generators gives Gaussian states arbitrarily close with nonzero vacuum amplitude. The mixed derivative in all those angles at zero is that chosen coefficient up to sign. These are quadratic rotations, preserving Gaussianity by linear action on Majoranas. Continuity proves the relation at the boundary.

Now 2F=|z_13-z_24|². Bound the cross product by the other two products and |a b| using the relation, then use twice each product bounded by the sum of squared moduli. Averaging and Cauchy–Schwarz yield GW1. A single occupied word |00> saturates F=1/2. The product of two paired superpositions on modes (1,3) and (2,4), each an equal vacuum-pair superposition with opposite relative signs, also attains F=1/2 while its conditional two-particle fidelity is one. Thus postselecting two particles would invalidate the simple threshold. Restriction of a quasifree continuum state to these four modes remains quasifree by its moment rule, so the bound applies to the closed convex hull on the full input after any common Gaussian capture with independent Gaussian ancillas.

## GW2 · PROVED · Repulsive phase preparation and uniform loss

Take psi=(|00>-r |11>)/sqrt(1+r²) with r=1/2. This state can be generated on ideal rails from one locally balanced electron per side by a positive interaction U(s) n_A1 n_B1, followed by local passive two-rail rotations. The incident superposition has all four coefficients 1/2. The diagonal interaction leaves three unchanged and puts exp(-i phi) on |11>, phi=integral U(s) ds / hbar. The coefficient matrix has squared Frobenius norm one and determinant modulus |sin(phi/2)|/2. At phi=2 arcsin(4/5) this equals r/(1+r²), so the two Schmidt singular values coincide with those of psi. A local singular-vector change and phase adjustment suffice. This is an exact effective orbital interaction, not a derivation of a microscopic Coulomb pulse. It must occur before the analyzers separate and before settings are chosen.

After independent vacuum loss of transmission e on each rail, F=e²(1+r)²/[2(1+r²)], p_2=e² and p_4=0. Thus GW1 separates the ideal state from the convex hull for every e>0 at population level. This does not give uniform finite-shot power near zero. At e=4/5, F=72/125. For an interaction check replace the input by a dephased mixture of the two displayed words, obtaining F=e²/2. The coherent surviving state also has a fourth connected moment: the expectation of the transfer |00><11| represented by A0* B0* B1 A1 is -e² r/(1+r²), while every Wick contraction of this monomial vanishes by its diagonal normal covariance and zero anomalous covariance.

## GW3 · PROVED · Independent bounded chiral apertures

Use four independent continuum channels each with one real spectral half sine j of width W above the positive edge W, as in [086](../phase-086-smooth-converter/FINAL-MEMO.md). Specify the incident state by creating the two excess electrons in these positive orbitals over four sharp negative-frequency seas. The transfer is isometric, preserves charge and puts both electrons between Planck's constant times W and twice that energy individually. Local rotations can mix the equal profiles on each side. No compact temporal support of a positive-band input is presumed.

At WT=1000 use the raised-cosine taper l of SC1 in each arm. Put S=<j,l j>, epsilon=16/(WT)². The same tail estimate gives S>=1-epsilon. Capture into one register per rail by kernel sqrt(e) j* l/S, with independent vacuum completion. Its squared norm is <= e/(1-epsilon)<1. Thus [CACT1](../phase-085-capture-action/FINAL-MEMO.md) implements it by a finite passive causal coupling with vanishing edges. Its amplitude on the prepared orbital is exactly sqrt(e). The squared overlap with the remaining input space is <= e epsilon/(1-epsilon). The independent negative sea can therefore change the entire captured state relative to uniform vacuum loss by at most

    delta = 4 e epsilon/(1-epsilon) < 1/19000

in half trace norm by ES1. This includes multiple sea counts. Any subsequent measurement event, including the Bell projector, changes by at most delta. This construction assumes ideal local capture and detection. No loss record or trial is discarded.

## GW4 · CONDITIONAL · Finite trusted test

Randomly choose one common local Pauli axis X,Y,Z with probability 1/3 each, rotate each pair and count both outputs on each side. Record local difference signs a,b with value zero outside single occupancy. Put P=1 if both sides are singly occupied and zero otherwise. The bounded statistic

    D=(P+3 s a b)/4,     s=-1 for X, +1 for Y or Z,

has expectation F by the expansion of the Phi projector as (I-XX+YY+ZZ)/4 on the one-per-side space. Even local bilinears commute between sides. D lies in [-1/2,1]. Score all trials including two-particle failures and double counts.

For 10000 trials reject the convex Gaussian null when the average exceeds 0.538. Conditional on the past, the four-mode state must be fixed independently of the fresh setting and the local rotations and counters must realize the specified observables. Under a convex Gaussian null on every such trial, the conditional mean is <=0.5. Under the GW3 alternative it is >=0.576-delta. The two one-sided Hoeffding bounds using range 1.5 are individually below 1/100000. This follows by iterating the bounded-variable conditional moment bound exp(lambda² range²/8) and optimizing lambda. The [check](checks/) uses rational lower estimates on the exponents. These are design error probabilities, not experimental data.

## Limits

The result requires trust in the Gaussian operations and in the analyzer axes. A malicious non-Gaussian instrument could supply the witness itself. A classical assignment for each setting separately could reproduce all three same-axis distributions. Next test whether cross-setting records of this very preparation can exclude a common local hidden-variable model under explicitly stated setting independence and locality.
