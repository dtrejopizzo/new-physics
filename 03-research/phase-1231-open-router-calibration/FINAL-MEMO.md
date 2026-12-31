# CLOSED · Open passive scattering without a bath model

## Record check

[Design](DESIGN.md), [screen](bibliography/), [drift protocol](../phase-1230-coherent-router-drift/FINAL-MEMO.md), [memory test](../phase-1228-untrusted-memory-readout/FINAL-MEMO.md). We extend the router, keeping the internal packet experiment trusted. On each launch and command the d output annihilators after relabeling are

    b_i = Σ_j U_ij a_j + e_i,

where the e_i are annihilators from an orthogonal external one-particle space, and the b_i satisfy CAR. Thus U is a contraction. The external space may be infinite; only the span of the d external components enters the output algebra. The scattering law is independent of the current input and trial type conditional on history and command. External outputs are inaccessible. The detector memory is a spectator during scattering, with no additional communication from discarded outputs.

## OC1231A · PROVED · Exact pilot law

Prepare a uniform independent binary occupation string X on d inputs and measure the output occupations Y. Conditional on the scattering map, the pilot is fresh and independent of the external state, which need not be thermal, quasifree or number conserving. For every subset C,

    E (−1)^(Σ_{i in C}(X_i+Y_i)) = |det U[C,C]|².

Indeed multiply the output parity product Π_{i in C}(1−2 b_i* b_i) by the input parity sign and average. Each input label in C must occur as both a creator and annihilator. An unpaired occurrence has zero diagonal and a missing label leaves a fair sign uncanceled. A term with fewer than 2|C| factors cannot contribute. In the top term the output occupation product is normally ordered by CAR for distinct orthogonal modes. All slots must therefore use exactly the input labels C on each side, leaving no bath operator. The alternating sums give the determinant times its conjugate, multiplied by (−2)^|C| Π_{i in C} X_i. The signed average of the latter factor is one. This argument uses the occupation basis on the finite input algebra and holds for any independent external state.

Expand the indicator that all bits match as the product of the d individual parity equality indicators. The exact pilot failure probability is

    f = 1 − 2^(−d) Σ_C |det U[C,C]|².

In particular the test bath may differ from the pilot bath without changing the inferred law of this statistic. No independent-error approximation is involved.

## OC1231B · PROVED · Uniform transfer to correlated test inputs

Let I be the sum of off-diagonal squared entries of U, E=d−Tr U*U the total escape weight, and W=I+E. For a uniformly sampled subset C write L(C)=|C|−||U[C,C]||_F². Then

    E_C L = I/4+E/2 = J/2,    J=I/2+E,    0≤L(C)≤J.

For the upper bound sum both the row and column expressions for L. The two directed cuts together cost at most I and each missing row or column mass sums to at most E. For the mean use inclusion probabilities 1/2 on the diagonal and 1/4 elsewhere. The determinant squared is at most exp(−L) by contraction of the singular values. From OC1231A and the chord from zero to J,

    f ≥ (1−exp(−J))/2.

Now dephase the test inputs and outputs by the ideal endpoint signs of CR1230A. On every fixed input string, each output bit error has probability at most 1−|U_ii|². For an empty input i, the term U_ii a_i vanishes on the state and the remaining annihilator has squared norm 1−|U_ii|². For a full input use the creation operator instead. Conditioning on the input string may steer the bath and the detector memory arbitrarily. The union bound gives mismatch at most min(1,W)≤min(1,2J). With the external outputs traced away, the sum of unnormalized detector memory states over all output strings equals its pre-scattering marginal on that input block. Hence the correct output block differs from the ideal memory state by precisely the positive sum of wrong blocks. The half trace distance to ideal output with memory is the mismatch probability. This justifies use of the same bound for every final POVM, without a classical independence assumption on detector memory.

The ratio of min(1,2J) to (1−exp(−J))/2 is largest at J=1/2 by monotonicity on either side, with the zero case exact. Thus

    worst output variation ≤ [2/(1−exp(−1/2))] f ≤ 5.1 f.

The bound is independent of both dimensions and averages over commanded routes. It concerns classical counts after dephasing with spectator memory. Coherent recovery of the lost electronic state is not inferred.

## OC1231C · PROVED · Paid drift test with imperfect comparison

Use the conditional protocol of CR1230B but with pilot probability 1/5 for each of 100000 launches. Pilot count is random with expectation 20000. Let u_i be the predictable probability of a comparator failure flag given a pilot, and assume |u_i−f_i|≤0.0005 where f_i is the ideal pilot mismatch averaged over commands. For example a bound of 0.0005 on the probability of a corrupted full comparison suffices. This bound is a trusted resource, not an estimate produced by these launches. Keep the endpoint sign and gate allowances of CR1230B totaling 0.0015 in reward, with independent gate residuals at capture distinct from the router bath. For the comparison to ideal routing first trace out the router bath in the reference experiment. The remaining ideal experiment must satisfy UM1228's conditional local null and control privacy.

Require at most 18 pilot failure flags and total test reward divided by **all** launches above 0.196. On paths with predictable average u_i≤0.0025, the null average drift is at most

    0.8 [0.2+0.0015+10.2(0.0025+0.0005)] = 0.18568.

For power assume predictable average u_i≤0.0004 and ideal target triple survival at least 0.90 on average, with the same honest alternative model as before. The lower average drift is

    0.8 [0.27−0.0015−10.2(0.0004+0.0005)] = 0.207456.

Both tails for a reward deviation of 0.01 are bounded by exp(−5). The pilot exponential bound of CR1230B now uses compensator Σ u_i/5. At t=−log 2 passing with average above 0.0025 costs at most exp(18 log 2−25). At t=1 failing under the alternative costs at most exp(8(exp(1)−1)−19). Both are below exp(−5). By union bound each directional error is below 1/50. See the [exact constants and permutation controls](checks/open.py) and [receipt](experiments/open.txt). The finite controls are arithmetic cross-checks; the operator proof covers general passive scattering.

## OC1231D · NO-GO · Calibration with copied pilots

If the bath knows each pilot string, swap all input rails with external rails containing that same string on pilots. Then every comparison succeeds despite U=0. On a test with external vacuum and a nonempty input the mismatch is certain. The passive map itself never changes. This separates pilot independence from scattering stationarity. A detector receiving discarded bath outputs could also obtain information outside the calibrated interface, which the spectator argument does not cover.

## OPEN

Derive source and comparator guarantees from actual devices, price departures from passive propagation and test the full architecture comparison. No data or priority claim.
