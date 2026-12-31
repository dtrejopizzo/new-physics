# CLOSED · No spectral delay factors required for mixed-token loading

## Record check

[895](../phase-895-causal-filter-completion/FINAL-MEMO.md) CFCN3 spends up to 694272 unit delays balancing amplitudes. Keep the source of [890](../phase-890-positive-band-emission/FINAL-MEMO.md), timing assumptions of [894](../phase-894-finite-response-harvest/FINAL-MEMO.md) and charge sink of [893](../phase-893-causal-clock-harvest/FINAL-MEMO.md). Replace pure loading by sequential spin addition. [Search](bibliography/), [check](checks/mixed.py), [receipt](experiments/mixed.txt). Gap, spin threshold and margins selected after design.

## MTCL1 · PROVED · Constant splitter

Use 6000 loading attempts and keep the first n=4000 available packets, giving uniform reports throughout loading. Each is available with probability 0.8Q>0.7192 independently. Shortage has probability below 0.001 by the CCH1 bound exp(−2·315²/6000). Stop with uniform reports on shortage.

For gap a=1/4 and incident detuning x split into |x,0〉 and |x−a,1〉 with amplitudes 1/√2. The residual channel is assumed open over the shifted band (the physical carrier is at least 12). This is a constant two-channel unitary column in each total-energy fiber. It needs no frequency-selective delay or heralding beyond arrival. Discard the residual. The qubit has diagonal 1/2 and real off-diagonal r/2 after a fixed phase correction. Here r is the modulus of the autocorrelation of the normalized emitted amplitude at shift a. Before band cutting the unnormalized overlap has modulus 0.6: the first cosine in the sin⁴ expansion of CCH1 contributes 2/3 of the pulse mass in modulus. Cutting changes the overlap by at most 2·0.00055 by PFBE2 and translation isometry. Since Q≤0.9 we have r>0.66. The shift is implemented on the actual outgoing packet, not its modulus.

## MTCL2 · PROVED · Online spin register

Write the qubit as exp(β X/2) divided by its trace, with X the Pauli flip and tanh(β/2)=r (use continuity at one). With k successes the dimensionless excitation number is k/2+J_z where J is the sum of spin halves, and the state is proportional to exp(β J_x). Use the standard spin basis with positive raising coefficients. For explicit implementation, at current spin j and total magnetic index m use the ordered pair |j,m−1/2〉|up〉, |j,m+1/2〉|down〉. The upper spin vector has coefficients

    (√((j+m+1/2)/(2j+1)), √((j−m+1/2)/(2j+1))).

Use the orthogonal vector (−second,first) for the lower spin, omitting absent vectors at endpoints. These are charge-preserving rotations. Indeed acting by the summed raising operator on either column at m gives that column at m+1 times √((J−m)(J+m+1)) for J=j±1/2, by substitution of the two raising coefficients √((j−u)(j+u+1)) and 1. Starting at spin zero this proves the block decomposition by induction. Consequently measuring the spin label after each addition leaves the ideal state block diagonal, with conditional matrix proportional to exp(β J_x) on each branch. The multiplicity history can be forgotten. Encode m by k/2+m in a 4001-level register of spacing 1/4, retaining k and j classically. Unused sectors can be completed by charge-preserving isometries with stationary flags. All matrix entries within each ideal block are nonnegative by the exponential series.

## MTCL3 · PROVED · Fourth harmonic after compression

Let c_d be the sum of entries d places above the diagonal in a normalized final block, extended by zero. It is in [0,1] by positivity of entries and state normalization. Since twice the J_x expectation is bounded by (2j+1)c_1 from the raising coefficients, averaging over blocks gives

    E[(2j+1)(1−c_1)] ≤ √(3n+n(n−1)r²+1) − nr < 2.

Indeed E[2J_x]=nr and E[4J²]=3n+n(n−1)r² by expanding the product before spin compression. Apply Jensen to 2j+1 and rationalize the difference, bounding it by (3−0.66²+1/n)/(2·0.66). The probability of 2j+1<0.58n is at most exp(−n·0.08²/2)<0.00001 since such blocks force 2J_x<0.58n and the latter measurement before compression is a sum of independent signs of mean r. Thus

    E[1−c_4] ≤ 16 E[1−c_1] ≤ 16(2/(0.58n)+0.00001).

For the first inequality embed each block into the bilateral integer lattice. For any pure vector, half the squared distance to its d-step shift equals one minus the real shift expectation. Telescope four shifts and average a pure decomposition. Measuring index modulo four and removing the known residue gives a unit ladder on 0 through 1000 with average adjacent sum E c_4.

## MTCL4 · PROVED · Noisy finite budget

Use FRCH3 independent zero-mean loading phase increments of rms ≤1/20000 per unit energy after each attempt, retaining the fine register until slot 6000. The ideal unconditional charge-index distribution after k tokens remains Bin(k,1/2) because spin rotations and flags preserve total charge probabilities. Centering the fine Hamiltonian at k/8 gives variance k/64 and fourth moment (3k²−2k)/4096. The double commutator bound of FRCH3 applies to the joint classical and quantum state by purification and partial trace. Conditioning only on arrival history, telescope ideal prefixes to bound the score cost by 6000·3·4000/(64·20000²). The noisy receiver uses exactly the fixed spin rotations and label measurements specified above, with no claim of a thermal block form under noise.

Embed the coarse indices at 2200 through 3200 on a 0 through 5400 ladder. The CCH3 guard [2,5398] admits the same 2197 excursion and failure upper bound 0.001. Keep the same independent symmetric read phase increments of rms ≤1/2000 per attempt and immediate angle reports. The direct sum of fine and coarse memory uses 9402 quantum levels plus classical counters and transient apparatus. By CCH3 and FRCH3 the overall mean cosine across 100000 attempts is at least

    0.94·0.999²·[1−16(2/2320+0.00001)]·0.8·0.899·0.75
       ·(1−94000/(2·2000²)) − 6000·3·4000/(64·20000²) > 0.489.

This is an alternative sufficient construction. There is no positive lower bound on the number of frequency-selective delay factors in the loading splitter within this instrument class. The gain trades for charge-resolved rotations, greater memory and a changed token gap. It does not remove propagation time, synchronization, stationary energy supplies, or the need for coherent gates. Report errors remain correlated.

## OPEN

Price the many charge-dependent rotations, drift and in-gate diffusion. A frequency-independent conversion on a finite band is an ideal scattering assumption. No material realization, optimal memory size or priority result is claimed. All four gates remain open.
