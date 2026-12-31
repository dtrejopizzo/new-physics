# CLOSED · Spread one noisy orbital over all four rails

## Record check

[Destructive signs](../phase-133-paired-rail-invariants/FINAL-MEMO.md), [relative coordinates](../phase-134-relative-disk/FINAL-MEMO.md), [protected drift](../phase-145-protected-drift/FINAL-MEMO.md), [GS comparison](bibliography/). Route 145-1 reopens with four stored physical orbitals instead of a compressed logical qubit. Priority OPEN.

## PRC1 · PROVED · Exact response

Use SQM1 pairs twirled independently with common phases within each pair. After the incoming phases on the first capture, rotate its four modes by a passive unitary, store, and undo the rotation before the four PRI2 splitters. In storage one specified physical orbital undergoes a random phase θ, independent of the fresh input conditional on the past. Other orbitals are ideal. Equivalently the decoded action is I+(exp(iθ)−1)n_b on Fock space for a unit vector b. Put g=E cos θ. The model includes complex dephasing since only the first circular moment enters.

For a weight-two string x put q_x=Σ_{j in x}|b_j|². The diagonal amplitude on x is 1+(exp(iθ)−1)q_x, and q_complement=1−q_x. After paired twirling the second rail set pins the first matrix element required by the exchange readout: for the second-copy operator |complement x〉〈x| only the first-copy output |x〉〈complement x| contributes. Its multiplier is the product of the two diagonal amplitudes with the second conjugated. Its real part after averaging is

    g+2(1−g) q_x(1−q_x).

The imaginary part is (2q_x−1) E sin θ. Diagonal terms cannot contribute to the sign because it flips one particle between copies in each of four pairs. The sign square is diagonal and retains the PRI2 probability R: the second-copy off-diagonals never contribute and the first uniform charge blocks are unchanged under passive rotations. Both total charges before the splitters are preserved, hence total count calibration is unchanged.

## PRC2 · PROVED · Aligned optimum

Choose |b_j|=1/2, realizable by two layers of balanced two-mode mixers (combine 1 with 2 and 3 with 4, then combine their symmetric outputs). Then all multipliers equal (1+g)/2 even with an imaginary first moment. For a requested axis j chosen by the RDI1 quarter turn on the second copy, the destructive sign mean is

    D² h_j (1+g)/12.

For any other encoder with inverse decoding, the in-axis coefficient is proportional to the uniform average of the six real parts above. This follows because the CD1 complement entries have equal moduli for unit vectors, and are aligned for coincident source directions. Every q(1−q)≤1/4, with equality for all pairs exactly at uniform weights by subtracting the pair sums. This proves maximal signed in-axis response, uniquely in the weights for g<1. It is not a global optimization over measurements or phase compensation. A bare noisy rail has real coefficient g instead of (1+g)/2. At g=0 the spread retains half of the ideal slope.

## PRC3 · NO-GO · Complete storage dephasing

If all four storage phases are independently uniform, the channel instead measures the entire occupation string and prepares it again in the encoded basis. This is a classical record with local state preparation. Any final interference then induces a separable measurement on the two incident systems and FMG1 applies. PRC2 relies on coherent spectator modes. No advantage over a four-mode noise-free memory is claimed.

## Next test

Charge probes on the same four inputs without a logical nondemolition measurement. A destructive tap can prepare an empty path if the detector removes the particle and the mode can be reused.
