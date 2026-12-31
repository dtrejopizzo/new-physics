# CLOSED · Common phase rejection by paired inputs

## Record check

[Early mixing](../phase-156-early-mixing/FINAL-MEMO.md), [tolerance model](../phase-157-phase-tolerant-tags/FINAL-MEMO.md), [sign convention](../phase-133-paired-rail-invariants/FINAL-MEMO.md), [sources](bibliography/). Route 157-1 reopens with shared axes. Priority OPEN.

## SPT1 · PROVED · Exact signed exchange

Keep UCRL1 private capture permutations, the CWT1 private wrapper on first storage and the TPT1 matched data phases. Each pilot uses the **same** uniform partition on both packets, independent fair source signs in the two paths of each packet as in STG1, and the same two independently selected X or Y early mixing axes replicated across packets. After these mixers allow any diagonal rail phases common to the two packets in logical coordinates, before independent captures. The phases and channels must be independent of current secrets conditional on history. Leave the pilot rotations in place. Measure the four intercopy hopping differences as on data, with no quarter turn. Multiply their product by all four source signs to obtain Z.

For a fixed partition the signed operator before drift is P⊗P/16 by EMX2. In the four eligible strings write P=Σ_x a_x |x'〉〈x|. Since a_x'=conj(a_x), the CWT2 axis average gives E a_x a_y equal to one for y=x' and zero otherwise. Thus only opposite complement flips remain. Their common phase cancels identically for each x. The two capture factors multiply to g. The first storage transfer averages to C on each selected entry. The exchange sign is positive on weight two. Four entries therefore give

    E Z = g C /4 = η/4.

The unsigned first pilot remains identical locally to data after averaging the hidden partition. The second packet must stay isolated from storage. The protocol assumes stable exchange mixers. Arbitrary differential input phases still invalidate the cancellation.

## SPT2 · PROVED · A variance reduction using the same counts

Let F flag that both paths of the partition have combined count two each, summing over both packets and both ports of each corresponding splitter. These totals are conserved by the final mixing. Z²=1 implies F=1. Use the observable

    Y = F − 8·1{Z=−1}.

To evaluate E Z² and E F forget all signs. Conditional on a partition the two pre-storage unsigned states are products across packets, since each is uniform on eligible strings before loss independently of the chosen axes. After capture and storage use the diagonal distributions on the two packets. Call a string good if each path pair contains exactly one electron. Let u,v be the respective good probabilities. The second distribution is invariant under within-pair swaps by the private uniform capture permutations. Given good on both packets, each first string has probability 1/4 of meeting its complement in the second. Z² projects onto exactly complementary strings of any weight. If F holds beyond the good-good case both strings must be bad. Hence for each partition

    −(1−u)(1−v) ≤ 4 E Z² − E F ≤ 3(1−u)(1−v).

Here Z² depends only on the diagonal in the incoming occupation basis of the exchange mixers. Since 4 E Z=4 E Z²−8 Pr(Z=−1), after averaging partitions the bias η−E Y lies within the corresponding averaged bounds. In the perfect experiment F=1 and Z never has negative sign. Y then has zero variance whereas 4Z has variance three.

## SPT3 · PROVED · Why double failures are rare at high transfer

For any fixed weight-two input, average over the private capture permutations. The probability of no flips is at least the geometric mean over assignments, namely √∏_j a_j(1−b_j) ≥ G for occupied and empty output means a_j,b_j with a_j−b_j=λ_j. This follows from a_j(1−b_j)≥λ_j. On the first packet each unchanged string returns through the wrapped memory with probability at least |C|. Indeed the unwrapped diagonal return probabilities r_x obey |c_x|≤√(r_x r_x') by Kraus Cauchy–Schwarz, and the wrapper averages the returns uniformly. The unsigned input after capture is diagonal so these probabilities add without interference. Thus u≥G_A |C| and v≥G_B for every partition.

Consequently uv≥|η| and (1−u)(1−v)≤(1−√|η|)² by arithmetic-geometric mean. In particular if η≥0.96 in each trial then |E Y−η|≤3(1−√0.96)²<0.00123. Also Y≤1 and 1−Y is either 0, 1 or 8. Its second moment is at most eight times its mean. This stronger per-trial hypothesis differs from TPT1's mean budget. Next test the finite cost and whether a second readout choice can remove the bias under mean-only control.
