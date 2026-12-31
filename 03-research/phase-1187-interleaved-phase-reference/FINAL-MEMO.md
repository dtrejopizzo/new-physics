# CLOSED · Charging the reference in the delayed-label experiment

## Record check

Reopen [1186-3](../phase-1186-advance-information-law/FINAL-MEMO.md) and [889-2](../phase-889-causal-port-calibration/FINAL-MEMO.md). Replace a constant reference by a path independent of the randomized schedule. The [search](bibliography/) is preliminary. See the [exact program](checks/drift.py) and [receipt](experiments/drift.txt). All constants are sufficient design choices.

## IPR1187A · PROVED · Finite minimax separation

Use [1185B](../phase-1185-late-weyl-record/FINAL-MEMO.md), D=4, independent uniform Pauli labels, correct delayed disclosure, six sharp-sea collector modes and N=100000 independent preparations conditional on the path. The disk target is x. A pilot uses the same source with known coherence 1. Before readout both types acquire the same slot-dependent phase factor exp(iθ_j) on their coherence. The receiver storing Bob has independent flagged survival 1999/2000 and depolarizing visibility v_j in [0.999,1]. The path can be adversarial but fixed before the private schedule, independent of labels and losses. In each of 100 blocks of 1000 slots the phases lie on an unknown arc of length 0.05 radians. Block origins may jump arbitrarily.

Normalize squared complex risk by NP/4=6250 with P=1/4. The memory protocol below has worst risk <2.183662 including 50000 pilot shots. Every classical record completed before label disclosure has worst risk >2.280070 even granting all 100000 slots for signals, perfect phase knowledge, ideal storage-free controls and up to 0.01 bit of advance label information per trial as in 1186. This is a sufficient separation under specified timing. The earlier quarter-bit allowance is not claimed here.

For the converse the oracle may undo the phase. Simulating a pilot by ignoring a signal and generating the known preparation cannot improve on the oracle class. For a=4/15, d(0.33||a)>0.01 bits by integer powers. Use 1186C at radius 1/8 with trace bound 0.33 and the same residual coupling as 1186D.

## IPR1187B · PROVED · Interleaved estimator

First use vacuum residuals. Independently permute each block uniformly into four groups of n=250: pilot real, pilot imaginary, signal real, signal imaginary. Use the 1185B product bits. Write w_j=v_j exp(iθ_j). In each group a successful bit has mean the selected component of w_j or xw_j. Success probability η=P·1999/2000 is constant. Combine the two pilot sample means on successes into a complex number Z and the signal means into W. Average conjugate(Z) W over blocks, divide by m=(1+L)/2 where L=0.999²(1−0.05²/2), and project to the disk. Return zero if any group is empty.

To analyze empty groups first replace their missing sample means by the corresponding group population means in an auxiliary estimator. Projected loss differs by at most four on an event of probability ≤400(1−η)^n. Conditional on assignment, let z,b be the means of Z,W for this auxiliary estimator. Because each pair of distinct groups samples ordered distinct slots uniformly,

    E conjugate(z) b = x · average over i≠j of conjugate(w_i) w_j.

Indeed expansion gives the two real dot-product terms and two signed cross terms with identical sampling weights. Swapping i,j cancels the imaginary part of the average. Its real part lies in [L,1] by the arc bound. Hence squared bias after division is at most ((1−L)/(2m))² even for different paths in every block.

### Noise and schedule variance

Conditional on a group count k>0 the selected slots are a uniform subset. For scalar means μ_i and population mean μ, the selected bit mean has variance at most (1−μ²)/k: the expected conditional bit variance contributes (1−average μ_i²)/k and sampling the means contributes their population variance times (n−k)/(k(n−1)), by the two inclusion probabilities. Empty replacement has zero variance. For K binomial (n,η),

    E[1_{K>0}/K] ≤ J = 1/((n+1)η)+3/((n+1)(n+2)η²),

by 1/k≤1/(k+1)+3/((k+1)(k+2)) and shifting binomial indices. Thus with a=|z|² and b₂=|b|² the independent conditional variances are at most J(2−a), J(2−b₂). Expanding the product of the independent centered noises bounds conditional complex variance by

    2J(a+b₂−a b₂)+J²(2−a)(2−b₂).

Write μ for the block average w. All w values differ by at most ε=0.051 by the triangle inequality, and likewise after multiplying by x. Thus each coordinate of z−μ and b−xμ has magnitude ≤ε and second moment ≤ε²/n by sampling without replacement. Each complex deviation has root mean square ≤s=0.0046. Also a,b₂≤A=1.16 since (1+√2 ε)²<A. We have L≤|μ|²≤1, E a≤1+s², E a≥L and

    E(1−a)_+ ≤ 1−L+2.1s

by factoring the difference of squared moduli. Therefore the first coefficient a+b₂(1−a) has expectation at most T=1+s²+A(1−L+2.1s). The second product has expectation at most 2(2−L). Finally the schedule variance of conjugate(z)b is bounded by its mean squared distance from conjugate(μ)xμ, at most (2.1s)² by the L² triangle inequality and |b|≤1.1. The resulting block variance is at most

    2JT + 2(2−L)J² + (2.1s)².

Divide by 100m², add squared bias, the empty-group allowance and 4N·12·4^(−48) for the sharp sea, then normalize. Projection cannot increase error. Conditional independence across blocks is used only for fixed paths. The bound thus also holds after mixing such paths.

### Check history and scope

The first coarse variance budget missed separation. Retaining the population pilot norm in both coefficients restored it. The final check uses a two-coordinate bound for the maximum group norm. No observed data were used. The pilot preparation, stable relative source convention within each slot, storage model and private random assignment remain physical assumptions.

## IPR1187C · NO-GO · No shared reference

If each slot instead has an independent uniform hidden phase, even conditional on all labels the phase-averaged input deletes the entire off-diagonal disk term. Products and any subsequent measurement are independent of x. Averaging loss over antipodal unit inputs gives at least one, attained by zero. The same obstruction holds for an unknown constant offset without any reference by simultaneously rotating x and counterrotating the offset. This explains why a reference must be provided or the target changed.

## Next decision · OPEN

Derive the phase stability and mode rotation assumptions from explicit temporal controls, or find an unavoidable detector cost that negates the finite advantage. The dense known-source problem and independent priority audit remain open.
