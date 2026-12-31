# CLOSED · Aperture growth for finite-output tomography

## Record check

[665-1](../phase-665-parallel-exchange/FINAL-MEMO.md) reopens on the positive-band class of [601](../phase-601-moment-minimax/FINAL-MEMO.md). Unlike [603](../phase-603-timing-budget/FINAL-MEMO.md) the aperture grows and the budget limits outcomes per copy, not the catalog. [Search limits](bibliography/README.md). The dyadic schedule and Fisher converse were selected during analysis. [Finite checks](checks/blocks.py), [receipt](experiments/blocks.txt).

## GAP1 · PROVED · Tradeoff and resource convention

Take a known angular carrier ω₀>W>0 and half-bandwidth W. Remove the carrier and use dimensionless time Wt. On the resulting spectral interval from −1 to 1 impose the 601 second moment bound M² with fixed M>π/2. Thus physical RMS time is at most M/W. Observe N independent preparations inside a centered window of duration T, a=WT/2. Each local input is QρQ plus a vacuum flag for the missing trace, Q restricting time to this window. Allow arbitrary adaptive single-copy POVMs with at most fixed k≥2 outcomes per copy and classical history only. No persistent quantum memory in the converse. Loss is full original-state squared Hilbert–Schmidt norm.

For a comparable to N^γ with fixed γ>0, the minimax risk has order

    N^(−1/2) + a^(−2).

The upper bound holds for every a>0. Its binary ideal POVMs also admit the calibrated implementation below with additional apparatus. The aperture lower bound permits collective measurements but the statistical lower bound does not. No matching assertion for fixed or subpolynomial a follows.

## GAP2 · PROVED · Low-cost block measurements

Let P be band projection and τ=P QρQ P. In the spectral Dirichlet sine basis indexed from one let p_j=ρ_jj. By the derivative form in MMR1, Σ j²p_j≤L₀=4M²/π². Also

    ‖τ−ρ‖²_HS ≤ 4 Tr((I−Q)ρ) ≤ 4M²/a².

Indeed split ρ−QρQ into (I−Q)ρ and Qρ(I−Q), use ρ²≤ρ and contract by P. Thus no regularity of the abruptly gated spectrum is assumed.

Group indices from r through 2r−1 for dyadic r. Keep upper blocks r≤s with rs≤D, D a power of two, and reflect. Since |ρ_jk|²≤p_j p_k by positivity, the omitted squared mass of ρ is at most L₀²/D². On the kept entries the squared bias of τ is at most the preceding aperture bound.

In each r by s block use s matchings from row b to column (b+t) mod s, with zero-based indices and t from zero through s−1. For one matching let V be the sum of its matrix units with independent fair signs. Its norm is one by orthogonality. Measure the real or imaginary Hermitian part of V by a binary sign with expectation equal to that part's expectation in τ. Explicitly compress the Hermitian part H to QPH P Q, zero on the vacuum flag, and take effects (I±QPH P Q)/2 with the identity on the flagged space. Multiplying the observed sign by each matching sign gives an unbiased estimate of the corresponding real or imaginary entry (use Tr τ V to fix orientation). This works also within a diagonal block, including reverse pairs, because distinct signs are orthogonal in expectation. Hermitian symmetrization contracts squared error.

With n visits per matching and quadrature, expected block error is at most 2rs/n. A calibrated scalar estimator with mean squared error ≤C/n for each randomized signed coordinate works equally well. In either case reflecting costs at most another factor two. Allocate

    w=2^ceil(i/2) s for r=2^i,    n=floor(N w/(16 D s)).

Indeed Σ w≤2D Σ_{i≥0} 2^(−floor(i/2))=8D by geometric summation. Thus 2Σ sn≤N. For N≥32D the floor retains at least half. Total variance or squared estimation error around the kept τ entries is at most

    128 C D Σ (r s²/w)/N ≤ 1024 C D²/N

since r s²≤w². Using squared triangle on the kept part and the trace completion described below gives risk at most four times

    L₀²/D² + 8M²/a² + 2048 C D²/N.

Project onto positive matrices of trace at most one on indices through 2D−1. This convex set contains the compression of ρ. Then spread the missing mass over arbitrarily many orthogonal unused band modes with squared norm ≤L₀²/D². Orthogonal compression gives total error before spreading no larger than the unprojected bound. Squared triangle gives the stated factor four for this latter estimator. Use this latter estimator throughout.

Choose D the largest power of two ≤N^(1/4). This proves the upper order for large N. The number of distinct mode pairs used across matchings is O(D log D) by summing rs over blocks. Arbitrary signed coherent combinations still cost control resources.

## GAP3 · CONDITIONAL · Calibrated realization

Assume coherent sorting of the finite span of the Q-restricted first 2D−1 band modes into a register, with its complement and vacuum mapped to an orthogonal flag. This channel preserves every required contraction expectation since the contraction vanishes off the span. For a sorted contraction H' including the zero flag block, dilate it to

    C = [[H', √(I−H'²)], [√(I−H'²), −H']].

The input occupies the first summand. Functional calculus gives C²=I and the Pauli Y on the summand label anticommutes with C. Apply PEX1–2 to C. For an entry with matching sign ξ use ξA−zB in the scalar recursion clipped to the interval from −1 to 1. Require the electronics and transfer committed independently of the current matching signs, though they may depend on the block, quadrature and history. Then averaging over signs yields drift G(entry−z) with G≥.328. The squared innovation is bounded in expectation by 2(2.4+1+2.4²) using PEX2. The same induction gives C/n in GAP2 with C=2(2.4+1+2.4²)/.328² as a risk constant. All coordinates of a matching reuse the same record. A fresh independent memory each trial suffices. The realization assumes scalable flip and dilation controls, including preparation of a flag register for vacuum. Its time and slew are not bounded by the four-rail clock.

## GAP4 · PROVED · Bounded-outcome lower bound

Even give the detector the whole line. In the first d+1 sine modes take real pure states ψ=(√(1−‖u‖²),u) with |u_j|≤b d^(−3/2)=h. A fixed b≤1/4 small enough that 1+4b²≤L₀ suffices by the moment sum. The derivative map J of ψ has squared norm ≤2. For each POVM effect E with probability p, the squared probability gradient is at most 4‖J‖² ‖Eψ‖²≤8p. Hence conditional Fisher trace ≤8k, including zero events by omission. Adaptive score increments have zero conditional mean, so the transcript trace is ≤8kN. Independent design randomization may be conditioned upon.

Use independent prior densities cos²(πu_j/(2h))/h on the indicated intervals. Direct differentiation gives joint prior Fisher trace dπ²/h². For any estimated real first-column entries v_j below the diagonal the target is f_j=u_j√(1−‖u‖²), with derivative in coordinate j at least 1/2. Integration by parts against the joint prior and likelihood gives E[(v_j−f_j) score_j]=E ∂_j f_j, since the prior vanishes at the endpoints. Bounded estimates suffice by clipping. Zero likelihood terms have zero first derivative by positivity. Summing and using Cauchy–Schwarz and the zero conditional likelihood score gives HS risk at least

    d² / (4(8kN + π² d⁴/b²)).

Take d=floor(N^(1/4)). The argument allows unlimited classical feedback but excludes coherent storage across copies.

## GAP5 · PROVED · Delayed coherence lower bound

Take a smooth compactly supported spectral unit vector u strictly inside the band with derivative norm below M. Such vectors approximate the first sine mode by cutting off in endpoint strips of width δ with cutoff derivative O(1/δ), since the mode vanishes linearly there. Translate the time packet by 3a and orthogonalize against u, normalizing to v. Repeated integration by parts on the smooth spectral density gives overlap O_m(a^(−m)) for every integer m. On the aperture the translated packet has modulus O_m(a^(−m−1)) by the same argument applied to u, hence ‖Qv‖=O_m(a^(−m)). Its spectral derivative norm is at most 4a for large a by the product rule.

Use the two pure vectors √(1−t²)u ± tv with t=c/a and fixed 0<4c<M−‖u'‖. Both satisfy the budget. Squared HS separation is 8t²(1−t²). The local density difference consists only of the two cross terms and a compensating vacuum weight, hence trace distance ≤4t‖Qv‖. Telescoping tensor products bounds N-copy distance by N times this, tending to zero for polynomial growth by choosing m>1/γ. Equal-prior error tends to one half since every effect difference is bounded by trace distance. Wrong nearest-state decoding costs at least one quarter the squared separation. This proves the second lower term.

## OPEN

Price the signed mode sorter and compare with receivers retaining quantum memory. The crossover WT of order N^(1/4) concerns independent shots at fixed dimensionless moment budget, without a bound on total elapsed time, and does not establish optimal passive detection or novelty.
