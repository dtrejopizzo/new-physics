# CLOSED · A strict binary clock with one waiting register

## Record check

[671-1](../phase-671-collective-extraction/FINAL-MEMO.md) left serialization open. Unlike [669](../phase-669-persistent-memory/FINAL-MEMO.md) there are no short side slots. [Search limits](bibliography/README.md). The finite design, frame size, isotropization and local risk comparison were selected during analysis. [Arithmetic](checks/binary.py), [receipt](experiments/binary.txt).

## BEX1 · PROVED · Integer score accumulation

Use independent [ITR3](../phase-670-interface-tangents/FINAL-MEMO.md) mixed outputs at S=8 with the same 127 real coordinates z. The accessible algebra per arrival is two eight-dimensional blocks. The flag is read internally. No data-dependent side channel is available. Each slot admits one arrival and exactly one external output bit. The only quantum carry is one eight-dimensional register. Allow internal classical control, resolved within-slot measurements and a predetermined clock. Classical competitors may have unlimited classical carry but must consume each mixed output separately, with no persistent quantum resource. The unknown lies near zero. All Fisher and locally unbiased statements are at zero.

Within a frame of B=2304 arrivals use CEX3 greedy pairing, retaining the newest arrival on mismatch, reading any leftover singleton at the end. Measure singletons in the computational basis. On equal flags measure the antisymmetric space in the normalized coordinate wedges. On the symmetric space use effects

    (1/2) |ii><ii| for each i,
    (S²/2) E_ξ |v v><v v| as an ensemble of separate effects,
    v_j=ξ_j/√S,  ξ_j independent uniform fourth roots.

Each phase outcome carries its probability weight in the displayed average. For matrix entry ij,kl the phase term is half the indicator of equal unordered multisets. Adding the diagonal term gives (δ_ik δ_jl+δ_il δ_jk)/2, hence the symmetric projector. Global phase can be fixed, giving 4^7 phase outcomes. This is a finite POVM, not a low-complexity implementation. Equal product vectors have summed reduction purity four, wedges two. Thus the pair optimum is attained.

For each flag store the sum R of the one-site reductions of normalized effects, as in CEX1. The pair contributions are two copies of the same pure projector or the sum of two coordinate projectors. Each entry of S R has integer real and imaginary parts. Both blocks together need 2S² real integers by Hermiticity. Each magnitude is at most BS by positivity and trace. A signed 17-bit word suffices even under the looser bound 2BS. The frame score in direction H_j is 2 Tr(R H_j), with the two blocks assembled into R. This includes flag contributions. Indeed each complete flag and outcome path has a product effect after regrouping its sites, and differentiation adds its site scores. Forgetting all details but the sums preserves the score exactly at zero: summing likelihood derivatives over a fiber with constant score multiplies its probability by that score. This is local Fisher sufficiency only.

A buffer has 2176 bits. While filling one, transmit the preceding buffer one bit per slot with fixed padding. Two buffers plus a three-state empty/flag-zero/flag-one indicator use 4354 data-dependent classical bits. The predetermined frame counter, configuration program, transient output decoding and measurement ancillas are outside this carry count. The first frame emits dummy bits. At a frame boundary any pending singleton is included before switching buffers. No quantum carry crosses frames.

## BEX2 · PROVED · Isotropic internal information

CEX3 gives expected matching count P=B/3−(2/9)(1−(−1/2)^B). Equivalently the probability q of a pending register updates to 1−q/2 from zero and a match has probability q/2. The full trace per decoded arrival is

    r=60+56 P/B,     78.66 < r < 78.67.

The flag coordinate Z tensor I has information four per arrival since its score is twice the signed flag imbalance. It is uncorrelated with internal scores, whose conditional means given flags vanish.

To compare all internal directions use pre-shared independent random basis choices for each flag, fixed throughout the frame and known to the decoder. Implement the above effects in those bases, so the stored entries are still integers in local coordinates. Use first a signed Pauli permutation induced by a unitary sending the 63 nonidentity three-qubit Paulis uniformly onto one another up to sign, then an independent uniform Pauli conjugation in physical coordinates. Such a finite group action exists: single-qubit Hadamard and phase gates rotate each nonidentity factor to Z; controlled-NOT conjugations reduce a product of Z factors to one Z and swaps move it to any rail. The induced signed permutations form a finite transitive action modulo signs. Independent Pauli signs kill cross terms between distinct strings since their product is a nontrivial commutation character. Uniform permutation equalizes all diagonal entries. Independent choices kill cross-block terms. Flag symmetry gives equal expected traces in the two blocks. The orthogonal change between block coordinates and normalized sum/difference Pauli coordinates preserves this scalar form. Thus the per-arrival Fisher matrix including the public random seed is

    diag(4, (r−4) I_126/126).

No seed depends on the incoming states. The estimate uses the inverse basis change after decoding. Randomization is part of the experiment, not a guarantee for every fixed seed.

## BEX3 · PROVED · Finite local risk advantage with paid final output

Take 43 frames, the last used only to drain the previous buffer. This charges N=99072 slots including ignored arrivals, of which L=96768 supply decoded data. Let F be L times the preceding matrix. The estimator F inverse times the total decoded score evaluated at zero has mean zero there and derivative of its mean equal to identity because the score covariance is F. Its expected squared Euclidean coordinate error at zero is exactly

    (1/4 + 126²/(r−4))/L.

For every classical-carry competitor even grant a complete public transcript of all internal classical outcomes and flags. ITR3 gives conditional Fisher trace at most 60 per arrival; the flag accounts for four after refinement. Conditional scores are centered, so the full internal Fisher trace is at most 56N and the flag Fisher information at most 4N. For any estimator locally unbiased at the origin the expectation of each error times its coordinate score equals one. Cauchy–Schwarz separately on the flag and the sum over internal coordinates therefore bounds risk below by

    (1/4 + 126²/56)/N.

This includes adaptive separate measurements. The origin is full rank, so finite-copy likelihood derivatives are dominated by a finite multiple of the base probability, justifying differentiation for finite-risk estimators. The ratio is below .77. The same ratio holds for locally unbiased estimation of the density in the linear tangent coordinates because the derivatives 2H_j/16 are orthogonal with equal squared HS norm. No positivity constraint on the score estimator is asserted.

The strict comparison uses only the prescribed mixed outputs, the local unbiased criterion and an abstract clock with adequate within-slot processing. It does not establish global minimax improvement, a comparison with access to the original pure input, a minimum carry size, or a feasible electron device. The public flags in earlier phases are here internal until encoded in the scores.

## OPEN

Replace the large pair POVM by a resource-priced, noisy electron instrument and test robustness away from the origin. The four program gates and independent priority remain open.
