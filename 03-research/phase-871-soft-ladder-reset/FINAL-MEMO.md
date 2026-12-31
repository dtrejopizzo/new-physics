# CLOSED · Sublinear charge memory at fixed marginal slack

## Record check

[870](../phase-870-sequential-reference-cost/FINAL-MEMO.md) SRMC2 forces linear span at exact circular saturation. Here permit a positive per-question loss increment and charge discarded branches. [869](../phase-869-confidence-square-bound/FINAL-MEMO.md) supplies the single-use benchmark. [Search limits](bibliography/), [certificate](checks/reset.py), [receipt](experiments/reset.txt). The final block parameters were selected after testing three larger allocations. No priority claim for phase reservoirs or random walks.

## SLRC1 · PROVED · A covariant compression law

Use the ideal internal-charge model of SRMC1. Let z(ρ)=sum_n ρ_(n+1,n) on a nondegenerate ladder with zero extension. For normalized real nonnegative b supported on 0,...,W−1 define the channel with hidden integer shift s by

    L_s |n> = b_(n+s) |n+s>.

The sum of adjoint products is identity and each Kraus map has definite shift. Direct summation gives z(out)=z(in) sum_j b_j b_(j+1). A fixed output offset changes nothing. For the sine vector the multiplier is C_W=cos(π/(W+1)). Diagonal populations are replaced by b². Off-diagonals retain input dependence, so a diagonal input cannot produce coherence. In contrast measuring n exactly before translating destroys z.

This multiplier is optimal for a uniform guarantee on arbitrarily long inputs to a W-level nondegenerate output. Indeed refine any covariant channel into shift Kraus maps as in SRMC2. For R consecutive input levels let u_(n,s) be the Euclidean norm over Kraus multiplicity of the shift-s amplitudes from n. Then sum_s u_(n,s)²=1. The modulus of the coefficient transferring a particular input edge to z is bounded by sum_s u_(n,s)u_(n+1,s). For each s these amplitudes occupy at most W consecutive positions. Summing over the R−1 edges and applying the path Rayleigh bound gives at most R C_W in total. The smallest modulus is at most R C_W/(R−1), proving the limiting claim. This is not a finite-horizon memory converse.

A physical accounting within the symmetry model uses an auxiliary charge eigenstate |Q> and mutually orthogonal dump states |Q−s>. The isometry sum_s L_s tensor |Q−s> conserves charge and extends to a unitary by completing orthonormal bases within each sector. For a memory of P levels indexed from zero, Q=P−1 and dump range 0 through 2(P−1) suffice. Centering later uses only nonnegative discarded charge. Thus no fresh coherent reference is assumed, but repeated fresh invariant supplies and inaccessible waste are real costs. The memory bound counts systems carried between uses only.

## SLRC2 · PROVED · Centered propagation

Take arbitrary fixed phases, with sine amplitudes a_j on D signal levels and the initial M-level sine reference. Embed it in the central W levels with W≥M. Use the randomized Fourier grid instrument of SRMC2, subtracting a deterministic integer c_i from each output sum n+j. Within each block the cumulative subtraction after i signals is floor(i(D−1)/2). Provide B+1 guard levels on each side of the central interval, so P=W+2B+2.

On viable outputs retain only charges in [0,P−1]. More precisely after forming the Fourier label, map out-of-range totals to a failure flag with their distinct total charges dumped, and use independent uniform angle guesses thereafter. The map is completed by an invariant failure instrument on the excluded total sectors. Charge conservation is possible because the failed branch can dump the entire original total, while a success dumps c_i. Both branches report the current Fourier label. This retains its law since different totals in SRMC2 are orthogonal. On the live branches average over the recorded angles without conditioning later inputs on them. Fourier orthogonality eliminates unequal j and updates the memory by a mixture of translations j−c_i weighted by a_j², cut to the allowed window. The adjacent coherences remain real and nonnegative.

Before each reading the unnormalized live z gives expected cosine C_D z, including failed histories as zero. This follows by retaining exactly adjacent signal terms and the compensating memory edge in the first Fourier moment. No phase averaging of the signal ensemble is needed. Translations alone preserve z. At each block boundary before another signal apply SLRC1 into the central W levels, multiplying live z by C_W.

To bound clipping, regard the nonnegative adjacent entries as particles of total mass at most one. Within a block each edge follows an iid walk with increments j of law a_j², minus the stated deterministic centering. It is killed if either endpoint leaves the memory. The mean increment before subtraction is (D−1)/2 by symmetry. If all centered partial sums have absolute value at most B, the extra guard covers rounding for either endpoint. For block length L the lost mass is therefore at most

    p = 2 exp(−2 B²/[L(D−1)²]).

Indeed the centered increment log moment generator is at most t²(D−1)²/8 by the tilted variance bound. Exponentiate the partial sums after subtracting that bound per step to obtain a nonnegative supermartingale. Stop at first upper crossing or L, use expectation at most one and optimize t=4B/[L(D−1)²], then reflect. This bounds lost coherence directly, not just the probability of a classical trajectory. No conditioning on a successful record enters the risk.

## SLRC3 · PROVED · Uniform tradeoff

For N uses put J=floor((N−1)/L), S=C_D C_M. Before any reading, z≥C_M−J(1−C_W)−(J+1)p by iteration. Reporting the phasor at radius S on every use therefore gives, uniformly over coordinates and phase vectors,

    R_i ≤ 1−S² + 2[J(1−C_W)+(J+1)p].

This is an unconditional marginal bound. It asserts neither independence nor concentration of the sample average. For any fixed additive slack ε in (0,1), take L=ceil(√N), W≥max(M,π√(2J/ε)) and B≥(D−1)√(L log(8(J+1)/ε)/2), rounded up. Since 1−cos x≤x²/2, each of the two costs including the factor two is at most ε/2. Thus for fixed D,M,ε the required carried span is at most O(N^(1/4)√log(2N)). This is an upper bound, not an optimal exponent. At zero slack these parameters diverge, consistent with SRMC2.

## SLRC4 · CONDITIONAL · Single-use threshold over a long stream

Use N=100000 distinct input electrons, D=6144, M=502, L=64, W=350000 and B=198000. The check bounds p by 2(10/27)^32 from the exponent and e>2.7. The cosine lower enclosures use the alternating series of 868. With 1562 compressions and P=746002 carried levels it certifies 100000 R_i<3.939571 for every use under the ideal 870 assumptions. The exact-saturation last cut would require 614294359 levels. The rounded comparison is between sufficient approximate capacity and necessary exact capacity, not two optima at identical precision. A P-dimensional register embeds in 20 qubits, but this does not synthesize its charge operator. Each reset can use 1492003 dump levels including zero and a fresh charge 746001 in units of ℏΩ. No free energy or reset-work claim follows.

The scaling factor 100000 is the earlier one-use convention, here numerically equal to the chosen stream length. This protocol does not implement the 100000-shot disk experiment or price repeated converter error. It allows a larger blank memory than the original 502-level reference and a growing number of incoherent supplies. Finite storage noise, the occupied background and kinetic coherence remain outside the certificate.

## OPEN

Is the fourth-root scaling necessary, or can a smooth restoring interaction avoid the block overhead? Determine a lower bound robust to invariant classical histories. Priority and all four gates remain open.
