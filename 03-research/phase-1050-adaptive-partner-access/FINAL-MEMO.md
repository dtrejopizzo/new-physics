# CLOSED · Adaptive access before and after observing a plane

## Record check

[Design](DESIGN.md), [search](bibliography/), [check](checks/adaptive.py), [receipt](experiments/adaptive.txt). [1049](../phase-1049-continuum-partner-rank/FINAL-MEMO.md) routes 1 and 2 reopen with classical selection trees. Numerical ranks chosen after bounding the scores. Priority OPEN.

## APA1050A · CONDITIONAL · Timing and effect trees

Keep CPR1049A with preset labels and the uniform phase torus. Work first in the projected reference of CPR1049B. Its spectator is fixed and independent and can be absorbed in the apparatus. Use finite classical trees with arbitrary quantum memory and normal operations on granted modes. No coherent address queries. Operations cannot touch ungranted modes. Each prefix has a positive effect E on the input in the algebra granted so far, equal to the sum of its descendant leaf effects. This follows by pulling back the identity through the prefix instrument and using trace preservation of subsequent branches together. This effect condition alone suffices. Independent randomization is allowed by conditioning. Finite trees need no bound on the number of leaves. Each leaf reports a phase.

For a derivative in the signed arm direction write ρ for the full projected triple state. At each leaf a self-adjoint symmetric score L for its granted marginal yields derivative Re Tr ρ E L. Hence the total classical Fisher information is bounded by

    Σ_leaves Tr ρ L E L

by Hilbert–Schmidt Cauchy–Schwarz, with zero probability terms omitted. The square root of this expression is a seminorm on leaf-indexed operators (stack the matrices √E L √ρ). One cannot simply average fixed-span Fisher bounds over selected spans. For example let a visible fair bit identify which of two hidden coins has bias 1/2+t, the other being fair, conditionally independent. At zero a preset coin with the bit has information 2, selecting the indicated coin gives 4.

## APA1050B · PROVED · Fresh blocks preserve the extensive guarantee

At a prefix choose a previously untouched block of slots and a partner subspace within it before any access to those slots. Grant the planes and the two label projections of that subspace as in CPR1049B. The blocks partition the stream along each path (append unused slots with zero requested partners). The sum of requested ranks is at most k on every path. The enlarged branches can simulate the original operations. Use the sum of block scores for L, since disjoint projected blocks are even products. For a block entered at prefix E₀ its score S is centered and independent of prior slots. In the expanded quadratic sum its cross term with the sum A of earlier scores vanishes: summing all descendants gives Tr ρ A E₀ S=0. Its diagonal contribution is Tr ρ S E₀ S = Pr(prefix) times the block score variance. These factorizations use even scores, so CAR ordering introduces no sign. Summing yields

    J ≤ N₀ P + 2k(T−P),    P=2/7, T=3/5.

Here P and T are the plane and full triple variances proved in TPS1043C and CPR1049B. Thus the preset rank guarantee survives classical feedback across fresh blocks even with coherent memory.

## APA1050C · PROVED · Retrospective access to the stored bank

Now grant all planes at the outset. Allow arbitrary preliminary measurements and k sequential choices of a single partner direction each. Split each requested vector by label and orthogonalize against previously granted directions within each label. Grant both residual directions if nonzero. This contains the requested vector. Pad with null requests. There are at most b k increments, with b=2 in general and b=1 for within-label requests.

At any prefix, simultaneous unitary changes of slot coordinates within labels leave the state invariant as in CPR1049B. In coordinates adapted to the nested selected directions, each added direction upgrades one plane to one triple. Choose scores covariantly: the sum of identical plane scores is a number-conserving quadratic form with identity on slot indices (the one-charge off-diagonal score has trace zero and its second quantization vanishes at double occupation). The triple score is likewise the second quantization of twice the derivative of the occupied projection, mixing the rotating occupied direction with the empty direction and acting identically for either occupation of the stationary mode. Thus along a path L equals the common initial plane score plus the successive local differences D=S_triple−S_plane, with the appropriate arm sign. No previous difference changes under later rotations of the unresolved complement.

On one triple, Re Tr ρ_local S_triple S_plane=P by testing the derivative with the plane score held fixed. Hence Tr ρ_local D²=T−P. The positive plane reduction of D ρ_local D has trace T−P and is at most (T−P) times identity. The plane eigen-occupations 4/5 and 2/5 give smallest density eigenvalue λ=2/25. Consequently the reduction is at most (T−P)/λ times the plane state. For a prefix just before this grant its effect E₀ can act on this plane and every other previously granted degree of freedom, but not its missing partner. Tensoring the order inequality with the independent remaining marginal gives

    Tr ρ D E₀ D ≤ (T−P)/λ Pr(prefix).

For clarity, order the accessible modes first with this plane last among them and the missing partner next. The local D is even and its parity strings on earlier modes cancel. This justifies the ordinary partial trace used here. At each increment depth sum descendants first to replace E by E₀, then sum disjoint prefixes. Applying the seminorm triangle inequality across depths gives

    √J ≤ √(N₀P) + b k √((T−P)/λ).

This proof permits selection bias and keeps a nontrivial coefficient at k proportional to √N₀ for small proportionality constants. It does not show that quadratic cost in k is necessary.

## APA1050D · PROVED · Finite transfer

Apply the torus integration in [TPS1043C](../phase-1043-thermal-partner-separation/FINAL-MEMO.md) to the full classical transcript. The reference score bound is uniform in both angles. CPR1049B controls the whole input before selection, so the change in squared chord risk is at most 4·10^−15 for the entire tree. The certificate adds this allowance to each lower endpoint before testing the score inequality. Units below are millionths of mean squared chord loss for 100000 slots.

| Timing | k | Directions | Risk above | Full receiver below |
|---|---:|---|---:|---:|
| Fresh | 20000 | mixed | 97 | 95 |
| Fresh | 1500 | mixed | 135 | 134 |
| Stored | 8 | mixed | 99 | 95 |
| Stored | 1 | within label | 136 | 134 |

The corresponding full protocols are the balanced 1044 and delayed 1047 schedules of AR1048C. These are decision bounds. The union of adaptive choices is not a single restricted algebra, so the entropy conclusion of 1049 cannot simply be assigned to that union. Whether retrospective selection can actually beat the extensive guarantee remains OPEN. The next dependency is to control or realize the cross terms between successive upgrades under postselection.
