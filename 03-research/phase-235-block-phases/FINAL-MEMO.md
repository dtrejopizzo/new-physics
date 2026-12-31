# CLOSED · Relative phases and a necessary angular separation

## Record check

[234-1](../phase-234-second-rotation/FINAL-MEMO.md) reopens by multiplying the upper and lower passing polar blocks by independent phases A and D of modulus one. Retain [ACP1](../phase-226-channel-polar/FINAL-MEMO.md) and IBR1 assumptions, symbols and normalization, in particular both failed unitaries X. [Search](bibliography/). Priority OPEN.

Write N=n·σ, R=q·σ. The effective blocks become B=mI+A(pxI+i l N), C=mI+D(pyI+i j R). The two failures together contribute max(|p+mxA|,|p+myD|) since either off-diagonal entry attains its modulus on a basis pair. Write f(W) for the optimized pass term alone.

## BPH1 · PROVED · Commuting rotations

For parallel or antiparallel axes let B_s,C_s be the diagonal entries in a common eigenbasis. Then

    f(W) = (1/2) Σ_s max(|B_s|,|C_s|).

Indeed [CSP1](../phase-232-central-spectrum/FINAL-MEMO.md) concavity permits averaging over message Z (negating both outer columns) and diagonal reference phases commuting with W. The diagonal center has conditional message weights t_s,1−t_s for each reference slice. The projections vanish by message diagonality. Each slice Gram has diagonal entries t_s |B_s|²+(1−t_s)|C_s|² and its weight reversal, with cross entry B_s C_s up to conjugation. Its determinant is t_s(1−t_s)(|B_s|²−|C_s|²)². Hence trace of its square root is maximal at t_s=1/2 by squaring the trace, giving √2 times the larger modulus. This proves the formula even over arbitrary senders. As k≤p, both moduli are bounded by m+p=1/2. The failures also contribute at most 1/2.

At x=y=0, N=R, A=−i,D=i, the score is p+m+k. At b=1/4 this is 5/8, strictly above even the perpendicular zero-phase optimum p+√(m²+2K) at these x,y by 2m>k. Thus phase removal at fixed rotations fails already for a maximally mixed center. This example remains below the benchmark.

## BPH2 · PROVED · Uniform exclusion for arbitrary phases

For any axes strict advantage requires

    2K² |n × q|² > m³.

For fixed center columns the projected slice trace norm is subadditive in W by real linearity. The supremum preserves this bound. Split W into mX tensor identity and the remainder W₀. The former costs m by BPH1 (the slice argument holds for arbitrary diagonal blocks in the reference basis). In W₀ both phases can be removed by a common scalar and conjugation by a diagonal message unitary, using half the sum and half the difference of their arguments. The scalar rotates the two slice groups oppositely and the conjugation just changes the center isometry. Thus IBR1 applies to W₀ with the additive m in each block deleted, retaining p,k. Its proof uses only real quaternion blocks.

Order x≥y by relabeling. With d=1−x, e=1−y and a=|n × q|² the full score is bounded by

    p+mx+m+√λmax,
    λmax = largest eigenvalue of [[L,lj√a],[lj√a,H]],
    L=p²−m²d(2−d), H=p²−m²e(2−e),

using p²−K=m². To beat one requires λmax>J=(p+md)². But J−L=md and J−H=2pmd+m²d²+m²e(2−e). At d=0 the cross term vanishes. Otherwise the determinant test requires

    K²de(2−d)(2−e)a > md [2pmd+m²d²+m²e(2−e)] ≥ m³de(2−e).

Cancel de(2−e) and use 2−d≤2. At m=0 the same strict condition follows directly. The [check](checks/phases.py) brackets the necessary coherence root for perpendicular axes in (0.348521,0.348522). Uniqueness follows by strict increase of 2K²−m³ with b. At b=0 there is no gain. At zero phases IBR1 supplies the sharper exact test.

## OPEN

The triangle bound relaxes simultaneous attainment by the same sender and outer columns. Price that mismatch to decide whether the free-phase switch falls below IBR2. No inference to unrestricted late unitaries or device performance.
