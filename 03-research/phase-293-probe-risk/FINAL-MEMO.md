# CLOSED · Mode-dependent loss and a reciprocal test

## Record check

[292-1](../phase-292-probe-score/FINAL-MEMO.md) reopens by optimizing the reciprocal moment and changing attenuation. [Search](bibliography/). Priority OPEN.

## PRS1 · PROVED · Robust score certificate

Keep the bounded four-packet realization, one incident direction, fair independent vacuum/occupied setting and target (6|e1>+5|12>+6|23>)/√97 of PSC2. Before terminal analysis allow independent vacuum attenuators with real positive transmission amplitudes A in e,1,2,3 order. Take

    (A_e,A_1,A_2,A_3,r) = (.99,.95,.85,.99,.70) ± .001 coordinatewise.

Here r is the bath amplitude of the e splitter. Nominal detection probabilities are .9801,.9025,.7225,.9801. These are design requirements, not measured values. The setting must not affect these parameters. Measure I+W on the one-charge block by rotating into its eigenbasis and recording the corresponding eigenvalue Y. Pool everything else at Y=1. In PSC2 order (four diagonals then e2 and 13), W times 10^7 is

    vacuum    −926458   280768 −200631  −90965 −756419   101313
    occupied  −964058 −1679406 −712202 −527685 −714815 −1153373

For every convex Gaussian input E Y ≤ 1.00045. On the target E(1/Y) ≤ .9994.

**Proof.** Put D_i=A_i², q_i=1−D_i, s=r². For bath occupation (h,S) with S in the complement use z=hs for vacuum and 1−s+sh for occupied. By LPR1 the diagonal weights of the linear pullback are D_e z times the product of all occupied complement q's for e, and D_j(1−D_e z) times that product omitting j for occupied j in S. For e↔2 the coefficient is r A_e A_2 times the product of q for common occupied modes among 1,3, with sign from orbital 1. For 1↔3 use A_1 A_3(1−D_e z) times q_2 if 2 is occupied, with sign from 2. Indeed the shared lost modes must coincide and the surviving amplitudes multiply as in PSC2. No other entries contribute.

The resulting matrices are separately quadratic at most in each of five amplitudes. On [a,b] replace each variable and its square by the three pairs (a,a²), ((a+b)/2,ab), (b,b²). At normalized coordinate t the weights (1−t)²,2t(1−t),t² reproduce both moments by expansion. Tensor products therefore express each pullback as a convex combination of 243 controls.

At **each control separately**, the [exact program](checks/risk.py) applies PSC1 to the sum of both W pullbacks with α=.0049383 and c=.0009. Rational congruence pivots certify the negative counts, with one permitted exceptional direction in the plus test. Only the resulting Gaussian expectation bounds are averaged, so the exceptional direction can vary. Division by two gives the first assertion. Positive definiteness of each I+W follows by two-dimensional principal minors. Pulling back (I+W)⁻¹−I and evaluating on the normalized target gives the second assertion by the same interpolation. [Receipt](experiments/risk.txt).

## PRS2 · CONDITIONAL · 40000 signal trials

Reject when the product of Y/1.00045 reaches 20 at the final sample. With fresh inputs and calibrated rotations the null product has expectation at most one, hence false rejection ≤.05. On the target the reciprocal product has expectation below .99985^N since 1.00045 times .9994 is smaller than .99985. Miss probability is ≤20 exp(−.00015 N), below .05 at N=40000 by the checked exponential series. Conditional bounds suffice under predictable drift inside the box with fresh random settings.

## Design history and limits

Post-exploration choice. Optional binary64 design((.99,.95,.85,.99)) seeds a Newton search from the previous subgradient scheme. It minimizes a surrogate, the summed target reciprocal excess plus the summed null ceiling, using log absolute determinants. Determinant signs alone admitted spurious steps and a singular solve. The retained search checks inertia and the independent rational replay certifies the rounded design. Uniform .8 efficiency was insufficient in the exploratory search, without an impossibility theorem. No global optimality claim. Higher peak transmission and nonuniform attenuation confound any attribution to optimization alone.

## OPEN

The box is assumed, not learned. The error bounds do not include calibration failure, phase errors, rotation drift or source impurities. A complete protocol needs joint error allocation and priced calibration or a statistic insensitive to the unknown response. This tests non-Gaussianity, not the macroscopic reconstruction gate.
