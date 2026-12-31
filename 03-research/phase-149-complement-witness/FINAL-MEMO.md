# CLOSED · A channel witness tied to the measured signal

## Record check

[Single-basis attack](../phase-148-hidden-rail-probe/FINAL-MEMO.md), [exchange](../phase-133-paired-rail-invariants/FINAL-MEMO.md), [relative disk](../phase-134-relative-disk/FINAL-MEMO.md), [GS precedent](bibliography/). Route 148-3 reopens with incompatible hidden tests. Priority OPEN.

## CWT1 · PROVED · Exact signal response

Use a common linear quantum channel E on the first four stored modes, including any fixed encoder and decoder, independent of current private settings. The second input and the final measurement are trusted. Write x for each weight-two string and x' for its complement. Define

    c_x = 〈x|E(|x〉〈x'|)|x'〉,    C = Σ_x c_x / 6.

Conjugate entries pair so C is real, and |c_x|≤1 by Kraus Cauchy–Schwarz and trace preservation. Privately permute first-copy modes uniformly before E and undo the permutation afterward. Fermionic ordering signs cancel between the input and output matrix units. This replaces every c_x in expectation by C, without changing the local input density.

On the RDI1 paired twirl, the second input is diagonal except for the matched opposite complement terms. The product of the four destructive hopping signs has no diagonal second-copy elements. Each opposite complement on the second copy selects exactly the corresponding matrix element on the first, with positive exchange sign at weight two. Thus the measured mean for requested coordinate j is D² C h_j/6 even for a channel mixing sectors. This conclusion is about a specific downstream statistic.

## CWT2 · PROVED · Hidden probes of the same coefficient

Privately record the first occupation string nondestructively. Choose uniformly one of the three partitions into two pairs. Treat singly occupied pairs as path qubits in pair order. On each pair independently choose X or Y and apply a balanced mixer mapping the two computational inputs to its eigenstates, with eigenvalue tags ±1. Use the same permutation wrapper as for data. At output measure those axes destructively by inverse mixing and counting. Score only trials initially having one particle in each pair, of probability 2w/3. Assign zero for an output outside that subspace, otherwise multiply both input tags and both measured signs. Never postselect on the output. The unconditioned local input is uniform within charge blocks and unchanged by all these operations before storage. The channel must not receive tags, settings or environmental copies of them.

Given eligibility the four input tags are uniform. With P the product of the two chosen Pauli axes extended by zero, the conditional mean is tr[P E(P)]/4 for the wrapped channel. In the ordered pair basis write P=Σ_x a_x |x'〉〈x| on the four eligible strings. For each pair the X amplitude is one and the Y amplitude is ±i with opposite signs on opposite bits. Therefore E_axes[a_x conj(a_y)] is one for x=y and zero otherwise. The trace average retains just the four diagonal transfer coefficients divided by four. Fermion reordering only multiplies each amplitude by a fixed sign. Thus the mean is exactly C. Equivalently one can omit the permutation wrapper on probes because each weight-two string is eligible in two of the three partitions.

## CWT3 · PROVED · Sharp classical ceiling

For a measure-and-prepare channel with effects M_l and output states σ_l,

    |c_x| ≤ Σ_l |〈x'|M_l|x〉| |〈x|σ_l|x'〉|
          ≤ Σ_l (M_l[xx]+M_l[x'x'])/4 = 1/2.

Positivity gives both bounds and integration handles continuous outcomes. Measuring in the symmetric and antisymmetric basis within each complement doublet and preparing the measured eigenvector attains C=1/2. Complete arbitrarily on other sectors. Thus C>1/2 excludes all such channels within the trusted interface. It does not by itself imply a finite estimation advantage. For example C=0.6 can arise by mixing identity with full occupation dephasing. At zero overlap and ideal transmission its destructive central Fisher trace is 0.6²/6, below the classical optimum 1/12 by SQM2.

## CWT4 · NO-GO · Why both axes matter

Fix one partition and vary only the first axis. Dephase the second path qubit in X within the eligible subspace and retain the first. Project the outside strings individually. Both X⊗X and Y⊗X pilot tests then score one, but each eligible c_x is only 1/2 and the two outside coefficients vanish. Thus those tests without permutation averaging cannot certify the target transfer. Next use the full randomized score for a finite joint certification and reconstruction budget.
