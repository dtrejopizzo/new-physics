# CLOSED · Coherent masks and a joint phase certificate

## Record check

[610-1](../phase-610-detuned-information/FINAL-MEMO.md) reopens for coherent spectators. [091](../phase-091-paired-mixture-witness/FINAL-MEMO.md) provides the four-mode Gaussian bound. [Search limits](bibliography/README.md). The eight axes, efficiency and shot allocation were selected after design. [Check](checks/mask.py) and [receipt](experiments/mask.txt) concern exact constants. GHZ and Mermin mechanisms are prior ideas. No priority claim.

## CMW1 · PROVED · An exact depth gap on a continuous family

Use six consecutive orthogonal positive-frequency train modes from [608](../phase-608-dispersive-train/FINAL-MEMO.md), paired as A,B,C with creation order by party. The remaining modes may contain an independent filled negative-frequency sea. Assume deterministic injection of one electron in each initially empty pair. A is (|0⟩+exp(iθ)|1⟩)/√2 with unknown θ on the entire circle. B,C are both plus states. Apply exp(iπ n_A1(n_B1+n_C1)) followed by passive Hadamards on B,C. The conditional minus states rotate to |1⟩ and the plus states to |0⟩, giving

    ψθ=(|000⟩+exp(iθ)|111⟩)/√2.

Here digits label occupied rails. Apply the DTR1 dispersion to all columns. This source spends three electrons and coherent control. It is different from the blocked addition source of 610.

Every passive history with at most two projective occupation counts is exactly phase blind, including adaptive settings and independent ancillary modes. As in DIL1 its normal ordered terms have order at most two, while a nonzero cross element must transfer three particles between disjoint triples. This holds for arbitrary continuum gates, including truncation and passive loss dilation. Across repeated independent copies with only classical memory between shots the entire law stays θ independent by conditioning. In particular the incoherent mixture of the two triples reproduces all these data. Its worst-case implication for any angle estimator is mean circular loss 1−cos(error) at least one at some θ by uniform averaging. This assumes no free copies or coherent pooling of different trials and counts every monitoring port.

## CMW2 · PROVED · Two null bounds for the same records

Measure one of X,Y on each pair by a passive basis rotation and the difference of its two occupations, zero for a double or empty pair. Use the usual Pauli matrices in the one-electron sector. Record the product in [−1,1] for every shot. Define

    Z=⟨(X+iY)_A (X+iY)_B (X+iY)_C⟩/4

by expanding into eight separate settings. Ideal Z=exp(iθ) since each raising combination is twice |0⟩⟨1| on the pair and zero otherwise.

* For any mixture of responses factoring by party given a setting-independent hidden variable, |Z|≤1/√2. Each local complex mean has modulus at most √2. This includes stochastic responses, missing particles and arbitrary shared classical correlations.
* For a common convex mixture of parity-invariant fermionic Gaussian states on the captured modes with trusted rotations, |Z|≤1/2. Indeed condition mathematically on the two C counts in the X basis. For each single outcome the remaining four-mode state is convex Gaussian. To see closure for a Gaussian component, write the occupation projector as (1±i c₁c₂)/2 for normalized Majoranas. For a remaining even word the conditional Wick numerator is the Pfaffian on the word with two appended indices, choosing their mutual entry to be 1±i⟨c₁c₂⟩ and scaling the cross entries of one appended index by ±i. Expansion in those two indices gives the original moment plus the signed appended moment. Dividing by the mutual entry gives the Pfaffian of the skew Schur complement by simultaneous row and column elimination of determinant one. This is Wick with the conditional pair entries. Ignore zero weights and iterate. Mixing updates weights positively.

For each of the two C single outcomes the AB Bell projector onto (|00⟩±exp(iφ)|11⟩)/√2 has conditional expectation at most 1/2 by GW1 with a local phase. Sum the two joint probabilities using matching signs. The sum contains the three-rail GHZ projector at phase φ as a subprojection, by expanding GHZ in the C X basis. Thus its fidelity is at most 1/2 for all φ. Maximizing over φ gives (p000+p111)/2 + |ρ000,111| ≥ 2|ρ000,111|=|Z| by positivity. No detected subensemble is selected in Z.

The classical conclusion needs settings chosen independently and local responses. A central simulator receiving all three settings can sample the full joint table by inverse cumulative probabilities. This is not a loophole-free Bell test. The Gaussian conclusion instead needs a common capture before the settings and validated quadratic readout.

## CMW3 · PROVED · One bounded-window experiment with finite statistics

Use the [ICD4](../phase-609-interaction-counter-depth/FINAL-MEMO.md) taper, dispersion magnitude 1/4, guard g=512 and ε=1/1024 on the six columns together. Thus the window extends 1025 periods at either end. Polar orthonormalization precedes the axes and gives a common six-mode capture within 2ε in operator norm. Every unit combination has baseband angular RMS bounded by (4π+π/2)/√(1−ε²) per period. Apply uniform independent vacuum attenuation of transmission η=19/20 before trusted rotations. This multiplies each three-party mean by η³ since products on disjoint modes are normally ordered with three creations and three annihilations. Assume no dark counts or cross talk.

Each rotated occupation changes by at most 4ε before loss, each difference by 8ε, and each product by 24ε by telescoping contractions. Each component of Z averages four signed expectations. Hence

    |Z−η³ exp(iθ)| ≤ η³ 36ε

using √2<3/2. The same bound holds for the derivative error since the input derivative has trace norm one. For uniform random setting the classical Fisher information is at least η⁶(1−36ε)²/2: the signed component means have squared derivative sum at least η⁶(1−36ε)², and each component uses a quarter average, bounded by the corresponding average of squared derivatives. Each bounded product gives Fisher at least its squared mean derivative by score Cauchy–Schwarz. Thus the information advantage persists across the circle.

Collect 10000 trials per setting in an independently shuffled balanced schedule under stationary independent preparations with no schedule leakage. Each component is the average of 40000 signed products. Hoeffding and a union bound give simultaneous errors ≤1/40 except with probability ≤4 exp(−12.5)<1/50000, hence complex error ≤3/80. Reject both nulls when |Zhat|>17/24+3/80. Since 17/24>1/√2 this controls false positives for either stationary independent null. The predicted lower modulus η³(1−36ε) exceeds 17/24+6/80, so the same error bound controls a missed detection. On that event of accurate estimation the angle of Zhat differs from θ by less than 0.08 radian by the tangent to the error disk of radius 3/80+η³36ε around η³ exp(iθ). The receipt compares the relative radius with a lower Taylor bound for sin(0.08). Neither rejection rule nor estimator needs fitted η. The power guarantee assumes the stated efficiency and known phase reference.

## OPEN

This does not close the device gate. The interaction area, extra coherent electrons, reference drift, calibrated receiver implementation and preparation failures remain unpriced. Test a joint drift and calibration budget and compare equal-resource alternatives before claiming a realistic advantage. The phase is encoded by the source, not an arbitrary unknown Pauli packet.
