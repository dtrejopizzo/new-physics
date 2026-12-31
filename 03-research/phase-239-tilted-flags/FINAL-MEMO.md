# CLOSED · Necessary alignment of the failed flags

## Record check

[238-1](../phase-238-outer-envelope/FINAL-MEMO.md) reopens with arbitrary failed-sector polar unitaries. Use [SRG1](../phase-230-saturation-rigidity/FINAL-MEMO.md) for the passing plane and [ACP1](../phase-226-channel-polar/FINAL-MEMO.md) for the score. [Search](bibliography/). Priority OPEN.

## TFL1 · PROVED · Angular penalty for arbitrary flags

Keep the ideal ACP1 trial, normalization and notation, with b<1/2. Assume only that the passing unitary has zero partial trace over the message. SRG1's simultaneous singular bases then express it as a sum of two real unit Pauli directions on the message times reference matrix units between two bases. Indeed each real coefficient triple has unit length by unitarity. Choose the message Z axis perpendicular to both. Thus the passing unitary has the OGE2 form with upper and lower scalar magnitudes x≥y after relabeling. Write d=1−x, e=1−y and a for the squared sine between the reference axes as in BPH2. Take either axis arbitrary if its vector vanishes.

Write the failed unitaries as phase times (cos θ_j I+i sin θ_j n_j·σ). Set

    T = mean over j=0,2 of [cos²θ_j + sin²θ_j (n_j·Z)²].

This is the mean squared diagonal entry modulus. It is one for scalar or purely diagonal flags and zero for coplanar traceless flags. The failure contribution is at most

    p+mx − m(x−y)T/8.

Indeed in each early failure i test the matrix entry between orthogonal message states with output Bloch direction r and input −r. For U₀ this modulus is bounded by x(1+r_z)/2+y(1−r_z)/2 by the two basis overlaps. For flag j it equals √(1−t_j) where t_j=cos²θ_j+sin²θ_j(n_j·r)². Weight by probabilities 2w_ij/p and denote their average by E_i. Relative to (p+mx)/2 the loss is at least

    p E_i t_j/4 + m(x−y)(1−r_z)/4.

By Cauchy, each diagonal squared modulus is ≤2t_j+4(1−r_z), using ‖Z−r‖²=2(1−r_z). Since p≥m this proves a loss of at least m(x−y)/16 times the weighted diagonal mean. Sum over i using equal column sums. The proof allows distinct optimizing directions in the two failures.

## TFL2 · PROVED · A shrinking necessary region

Put G=2K²a−m³ where K=k². Any strict advantage requires

    G>0,    0<d/e<G/(pm²).
    If R=G/(pm²)<1, then T < 4G R / [p m³(1−R)].

To see this, apply the triangle inequality to the full pass vector of OGE1 before taking its norm. The failed part has norm at most m since for a local unitary V the vector (Va+V* f)/√2 is unit by orthogonality of every reference slice of the two outer isometries (here a,f denote vectors). For the remainder use OGE1 with scalar phases removed. Its anisotropy r vanishes and the squared bound is the larger eigenvalue λ of the BPH2 matrix with diagonal L=p²−m²d(2−d), H=p²−m²e(2−e) and squared cross entry K²ad(2−d)e(2−e). The required target J=(p+md)² satisfies J−L=md and J−H≥2pmd+m²e(2−e). At d=0 no gain is possible. Otherwise strict gain forces λ>J and the determinant test gives

    2K²a > m³ + 2pm² d/[e(2−e)].


This gives the ratio bound since 2−e≤2. Further,

    λ−J = K²ad(2−d)e(2−e)/(λ−H) − md ≤ d G/m².

Divide by √λ+√J≥2p and compare with TFL1's loss to obtain the claimed bound. In particular at b=.349 even taking a=1 requires d/e<.009998 and T<.002118 by the [exact check](checks/tilt.py). A preliminary ratio missed a factor m in the determinant product. The check uses the corrected pm² denominator.

Consequently the BPH2 exclusion through .348521 holds even with arbitrary failed unitaries under the passing trace assumption. As b decreases to the perpendicular exclusion root from above, G is at most linear in the distance by smoothness, so both diagonal amplitudes must vanish at least linearly. Coplanar traceless flags themselves obey OGE2.

## OPEN

This leaves a singular possibility. The gain vanishes with d and a small tilt may still matter on that scale. Control its pass contribution relative to d, or construct a tilted gain. General passing unitaries with nonzero message partial trace remain outside this theorem.
