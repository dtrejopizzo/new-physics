# CLOSED · Balanced-sector loss and parallel charge controls
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1457-3](../phase-1457-charge-decoder/FINAL-MEMO.md) with the identical 32-mode experiment and [1456](../phase-1456-passive-gap/FINAL-MEMO.md) passive class. Post-design changes include reserving loss for both score signs and eliminating the last bit when only extreme counts alias.

## BG1458A · PROVED · Balanced-sector constraint
Choose an even n from 4 through 16 and a set of n sites containing n/2 of each sign. Use exactly the 1456 B amplitudes in the n-particle sector with vacuum outside the set. Here k counts signal slots, reversing the bypass convention of 1457. Split the single-replacement column into its constant component u₁, component v along the normalized sign vector and remainder z. Write a=(u₁+v)/√2 and b=(u₁−v)/√2. The summed minor identity before the triangle bound in 1456 gives

    |(n−1)u₁²−v²| ≤ ||z||² + h(|u₀|²+|u₂|²) + H = R,

where h=ceil(√binom(n,2)) and H is the double-word mass defined there. This follows by moving the squares of the remaining coordinates to the other side in a real orthonormal basis. The left expression inside the modulus is (n−2)(a²+b²)/2+nab. Since n|ab|≤(n−2)|a|²/4+n²|b|²/(n−2),

    C|a|² ≤ J|b|² + R,     C=(n−2)/4, J=(n−2)/2+n²/(n−2),

and conversely with a,b exchanged. This avoids bounding any component outside the statistical support by its probability.

## BG1458B · PROVED · A larger passive deficit
Factor out f=(2/5)^16/16 from central weights. In the two-dimensional accepted space of 1457 B for k=1,2 the central eigenvalues in these units are binom(n,k)2^(−k) times A_k and B_k where

    A_k=(32+n+4k+4k²/n)/5,    B_k=4k(n−k)/(5n(n−1)).

The centered sign vector has zero sum. The score is therefore purely off-diagonal with eigenvalues ±t_k where

    t_k=2(2+4k/n)√[k(n−k)/(n−1)] / [5(A_k+B_k)].

Thus a,b are the two score coordinates for k=1, in either order. The central matrix is not diagonal there in the score basis. Its minimum eigenvalue is 2/5, so the loss identity bounds the contribution below by 2/5 times the squared residual in that basis. The z directions have scores ±1 and the same minimum weight. At k=2 the accepted space has minimum weight (n−2)/5, which controls the residual norm on that whole space including the constant coordinate u₂. At k=0 the only amplitude u₀ has score zero and weight (32+n)/5. Every double word in H has score ±1 and weight 2/5, shared among at most 17−n choices of a missing site. None of these doubles was charged in 1456 C because removing one site from a balanced set of size at least four leaves both signs. No single-word sector overlaps those earlier sets.

For branch score x choose radius r below min(t₁,t₂−t₁,1−t₁). Outside both r-neighborhoods of ±t₁ the loss divided by f is at least (2/5)r²(|a|²+|b|²). Inside the neighborhood of a reserve (2/5)r²|b|² first. The remaining loss is at least D(J|b|²+R) with

    D=min{(2/5)[(2t₁−r)²−r²]/J,
          (2/5)(1−t₁−r)²/(17−n),
          (32+n)(t₁−r)²/(5h),
          (n−2)(t₂−t₁−r)²/(5h)}.

Indeed the other k=1 score is at least 2t₁−r away, k=2 at least t₂−t₁−r away, and the remaining distances follow from their listed scores. Apply A and interchange a,b for the other neighborhood. Completeness sums the two squared amplitudes to two per set. Hence each n adds at least

    2 binom(8,n/2)² f min((2/5)r², CD).

The [arithmetic](checks/local.py) encloses the positive roots to width 10^−8, checks strict order and selects the best certified bound among 99 admissible radii per n. Adding the disjoint 1456 floor gives

    F_full − F_passive > 147507 / 10^12.

This raises the certified floor by a factor exceeding 3.48. It does not estimate the actual optimum or establish experimental resolution of this gap.

## BG1458C · CONDITIONAL · Nineteen interaction windows
Keep 1457 A–B but read only ceil(log₂ n) bits of the total for two nonempty registers. For n a power of two, residue zero can mean zero or n. Both are unique product words, incoherent with one another by the uniform phase average, so count the registers directly on this branch. All other residues identify the total. The [receipt](experiments/local.txt) bounds the number of pair phases by 32+140+50=222.

Assume simultaneous independently programmable commuting charge couplings, exact passive rotations, storage, counters and feedforward. Use one window for all 16 parity pointers, with opposite ±π phases on the two data modes per site. Fuse both sign groups in parallel, running all fusions even if a rejection occurs in the other group and ignoring redundant results. Each of seven rounds takes one diagonal controlled increment window in the Fourier basis and one controlled rotation window. The real bit rotations all use the same Y eigenbasis, so a single basis change and simultaneous path-dependent phases suffice, with separate passive path offsets. Finally use at most four sequential pointer windows. These 19 windows omit passive switching and readout times. The joint dimensionless generators have norm ≤16π for parity by the difference coupling, and ≤2π thereafter on the intended one-electron registers by path exclusivity and principal angles. On the entire Fock space the sum of individual absolute angles always bounds the norm. For the 1457 sine-squared pulse multiply these bounds by 2ℏ/T for peak and 2πℏ/T² for slew. Signed controls are assumed.

If every charge angle error is bounded by δ, simultaneous parity costs at most 32δ in isometry distance. Later each register activates at most one term per window in the common diagonal basis. Thus fusion costs ≤28δ and total reading ≤8δ. Telescope with ideal prefixes and actual suffixes so the occupation bounds need hold only on ideal branch inputs. Deferred measurements make the estimates uniform across branches. Total distance is ≤68δ. By 1457 C the information loss is at most 4(68δ)². At δ=2.8·10^−6 radians this is below the improved passive floor. The tolerance is sufficient only and excludes crosstalk. Next seek a bound that exploits typical mixed-sign sectors or a resource-matched observable separation at finite shots. All gates OPEN.
