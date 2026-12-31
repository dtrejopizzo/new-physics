# CLOSED · Counting a full coherent train

## Record check

[438-1](../phase-438-nyquist-exchange/FINAL-MEMO.md) reopens for successive packets. [Prior work](bibliography/). Priority OPEN. Period grid chosen after deriving the estimate. An initial expectation that 720 would suffice failed the arithmetic check.

## ETR1 · PROVED · Quadratic cost of deleting cross-gate coherence

Let C be a one-particle positive contraction of finite rank on a finite direct sum of time gates. Write G(C) for its gauge-invariant quasifree state. All calculations reduce exactly to the sum of the spans of the gate restrictions of its occupied vectors. Orthogonal complements are vacuum. A POVM invariant under independent gate phase changes retains this invariance on compression. Total variation below uses half the classical one-norm.

For clarity, G is the product of Bernoulli occupation laws in an eigenbasis. Its normally ordered balanced moments are minors of C by multilinearity and antisymmetry, since on distinct eigenmodes the moments are products of occupations. Unbalanced moments vanish. These monomials span the matrix algebra by the CAR and the vacuum projector product. Hence the density matrix is polynomial in C and restriction compresses C.

In an eigenbasis of a Hermitian direction X, differentiate with respect to a diagonal entry of C. The derivative of G is the tensor product of diag(−1,1) on that mode and G of the complementary compression, ordering that mode first. Indeed only minors containing its row and column contribute, leaving precisely the remaining minor after moving the mode first in each list. Terms involving that mode just once vanish against the diagonal factor, and terms omitting it vanish by zero trace. The same reasoning gives two such factors for distinct diagonal derivatives and zero for repeated ones. Thus along any contraction segment the first and second derivative trace norms are bounded by 2‖X‖₁ and 4‖X‖₁² respectively, including endpoints by polynomial continuity.

Pinch one gate against all others, writing C=D+X where D is pinched. D+tX is a contraction for |t|≤1 by mixing C with its gate sign flip. Every invariant event has even probability in t. The derivative at zero vanishes and the second derivative in absolute value is ≤2‖X‖₁² by tracelessness. Taylor integration costs at most ‖X‖₁² in TV. Ordinary occupation changes cost at most the trace norm of their covariance difference by the first derivative. Without invariance, one particle in a superposition of two gates measured in the symmetric mode detects the off-diagonal entry linearly.

## ETR2 · PROVED · Period-dependent bound

Use [NYX1–3](../phase-438-nyquist-exchange/FINAL-MEMO.md) with R=14, stationary passive network including fixed admissible path errors, and period P a multiple of 9/2 exceeding 60. Each of N=49995 pairs has fresh independent band preparations with the PCT tolerances. Condition on commands and pure components. All 2N input orbitals are exactly orthogonal by folding, since all slot times are distinct integer delays. Use their normalized wedge through one common isometry. Measure only disjoint gates of width W=59.5, with fixed common clock offset at most one. Ignore the complement. Require gate-local independent classical detector kernels obeying PCT4 on isolated inputs, including the private tag restriction. On excess counts allow any fixed local reporting rule. No dead time across gates. All events commute with gate numbers.

For a single orbital from n≥1 periods away every path center is at least nP−47≥n(P−47) from the gate. This includes the 31.5 delay span, margin 14, clock and skew. Hence its probability there is at most c/n⁴ by NYX2 and pointwise unitary recombination, where

    c=3W/[16π²β³ ((P−47)²−1/(16β²))²],   β=2/9.

At a fixed gate the total foreign occupancy is ≤16c/3 by two sides, two electrons and Σ n⁻⁴≤4/3. The two own orbitals together have at most 16c/3 in all other measured gates by the same argument. To bound the cross block, each orbital contributes an outer product of its two restrictions. Own terms have summed trace norm ≤√(32c/3) by Cauchy–Schwarz. Foreign terms cost ≤8√c by Σ n⁻²≤2. Both series bounds follow by integral comparison. Including the adjoint gives ‖X‖₁≤24√c. Earlier pinches only remove columns of this cross block.

Pinch successively and subtract the positive foreign covariance from each diagonal block. What remains is exactly the product of isolated gated laws, since block diagonal covariances factor on local even observables. ETR1 and averaging over preparations, commands and detector randomness give full-record TV at most

    δ=N(576+16/3)c.

This is a bound on the whole record before selecting retained attempts. No conditional independence of marks in the actual train was used.

## ETR3 · PROVED · Reconstruction

Use the same projected estimator as [PCT4](../phase-437-pure-contrasts/FINAL-MEMO.md). Squared Hilbert–Schmidt loss lies in [0,2], so add 2δ to NYX3 risk. The [check](checks/) reproduces the isolated bound then prints period, TV and total risk upper bounds in millionths in the [receipt](experiments/train.txt). At P=900 the total is ≤.124394 for 99990 electrons. At 720 the bound .142289 is inconclusive. The 59.5 gate does not imply a 59.5 repetition period.

## OPEN

Can local score concentration replace whole-train TV to reduce spacing? This analysis excludes interacting trains, moving optical settings, detector memory and source leakage outside the code. No hardware throughput or optimality claim follows.
