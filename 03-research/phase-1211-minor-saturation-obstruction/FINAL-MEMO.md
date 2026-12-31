# CLOSED · A common-frame obstruction

## Record check

[Design](DESIGN.md), [screen](bibliography/), [compact frames](../phase-1210-vacuum-frame-reduction/FINAL-MEMO.md), [sector bound](../phase-1209-blind-network-gap/FINAL-MEMO.md). Ideal blind passive counting, one uniform equatorial electron independent of two ancillary electrons, arbitrary vacuum ports. Use all records and unit-ball reports. This concerns the upper endpoint 1/(2√2), strictly above the coherent construction 1/3.

## MS1211A · PROVED · Reduction of equality to two local frames

For a pure two-particle Slater background restrict the network to the two signal and two occupied input columns. Each side has its own signal and the projections of the two occupied columns. Rotate the occupied pair to diagonalize its left Gram, with eigenvalues x,y in [0,1]. This changes only a global determinant phase. The right Gram is its complement. The left ancillary count probabilities in order 0,1,2 are

    (1−x)(1−y), x(1−y)+y(1−x), xy.

Equality in the sector ceiling of BN1209A requires these to be 1/4,1/2,1/4 by both scalar Cauchy inequalities. Thus x+y=1 and xy=1/4 force x=y=1/2. The occupied columns now have the form (a+c)/√2 and (b+d)/√2 with orthonormal triples (s,a,b) on the left and (t,c,d) on the right, s,t the two signal columns. These columns may be functions on the side row measures of VF1210A. All wedge norms and Parseval identities follow by integrating the alternating products, with a factor 1/2 on ordered pairs. Repeated rows give zero.

The normalized outer sectors are ab and cd, the normalized middle sector is (ad−bc)/√2 up to phase, with products denoting exterior products. For each adjacent comparison equality in the sum of absolute cross amplitudes requires equality of the two normalized conditional count laws by equality in Cauchy–Schwarz. Thus on two left rows and one right row one must have

    |det(a,b)|² |t|² = |det(s,a)d − det(s,b)c|²/2,                 (1)

where each determinant evaluates its columns at the two left rows. There is also the interchanged law for one left and two right rows. These equations hold almost everywhere and on the full product of the supports by continuity of the row evaluations. In particular they constrain the same frames in both comparisons.

## MS1211B · PROVED · Incompatible equality conditions

Integrate (1) over the right row and the second left row. Orthogonality gives

    |a|²+|b|² = |s|² + (|a|²+|b|²)/2.

Thus a,b vanish wherever s does on the support. Similarly |c|²+|d|²=2|t|². Under the probability measures |s|² and |t|² times their respective frame measures define z=(a,b)/s and w=(c,d)/t, ignoring zero-weight rows. Each has squared norm 2, mean zero and second moment matrix I by orthonormality. With an independent copy z' of z, (1) becomes

    |det(z,z')|² = |det(z'−z,w)|²/2.                              (2)

Integrating over w gives |det(z,z')|²=||z'−z||²/2. The same identity holds within the w frame by the other sector. Hence two distinct vectors in either support cannot be complex collinear. These polynomial identities extend from almost everywhere to the compact supports of the induced laws.

Instead integrate (2) over z' alone. The left side becomes 2, and the right side becomes (2+|det(z,w)|²)/2. Consequently |det(z,w)|²=2, equivalently |⟨z,w⟩|²=2 for every cross pair. Associate to z the traceless Hermitian matrix zz*−I and likewise to w. Their cross Hilbert–Schmidt products vanish. The two real spans are therefore orthogonal in a three-dimensional real space.

Each span has dimension at least two. Otherwise the constant nonzero matrix norm allows at most two opposite matrices. They correspond to two orthogonal complex lines since the associated rank-one projectors sum to identity. Each line supports at most one vector by the within-frame identity. A probability on at most two nonzero orthogonal vectors cannot have mean zero. The resulting dimension requirement 2+2≤3 is impossible. Thus even a single pure Slater cannot saturate with a common frame.

## MS1211C · PROVED · Uniform gap and scope

The proof of VF1210A applies directly with two occupied ancillary columns instead of four, each side row living on a unit sphere of complex dimension three before the norm constraint. The compact maximum exists for this fixed pure input since occupied orbitals can be absorbed into the receiver isometry. Equations (1)–(2) exclude equality at that maximum. Therefore there exists a single ε>0 such that

    H* ≤ 1/(2√2) − ε

for every pure Slater, every port count and every blind passive receiver. Convexity of the optimized score in the input extends this to all mixtures and hence exact-charge convex Gaussian backgrounds by BN1209A. No one-body matching was needed. The same bound holds under independent setting randomization. In particular the example VF1210C cannot realize its relaxed sector ceiling even asymptotically.

There is also a consequence for the six-port coherent optimum. For a pure matched four-mode background with partition 2+2, sector equality forces the same outer masses. The two outer sectors are lines. The normalized middle state has reduced matrix I/2 on the left since the full left one-body matrix is I/2, the outer sector contributes I/4, and the middle weight is 1/2. Hence its coefficient matrix is unitary divided by √2 and rotating the right basis brings it to (ad−bc)/√2, changing the outer determinants only by phases. The same contradiction applies.

For a mixed matched six-port equality candidate, the sector masses must again be 1/4,1/2,1/4. Purify the density matrix and write its three sector vectors as ab⊗u, M and cd⊗v. Equality in the first adjacent trace bound requires the contraction of M against the unit vector u/||u|| on the purifying factor to retain its full norm, because the outer sector is one-dimensional. Thus M factors with that same purifying vector. The other adjacent equality forces v parallel to u. The state is pure, already excluded. Other partition sizes have ceiling 1/4. Compactness of the matched six-port feasible set therefore makes its coherent upper bound strict as well.

## OPEN

The gap is existential. It need not exceed 1/(2√2)−1/3, the distance to the demonstrated coherent score. Comparing optimized Gaussian and coherent values with unlimited vacuum ports still requires a quantitative bound or a stronger construction. The coherent six-port argument uses one-dimensional outer sectors, which need not survive dilation.
