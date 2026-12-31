# CLOSED · Complementary exchange through an occupied field
## Record check
[Search](bibliography/). DERIVED. Reopen [1459-3](../phase-1459-exchange-test/FINAL-MEMO.md). Keep its changed exchange family. Remove all reverse-mode vacuum swaps. This is not the native phase-averaged ensemble of 1455.

## OE1460A · PROVED · Exact hierarchy on identical independent rails
Let L≥2 and C=binom(2L,L). On the L-electron sector of 2L register orbitals choose complementary occupation words A,B, one choice per pair. Prepare

    ρ(z) = (I + z |A〉〈B| + conjugate(z) |B〉〈A|)/C,    |z|≤1.

The state is positive and its one-body matrix is I/2. In fact all normal-ordered moments involving fewer than L creations and L annihilations are blind to z: connecting the words requires changing all occupations. For preparation give each word outside the one-per-pair sector probability 1/C. With remaining probability 2^L/C use a Slater product of equatorial orbitals on the pairs, ordering the A choice first. Choose the first L−1 phases independently from the cube roots' angles and the last to make the sum θ with mean exp(−iθ) equal to z. Phase averaging requires every bit difference to be the same modulo three, leaving only the diagonal and the desired pair. Fix wedge signs in pair order. Keep preparation draws private.

Use 2L parallel [1449](../phase-1449-time-bin-energy/FINAL-MEMO.md) smooth emitters and matched captures in finite gates, each with action 10 for emission and transmission η=4/5 for capture. Write ε=exp(−10), λ=1−ε, a=ηλ. The measured ports have annihilators

    √a s_i + √(ηε) e_i + √(1−η) v_i,

where s is the source, e are the normalized incident reverse modes from [1451 A](../phase-1451-complement-ceiling/FINAL-MEMO.md) and v is independent detector vacuum. Every e belongs to the actual incident field. Only these collected outputs are available to both receivers. Auxiliary inputs on the passive side are independent Slater mixtures. Equal one-body input matrices imply equal mean line energy and densities at every z under the passive propagation. For sharp seas the finite-energy estimates of 1448 apply per rail. For thermal input we use only the finite-mode statistics and make no claim of finite absolute energy for an infinite thermal state.

First suppose the selected incident modes are independent with identical occupation p and no anomalous coherence. This holds on one unconditioned gate for identical independent gauge-invariant free thermal or sharp seas. At the center the output is invariant under all common orbital rotations since the source is maximally mixed on its number sector and the bath is a function of total number. Equivalently diagonal phases give diagonality and permutations give uniformity within charge. The off-diagonal tangent acquires the factor a^L and has no other entries: the channel commutes with separate rail phase changes, and the character of |A〉〈B| occurs only once since all 2L bits differ. The output exchange matrix element is obtained by multiplying the L creation and L annihilation operators on distinct sites. Its derivative requires all 2L source factors, giving a^L. The latter derivative holds even for a correlated bath.

Write P for the central probability of L output electrons. With b=ηεp, q=a+b,

    P = Σ_{k=0}^L binom(L,k)² q^(L−k)(1−q)^k b^k(1−b)^(L−k).

This counts k missing occupied inputs replaced by k clicks from the other rails. The two nonzero score eigenvalues for a disclosed Cartesian direction are ±a^L/P, so F_full=2a^(2L)/(CP). To attain it, in the one-per-pair sector map the complementary words to a single bit by controlled NOTs from the first bit to each other bit, then rotate and count the first bit in the disclosed basis. Reject any invalid local charge or nonzero target bit. As in 1459 B this uses L−1 pair phases, preserves local charges and acts after disclosure.

For a normalized L-particle Slater effect let α,β be the A,B amplitudes. The two orbital minors have squared magnitudes det M and det(I−M), where M is the compression of the A-plane projector to the occupied orbitals. Thus |αβ|≤2^(−L) by multiplying eigenvalue bounds. The squared unscaled exchange expectation is at most 2^(1−L)(|α|²+|β|²), using both the product bound and twice-product inequality. Refine as in [1456 A](../phase-1456-passive-gap/FINAL-MEMO.md), then sum by completeness. This proves

    F_passive = 2^(1−L) F_full.

Equality follows by balanced local basis measurements with relative phases chosen for the requested axis. The 2^L one-per-pair count words have exchange expectation ±2^(1−L), all other words zero. This is a single-copy delayed scalar optimum. Both sides can store the same modes. The disk prior of 1459 C converts either optimum to mean quadratic improvement by dividing by 16.

## OE1460B · PROVED · History-dependent bounds without reverse vacuum preparation
For a finite train use disjoint gates with independent source preparations and no cross-trial receiver quantum storage. Allow classical adaptation. Past measurements can condition the incident bath. A proposed extension of the exact tangent matrix to arbitrary baths was rejected during derivation. In a number observable a single source factor can occur alongside a bath operator. For instance a product of all output numbers has a term exchanging A and B against the opposite bath coherence: on the full output word its off-diagonal coefficient comes from complementary input assignments, with nonzero amplitude product a^L(ηε)^L up to ordering sign. A bath superposition of the two assignments can therefore change that count. We use different arguments for the two receivers.

For the passive upper bound assume the finite restrictions of the incident train are Slater mixtures, including gauge-invariant quasifree seas. For the latter diagonalizing the finite covariance gives independent occupation probabilities by the determinant rule. The restriction need involve only the finite list of reverse modes. Passive evolution, counting and discards preserve Slater mixtures conditional on history by the wedge contraction argument of 1456 A and refinement of discarded counts. The input ensemble above is itself a Slater mixture. Push uniform detector loss to the source and reverse modes before mixing, by vacuum rotation as in 1451 A. Grant a flag that all L source electrons survive this loss. This event has probability η^L. All lower sectors are blind to z since losing even one orbital kills the complementary coherence. On survival the remaining circuit with the conditional incident modes is a passive Slater-assisted receiver on the original source. Hence

    F_passive(history) ≤ R 2^(1−L),      R=2η^L/C.

On the interacting side the conditional bath can be arbitrary, independent of the fresh private preparation. Measure the signed exchange S as in A, assigning zero elsewhere. Its mean can have an offset but its aligned derivative is exactly D=Rλ^L, from the distinct-rail product. At the center S² projects onto the two words. In the original rail basis, diagonal source inputs and conservation of rail totals make bath off-diagonals irrelevant for these probabilities. For a specified target word, an input word missing k target occupations has probability at most η^L ε^k of filling all target slots, conditional on any bath word. This follows by the independent rail rotations on occupation strings. Ignore all outside clicks for this upper bound. Summing gives

    E₀ S² ≤ V = R Σ_k binom(L,k)² ε^k.

Cauchy on the statistic gives F_interactive≥D²/V. Relative to the passive ceiling this is at least

    2^(L−1) λ^(2L) / Σ_k binom(L,k)² ε^k ≥ [2(1−√ε)²]^L / 2,

by bounding the sum of squares by the squared sum. At action 10 the bracket exceeds 1.97. This is relative gain, not scalable absolute precision. Even the unrestricted source information before loss is only 2/C, by A at unit transfer. The [receipt](experiments/local.txt) shows both quantities. Comparisons are uniform over each receiver's own histories. No passive ceiling is claimed for an arbitrary non-Slater resource bath.

## OE1460C · CONDITIONAL · Paid test on the occupied train
Keep L=2 and the [1459 C](../phase-1459-exchange-test/FINAL-MEMO.md) game unchanged. Both receivers now use actual occupied lines. The guaranteed one-shot center ratio exceeds 1.999, and the interactive information exceeds 0.213255. Keep 1000 random endpoint trials per axis, 98000 fresh uniform disk tests, cutoff 0.010, and an additional per-history total variation allowance 0.001 on joint labels and reports relative to the specified conditional models. This allowance must not enable unmodeled ancillary resources in later histories.

Fair endpoint signs cancel the offset, so use D in place of the training correlation. For the test with corrected polarity and y=S/4, disk symmetry gives E[tS]=D/4 and E[S²]≤V because probabilities are affine. Thus E W≥(2D−V)/16 and E W²≤17V/256, since E[t² S²]≤V/4 and S³=S. The passive conditional Fisher ceiling is unchanged. Apply the same iterated exponential inequalities with these substitutions. The [receipt](experiments/local.txt) bounds false positive by 8 and false negative by 278 parts per billion. These are sufficient model bounds, not error measurements. They include failed detection.

The test still trusts preparation privacy, channel parameters, the conditional error budget and the absence of correlated receiver memory. It does not audit the original 1455 source or exclude classical simulators with leaked labels. Next bound what preparation data can actually certify without assuming the 0.001 tolerance. All gates OPEN.
