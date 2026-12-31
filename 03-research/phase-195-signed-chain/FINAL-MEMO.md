# CLOSED · Signed permutations remove the hopping obstruction

## Record check

[Unsigned chain](../phase-194-interacting-chain/FINAL-MEMO.md), [smooth echo](../phase-193-smooth-rail-echo/FINAL-MEMO.md), [sources](bibliography/), [exact tour](experiments/signed.txt). Route 194-1 reopens with a general Hermitian drift. Priority OPEN.

## SCT1 · PROVED · Scalar commutant on the two-particle sector

Use the three adjacent physical permutations of ISC1 and a fourth generator D=diag(−1,−1,1,1). Conjugating D produces every two-site sign flip. These generate all eight even sign patterns, normalized by the permutations. Modulo the global negative identity there are 8·24/2=96 elements, acting unambiguously by exterior square on the six two-electron strings.

An operator commuting with the even signs can have a matrix element between strings x,y only if their symmetric difference is empty or full: otherwise flip one site inside the difference and one outside. In the full case a transposition of the two sites of x fixes both strings but acts with opposite fermionic signs, killing that matrix element too. All remaining diagonals coincide by transitivity. Thus the group average of any sector operator is its normalized trace times identity. In contrast the one-body matrix with unit off-diagonals and zero diagonal commutes with every unsigned permutation and its generators during the pulses. Its additive second quantization has eigenvalues 2 and −2 (one-body eigenvalues 3 and −1 with multiplicities one and three), and cannot be removed by that unsigned tour.

## SCT2 · CONDITIONAL · Arbitrary isolated-sector drift

Apply a forward Euler tour on the directed generator graph and its negative time reverse. For each generator S use the same smooth pulse as ISC1 with G=−πS/2 and width w=Δ/768. Its terminal propagator iS is correct up to scalar. Generator four needs only site potentials. Each swap needs real hopping on a single bond and spectator potentials. The [check](checks/signed.py) verifies every directed edge exactly once, closure up to sign, and all 36 exterior-square matrix units. The [receipt](experiments/signed.txt) specifies the forward schedule. Reversing both order and Hamiltonian sign restores the initial frame.

For a frozen traceless drift and any fixed generator and local time, the partially conjugated drift is the same matrix at every starting vertex before conjugation by that vertex. SCT1 therefore makes the sum zero without any diagonal assumption. Time reversal cancels the ordered second term as in SRE1. The ISC2 error estimate thus applies on the sector to any external trace-centered Hermitian drift with norm ≤A and Lipschitz constant B. At AΔ≤0.7, BΔ²≤0.1 the same sector error 493/6000 and risk ceiling 561 millionths hold under the ISC2 assumptions, including an external path independent of private choices. At Δ=8192/Ω the one-body peak and derivative are bounded by π/w and π²/w², below 0.295 Ω and 0.087 Ω². This costs 768 pulses versus 144 in the diagonal model. Neither bound is a hard bandwidth cutoff.

This argument does not by itself cover an environment retaining quantum information from earlier trials. Next test an operator-valued drift with a persistent bath and causal conditioning.
