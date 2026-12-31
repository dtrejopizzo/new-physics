# CLOSED · A physical rank-one response and its alignment cost
## Record check
[Screen](bibliography/). Reopen [1729 D](../phase-1729-sign-entropy/FINAL-MEMO.md) by realizing the rank, not assuming its eigenvalue. The symmetric error threshold and exact cap radius were selected during analysis. Priority OPEN.

## AB1730A · PROVED · Complete dispersion with one surviving input direction
Take n=2g independent disk inputs, g pairs indexed modulo g. First perform the arm Hadamard and plus-X, minus-Y basis changes of [1713 B](../phase-1713-passive-interleaving/FINAL-MEMO.md) within every pair. Then mix the g copies of each of the four outgoing coordinates separately by the normalized g-point discrete Fourier matrix. Send the resulting 4g rows on b0,b1 of n slots, in any fixed bijection. Leave d empty. There are n electrons and no extra transmitter resource beyond coherent global passive mixing. Apply all three independent uniform phases per slot. The occupation word is now classical because total and rail count resolve both b occupations. Each output row has squared overlap 1/n with each logical two-column subspace by the balanced arm splitter and Fourier magnitudes. Thus every input has slot weight 2/n everywhere.

Cyclic translation of pairs induces only Fourier row phases. Swapping the members of all pairs simultaneously changes the sign of each minus row and leaves plus rows unchanged. Both changes disappear on occupation pinching. Permuting input blocks in Fock order contributes only the common permutation sign, since each block has one electron. The two operations generate a transitive action on the inputs. Consequently the entire pinched output state is invariant under those input permutations, and all single-site derivatives of the same axis coincide at the identical central state. This identity persists under any fixed postprocessing including thermal capture.

Let J be the two-by-two Fisher matrix of the full pinched record for common x,y. For small independent site displacements the tangent depends only on their arithmetic mean. In particular with a fixed input sign mask σ (logical Z flips both coordinates) the Fisher matrix is exactly
    J(σ) = (Σ σ_i/n)² J.
This also holds for the directional SLD matrix after any fixed channel, and for any fixed receiver with its own J. It does not assume that arbitrary signed records have identical higher derivatives. For a receiver selected by σ, optimize the common-direction receiver first since the tangent scaling is scalar. The rank-one statement concerns the n-dimensional space of site weights per axis, not the two physical coordinates. A fixed prior sign conjugation changes the surviving direction from all ones to any selected sign vector.

## AB1730B · CONDITIONAL · Both axes retain extensive energy
Read the total count difference between the two plus coordinates and likewise for minus. These sums are conserved by the Fourier layers because each coordinate family is mixed separately. They also commute with the pinching. Before loading the means are gx,gy and the two central variances are 3g/4 with zero covariance by [1713 B](../phase-1713-passive-interleaving/FINAL-MEMO.md): split events have signs s,t uniformly at the center, while same-arm doubles contribute zero. Pair states are independent in the even count algebra. Thus at perfect capture the per-input Fisher matrix dominates (2/3)I by the vector score Cauchy inequality (project scores onto the two centered statistics).

Use the matched [1724 A](../phase-1724-signal-comparison/FINAL-MEMO.md) loader with independent equal b-channel outputs conditional on the word, mean occupation t z+a for input z in {0,1}. Each arm has 2g modes and expected occupation g. Conditional independence gives central variance per arm
    g[3t²/4 + t(1−t) + 2a(1−a) − 2ta],
with zero cross covariance, and slopes gt. Both statistics have zero central mean for all stationary equal-rail nuisance values, so are orthogonal to regular nuisance scores. The efficient trace per input is at least
    t²/(t−t²/4+2a)>1.204.
No pilot normalization is needed for these local slopes as information bounds. This does not certify uniform estimation. The ideal trace is at least 4/3, not asserted equal to it. In contrast, for independent uniform signs the expected total trace is at most 2, since the mean squared sign average is 1/n and the unsplit input trace is 2n. At balanced signs both first derivatives vanish. Thus exceptional concentration is real even in a fully dispersed passive family.

## AB1730C · PROVED · Alignment budget for transitive designs
Let n=100000 and use the uniform attenuation ceiling τ=94000/99994 of [1714 A](../phase-1714-isolated-charges/FINAL-MEMO.md). For any fixed design with the transitive derivative property of A up to sign center c, any sign-aware decoder has per-input trace at most
    2τ (1−2 d_H(c,σ)/n)²
by contraction and A. To reach 1.627232 one must lie within Hamming radius 3483 of c or −c. For uniform signs, a list of L such designs fixed in advance, selected by any label-dependent procedure, therefore succeeds with probability at most
    L · 2 Σ_{j=0}^{3483} binom(n,j) / 2^n < L · 2^(−78199).
This counts masks whose conditional information can reach the target, not the probability of guessing a state. For guaranteed coverage by a fixed-length preselection message at least 78200 bits are necessary. Shared randomness independent of the signs can be conditioned upon. The bound is necessary only: no design here is proved to attain the target even with exact alignment. A transmitter unrestricted in its sign choices could undo the mask completely.

## AB1730D · PROVED · A different limit for arbitrary banks with noisy labels
For the same matched ceiling allow any fixed passive bank chosen from a preview of the signs, without transitivity or a list-size cap. Conditional on that preview suppose the true signs are independent with means r c_i, c_i=±1 and common |r|≤0.4. Give full labels to the decoder. For the chosen bank the genie matrix M of 1729 C depends only on the preview. Conditional averaging gives
    E[σᵀ M σ]/n = (1−r²) Tr M/n + r² cᵀ M c/n
    ≤ (1−r²)1.5751 + r² 2τ < 1.627232.
The preview and signs must be parameter independent. This includes independent symmetric sign errors of probability 0.30 to 0.70 with a uniform prior. Correlated errors invalidate the factorization: a common unknown global sign leaves the squared response unchanged despite zero individual means. The bound is on the conditional average, not every word.

## AB1730E · NUMERICAL · Decision
[Exact replay](experiments/local.txt) checks the count lower bound, sign moments, noisy threshold and integer Hamming volume. OPEN — bound the aligned eigenvalue itself, including information beyond total counts in the resolved words. The rank-one mechanism defeats inference of a common-direction gap from typical masks alone. Neither a macroscopic advantage nor a universal passive ceiling has been established.
