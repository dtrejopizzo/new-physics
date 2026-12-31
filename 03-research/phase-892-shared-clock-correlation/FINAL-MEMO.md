# CLOSED · A shared source clock buys marginal accuracy, not independent errors

## Record check

[891](../phase-891-finite-clock-band-cost/FINAL-MEMO.md) FCBC2 is single-use. [877](../phase-877-joint-error-resources/FINAL-MEMO.md) JERC1 uses charge runs and [879](../phase-879-kinetic-reference-activation/FINAL-MEMO.md) KIRA1 assumes narrow kinetic support. Here use finite-sample covariance and the actual broad band and erasures of [890](../phase-890-positive-band-emission/FINAL-MEMO.md). [Search](bibliography/), [check](checks/shared.py), [receipt](experiments/shared.txt). Block size and numerical margins chosen after derivation.

## SCKC1 · PROVED · Deferred readout without an external ladder

Keep FCBC1's known origin and independent uniform phases. Store independent outputs in distinct ports with known free propagation phases. Erasures occur before access and leave only flags. With Q as in FCBC2 the available count n in m attempts has mean mρ, ρ=0.8Q. Use invariant measurements and report independent uniform fallback angles for absent inputs. The pure kinetic packets are synchronized resources. No claim about unsynchronized sources or real-time memory follows.

Condition on n>0. By [886](../phase-886-finite-clock-support/FINAL-MEMO.md) FCS1 the best average cosine on these n inputs is (3/4) F_n with F_n the unit-shift affinity of the n-fold sum of normalized kinetic densities. The common positive fiber seed attains all sites simultaneously. A deterministic carrier shift has no effect. We give an explicit bound that avoids assuming finite rms duration after sharp spectral cutting.

Write h for the uncut inverse Fourier transform of the PFBE1 pulse, rephased to center time at 4π. Then ‖h′‖²≤(4π)² 0.9 by Plancherel. On 7≤|x|≤8 the formula in FCBC2 gives |h(x)|²<10^−8 (use M₀²<0.1, 2π>6 and x²−1/16>48). Put g=|h|1_[−8,8]/√Q. For a=1/n,

    ‖g(·+a)−g‖² ≤ [(4π)² 0.9 a² + 2a 10^−8]/Q.

On the overlap use the uncut derivative and modulus contraction. Each exposed strip has length a. Affinity increases under summation by fiber Cauchy–Schwarz, so F_n≥⟨g(·+a),g⟩^n≥1−80/n−2·10^−8 using Q>0.899. In particular, after averaging counts including zero, the per-attempt score is at least

    (3/4)[ρ(1−2·10^−8)−80/m].

Use 50 independent blocks of m=2000 to exceed 0.509 in expectation over 100000 attempts. No concentration or independent errors within each block are implied. This uses storage of up to 2000 outputs, not sequential operation of a six-level device.

## SCKC2 · PROVED · A finite shared-reference covariance law

Allow one additional independent clock of energy variance V in step units, with no fresh asymmetric ancillas. This includes reuse by protocols whose complete records induce an invariant POVM. Let e_i be reported angle minus true phase and s the expected average cosine over N attempts. Then

    (N s)² ≤ 4(V+0.015 N) Var(sum_i sin e_i).

To prove this, condition on the full erasure mask and phase list. Shift every input phase by t, keeping the test function Y=sum sin(report_i−θ_i) fixed at the original labels. After integrating the original independent Haar phases the derivative of its mean at zero is N s by changing variables. Under joint energy invariance this same shift is realized by the opposite rotation of the available kinetic packets and clock, since rail and kinetic generators add and missing inputs carry no phase. For each conditional experiment purify the clock with an idle ancilla. The derivative of the expectation is bounded by twice the generator standard deviation times the outcome standard deviation: subtract both means in the differentiated vector inner product and use that the compressed second moment dominates the square of the first by POVM dilation. This uses only a finite generator second moment. Average by Cauchy–Schwarz and use total variance. The conditional generator variance is V+n Var_p(x), with no carrier or mask fluctuation contribution. Its average is at most V+0.8 N ‖f′‖² since detuning second moments can only decrease before renormalizing the cut. Here f′=M₀ sin(s/4)/8 inside the pulse in time coordinate s, so ‖f′‖²=0.01875. This proves the claim.

If the sine errors are pairwise uncorrelated then their sum variance is at most N(1−s²) by sin²=1−cos² and Jensen. At N=100000 and s≥0.48 this forces

    V ≥ N [0.48²/(4(1−0.48²)) − 0.015] > 5929.

A single M-level consecutive ladder has variance at most (M−1)²/4 by centering at midrange. Thus at least 156 levels are necessary. Sufficiency at 156 is open. With no ladder, s≥0.48 instead requires sum variance ≥3.84 N, so the ordered off-diagonal covariance sum is at least 3.0704 N. This is a dependence certificate for this score, not a bound on each pair separately.

## OPEN

Replace block storage by a causal bounded memory. Seek attainable decorrelation costs under drift and finite reference recycling. A common synchronized source and a calibrated origin remain assumptions, and priority is open. All gates remain open.
