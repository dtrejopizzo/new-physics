# CLOSED · Marginals certify a sharp high-contrast region

## Record check

[Product theorem and notation](../phase-182-relational-minimax/FINAL-MEMO.md), [signed witness](../phase-180-algebra-certificate/FINAL-MEMO.md), [literature](bibliography/). Route 182-1 reopens for a joint channel. Priority OPEN.

## JMC1 · PROVED · Marginal guarantee without independence

Use the strategy, sign set S, subgroup K, coset count R, sector E and target T of RMM1. Allow an arbitrary joint channel Φ on E tensor power n, fixed independently of the private controls. For slot i define Φ_i by feeding the other inputs maximally mixed and tracing out their outputs. Impose the RMM1 contrast promises on these Φ_i only. Put ε_i=1−c_i and w=1−Σ_i ε_i. The minimax error is at most

    1 − max(0,w)/R.

To prove this, use normalized Choi states, with output and input-reference tensor factors grouped by slot. The reduced state of slot i is exactly the normalized Choi state of Φ_i by expanding the product maximally entangled input. On that slot let Q_i be the projector onto the span of the vectors

    (|x,x〉 + (−1)^{s_i} |x',x'〉)/√2

for one x per doublet. The expectation of Q_i is (p_i+|C_i|)/2, with p_i the mean probability of returning a basis input unchanged. This follows by summing diagonal and complementary Choi entries. The arithmetic mean bound applied to the two diagonal Kraus amplitude norms gives p_i≥|C_i|. Thus the expectation of Q=⊗ Q_i is at least w by the commuting projector union bound (on joint eigenvectors, a failure entails at least one local failure).

**Why a Choi overlap gives a channel component here.** First pinch the input into doublet labels. Average each slot independently by conjugating with a rail permutation and independent fourth-root phases and undoing at output as in ALC1. The local projectors Q_i are invariant: conjugate input and output phases cancel on equal strings and a permutation maps a doublet to another, possibly interchanging its endpoints. Pinching leaves the tested vectors within a single input label. Hence the Q expectation is unchanged.

In the resulting Choi matrix, vectors |x,x〉 in every slot have no couplings to unequal output and reference strings, by the independent rail phase average. In this equal-string subspace there are no off-diagonal terms between different tuples of doublet labels by pre-pinching. For each tuple the remaining matrix is invariant under independently exchanging the two members of each doublet: the permutation stabilizer contains such a swap in every slot and the two fermionic signs cancel on |x,x〉. It is therefore diagonal in the binary character basis, since simultaneous eigenvectors of all bit translations have distinct joint eigenvalues. Permutation transitivity gives identical weights on the same character across label tuples. These arguments use a uniform monomial group average (the phase group is normalized by permutations).

Consequently Q is a reducing subspace and the normalized Choi matrix restricted there equals its Q probability times Q/rank(Q). The latter normalized projector is exactly the Choi state of local label pinching followed by Z_s, by vectorizing the signed label projections. Positivity of the remainder gives a completely positive component, without converting average fidelity to worst-case error by an unsupported dimension-free estimate. Pre-applying T and guessing a coset as in RMM1 now proves the guarantee. No control uses the hidden string.

## JMC2 · PROVED · Exact converse in the high-contrast region

If w≥max_i ε_i, the minimax error is exactly 1−w/R. Use the same block pinching and signs as the RMM1 adversary but draw one joint bit-error pattern. With probability w no bit flips, and with probability ε_i only bit i flips. Each marginal contrast has the required magnitude c_i and prescribed sign. This adversary can draw its error pattern before any input. In particular it needs no backward signaling.

After averaging the sign histories the largest error-pattern weight is w/|S|. The orthogonal Kraus and labeled entanglement proof of RMM1 applies with α=2^n w/|S|, giving success at most w/R against the controlled projector. This proves sharpness even if the noise is restricted to mixtures of product channels conditional on each history.

At two uses with one stable unknown sign and K=S, equal floors c≥2/3 give exact error 2(1−c), compared with 1−c² for products. The strict gap (1−c)² for c<1 disproves the product guarantee from marginal contrasts alone. At c=99/100 the two errors are respectively 200 and 199 parts in ten thousand. The worst case here separates faults rather than making them simultaneous.

## Scope and next test

The hypotheses concern the unconditioned marginal channels of a fixed joint map, not a promise on adaptively selected success records. In particular the finite USM2 pilot confidence calculation cannot simply be reused for correlated shots. At lower contrast the no-fault pattern need not be most probable. Determine whether random correction of other patterns improves the minimax guarantee there, and what the larger sector dimension changes.
