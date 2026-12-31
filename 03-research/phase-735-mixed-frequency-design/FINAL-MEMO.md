# CLOSED · A frequency change as an internal calibration resource

## Record check

[734-1](../phase-734-signal-only-risk/FINAL-MEMO.md) gives opposite leading orders with and without standards. Searches covered mixed detuning, multiple detunings and frequency switching. [Priority limits](bibliography/README.md). The four settings were selected after comparing 70 four-row bases. The allocation and testing alternatives were chosen during analysis. An initial gain-direction bound of 490 failed for the shifted alternative, so the proof uses 500 with a smaller perturbation. [Rational certificate](checks/menu.py), [receipt](experiments/menu.txt). No priority or hardware claim.

## MFD1 · PROVED · Signal-only leading advantage

Use the second menu of SOR1, in its order, with the same unknown stationary intercept d, gain η, known physical transfer, fresh independent preparations and rested filter each time. Index its four pulses by 0 through 3 at detuning zero, and by 4 through 7 at detuning ten. A fixed-frequency competitor may adaptively use all four shapes at its chosen endpoint frequency. The mixed receiver may use either detuning on each trial. There is no external calibration standard. One complete signal measurement costs one trial. No switching during an aperture is needed.

In common physical disk coordinates the two rows for a shape are

    (1,c,b₁,b₂),    (1,c−δ,b₁,−b₂)

acting on (d,η,ηz₁,ηz₂). Here δ is the sea mass from MIR1. The last sign is essential. An entire reflected experiment can relabel its target, but two settings in one design must agree on the target. Subtraction cancels the intercept and first phase coordinate, giving η(δ+2b₂z₂). This is not a direct gain estimate by itself.

For each action class write C for the limit of √(N R_N), where R_N is optimized worst squared disk risk. CAD1 applies by the spanning pilot argument of SOR1. For the mixed class use any spanning subset for the pilot and allow every label in the norm. The check gives

    C₀>813,    C₁₀>1295,    C_mix<85.

Indeed the lower witnesses for the two square fixed-frequency matrices use d=0.001, η=0.9 and physical coordinates (0.707,±0.707), respectively. The upper witness uses only (0,4,5,7), with the same triangle and monotonicity bounds as SOR1. Thus the limiting ratio of fixed to mixed optimized risk exceeds 91 for zero detuning and 232 for detuning ten. These are asymptotic lower bounds for these menus, not a finite-shot factor or a comparison with every possible constant frequency. The design search minimizes an upper certificate among the four-row subsets and does not claim global optimality of this subset.

## MFD2 · PROVED · A finite schedule and a large-budget separation

Use the same four mixed labels with fractions (0.16,0.32,0.36,0.16), in this order. Only one change of frequency is needed. At 100000 shots this gives (16000,32000,36000,16000). Assume time for the frequency change and resets, without charging extra reads. For other N≥25 use the largest multiple n of 25 at most N. Let V be the inverse of the exact mixed response matrix. Apply V to the four empirical means. Divide the last two outputs by the second output clipped to [0.9,1], then project onto the disk.

For action i put u_i=(0.001+c_i+||b_i||)/fraction_i, where c_i is its actual center. Define

    X=Σ u_i (V₃ᵢ²+V₄ᵢ²),   Y=Σ u_i V₂ᵢ²

using one-based matrix rows. Independence and Bernoulli variance bounded by the mean give RMS errors ≤√(X/n) for ηz and ≤√(Y/n) for η. Clipping contracts the latter. Since ||z||≤1 the RMS error of the ratio is at most (√X+√Y)/(0.9√n). The enclosure gives squared risk below 9003/n, hence below 0.09003 at 100000 trials. This is an existence bound using known transfer. It does not beat the tighter finite upper certificate of SOR2 for its regularized shifted estimator.

### Lower bound for either fixed endpoint, including feedback

For each pure matrix A choose the interior center d=0.0005, η=0.95, z=(0.5,±0.5) with the sign as in MFD1. Write θ=(d,η,ηz), p=Aθ. Take w_i a certified lower approximation of √(p_i(1−p_i)) as in the check. Write V=A⁻¹ and choose signs so that, for v=V diag(w) signs,

    |v₄−z₂ v₂| = Σ_i w_i |V₄ᵢ−z₂ V₂ᵢ| > 560.

The certificate bounds |v₁|<5, |v₂|<500 and each remaining magnitude below 510 regardless of signs. For N≥4000000 set t=0.19/√N and take θ±=θ±t v. Since t≤0.000095 these lie in the parameter set: intercept perturbation ≤0.000475, gain perturbation ≤0.0475 and numerator norm ≤0.95/√2+√2·510t<0.9. The target half-distance is at least t·560 since its second-coordinate half-difference has magnitude tη |v₄−z₂ v₂|/(η²−t²v₂²).

For every action the two probabilities differ from p_i by opposite shifts of magnitude t w_i. The one-step affinity (sum of square roots of products) is

    √(p_i²−t² w_i²)+√((1−p_i)²−t² w_i²) ≥ 1−t²

by √(1−x)≥1−x and w_i²≤p_i(1−p_i). At a shared history the policy chooses the same action distribution. Backward conditioning thus gives transcript affinity at least (1−t²)^N≥1−0.19², including private seeds and padded stopping. For equal priors the squared Bayes risk equals squared target half-distance times the integral of 2PQ/(P+Q) for transcript densities P,Q. By Cauchy–Schwarz this integral is at least squared affinity. Hence for every N≥4000000,

    N R_N,fixed > 10500,       N R_N,mixed < 9004.

This is a sufficient threshold, not the first crossing. It compares the specified fixed frequencies, not a design that jointly optimizes an arbitrary single detuning.

## Arithmetic and limits

The program reuses the [SEQ3](../phase-733-sequential-gauge/FINAL-MEMO.md) 20000-cell and Taylor enclosures for the same four physical controls. Its first six receipt lines retain the quadrature diagnostics, including two unused interpolants. For each four-row matrix the absolute row-sum perturbation is at most ε=1.5·10⁻⁷. If the rounded inverse has infinity norm m, every inverse entry error is at most εm²/(1−εm). All 70 tests verify εm<1. Axis and disk substitutions use ||z||∞≤1. Integer square roots round outwards on a 10⁻⁸ grid. The finite lower witness evaluates noise at the rounded mean decreased by 0.95ε, using monotonicity below one half. No numerical optimization is used to prove the adaptive lower bounds.

The finite comparison at 100000 remains open, as do detuning settling errors, physical transfer uncertainty, arbitrary constant detunings, and the matched signal-plane benchmark. Test the best constant detuning before attributing the improvement to switching itself.
