# CLOSED · A spatial test for private rail controls

## Record check

[937 BAXR2](../phase-937-blind-axis-audit/) leaves preprocessing error open. [935 LMRX1](../phase-935-localized-monitor-echo/) assumes a smooth envelope. Compare [760](../phase-760-accepted-pilot-audit/) on independent checks. Here no derivative or support bound on the unknown state is used for soundness. [Search](bibliography/), [check](checks/bounds.py), [receipt](experiments/bounds.txt). Prospective design thresholds. Initial check stopped at the flag identity because this Python lacks int.bit_count. Replaced it with binary string counting and reran.

## SRAU1 · PROVED · Replace an envelope assumption by a free-path test

Use independent identical midpoint states with arbitrary joint rail, orbital and hidden degrees of freedom. Keep one electron per group. All nonrail evolution during the rotation slot is a common rail-independent propagator U₀(s) on those other systems. Use the same evolution on free audit copies. Let χ_A,χ_B be spatial multipliers in [0,1], exactly one on the respective plateaus. For each secret setting of 937 combine the rotation and Pauli into one single-qubit unitary per group. Up to a global phase each has a traceless Hermitian logarithm B_i of norm ≤π/2 (choose the shorter eigenphase separation). Use angular generator

    H_control(s)=w(s)(χ_A B_A + χ_B B_B),   w≥0, ∫w=1.

For the unit slot w=2 sin²(πs) the two terms each have peak ≤π and slew ≤π². Signed rail potentials are permitted; bounded terms preserve semiboundedness of the quadratic model. Any setting-independent scalar offset must also be present in the free audit. Allow additional control errors with integrated operator norm ≤ε on each setting, including unwanted interactions. The detector is a fixed unknown binary instrument with no leaked setting as in 937.

On a fresh copy omit the controls, draw time s with density w and test whether either electron is outside its plateau. Call the probability p. If q is the actual corrected negative-sign probability on the randomized 937 settings, and q₀ its value under spatially uniform rotations, then

    √q₀ ≤ √q + π√p + ε.

Indeed purify the incoming state and compare to the uniform evolution. At time s the ideal rotation factors from U₀, so the probability p(s) outside is the same as on the free copy even with initial entanglement. On the ideal trajectory the generator difference has vector norm ≤π w(s)√p(s) plus the error norm, since it vanishes on the joint plateau except for the error. Integrate in the interaction picture and use Cauchy–Schwarz. This step uses bounded perturbations on the full Hilbert space, not a kinetic-energy expansion. Apply the square root of the appropriate negative-outcome effect to both final vectors and use the reverse triangle inequality. Average in the direct sum over settings using their square-root probabilities. The free final evolution is absorbed into the fixed detector.

Consequently, writing C=√η/(2√2) as in 936,

    S_rail/C ≥ max(0,1−4(√q + π√p + ε)²),

for η>0. This follows from the ideal 937 statistic m=1−2q₀. It bounds the optimal physical rail score for the specified ideal phase encoding at the midpoint. It does not guarantee that an actual later encoder or receiver is ideal. The spatial measurement can be destructive, but must be independently trustworthy, with misses counted as outside.

## SRAU2 · PROVED · Conditional audit within the preparation budget

Use 20000 free-path checks, 20000 signed tests and reserve 60000 independent preparations for the angle task. This replaces earlier auxiliary tests; it does not also implement the CHSH test. Certify only if the outside count is ≤3 and the negative-sign count is ≤20. Take ε≤0.001. Except on a false-certification event of probability <10^(−6), passing certifies S_rail>0.89 C and S_full−S_rail<0.11 C.

For a binomial count X with mean μ, Pr(X≤k)≤r^k exp(−μ(1−1/r)) by applying Markov to r^(−X), r>1. If p≥0.0012 take r=8 to get 512 exp(−21); if q≥0.003 take r=3 to get 3^20 exp(−40). Their sum is below 10^(−6). Otherwise √q+π√p+ε<0.165, giving the claimed conclusion. This is an unconditional false-certification bound, not a posterior probability. The 60000 angle outcomes do not enter this confidence statement.

For a completeness example use 935's K=40000 preparation, no drift and the indicated plateaus. A perfect ZZ sign detector on the plateau and arbitrary random signs on misses suffice. Through preparation and one further unit slot the rigid comparison remains on the plateau. Its ideal corrected sign is always positive because G has all three stabilizers. The same residual argument as 935 gives vector distance ≤16/K on free and control branches. Thus both bad probabilities are at most (16/K)² by projection onto an event with zero ideal probability. The probability of any bad event among the 40000 checks is ≤0.0064 by union bound. No actual preparations have been measured.

## SRAU3 · NO-GO · Coverage does not certify the rail axes

Drop the assumption that B_i acts identically on hidden orbital modes. Compare G with a preparation using independent uniform classical flags r_A,r_B in orthogonal spectator modes transported identically by U₀ and invisible to the position test. Include the same flags in the first preparation. In the second conditionally apply Z^(r_i) on each rail to G. The second reduced rail state is I/4, hence has zero rail phase score. Yet conjugating every local control generator on branch r_i by Z^(r_i) reproduces every signed test with the same ZZ detector. This follows by conjugation of the entire propagation, since the flags are conserved, the spatial multipliers commute with the conjugation and occupation readout is unchanged. Free spatial checks are identical too. Any diagonal phase imprint commutes with the same local changes of frame. If subsequent rail analysis gates are equally untrusted they can be conjugated in the same way.

This example does not require actual leakage: static degenerate spectator orbitals inside the plateau give p=0. It is a counterexample to inferring the gate law from coverage, not to the controlled error theorem above. The next issue is which independent preparations or symmetry assumptions can certify a common transverse frame on the occupied modes.
