# Orthogonality and a scalar score balance
## Record check
[Screen](bibliography/). Resume [2750-7](../phase-2750-coupled-cost/LAW.md) with the full signed signal Gram. Use [2748](../phase-2748-charge-test/LAW.md) for signed coordinates and [2749](../phase-2749-sea-response/LAW.md) for moments. Priority open.

## GD2751A · CONDITIONAL · Coordinates
Keep CC2750A. Write D for the Hermitian signal involution on its four-dimensional complexified support, H for the signed Hermitian midpoint and B,R for its tail and tail-signal blocks. Let Z₊,X₊ denote the two positive signed columns of the signal and tail projections, Z₋,X₋ their conjugates. Put d=diag(a,b). Positive column one has transfer p and tail squared norm x, column two q and y. Denote their squared negative D components by n,m. Then a=1−x−2n and b=1−y−2m. The two charge sectors are distinct from the D signs.

## GD2751B · PROVED · Rank saturation
Since Z is invertible, Z*(I−D)Z has rank two. Its bottom block I−X₋*X₋+d dominates (1+b−x−y)I. Where this is positive its Schur complement vanishes, giving

    I−X₊*X₊−d = X₊*X₋ (I−X₋*X₋+d)⁻¹ X₋*X₊.

In particular 2n≤x(x+y)/(1+b−x−y), with the analogous bound for m. The implementation checks the denominator on each pass.

## GD2751C · PROVED · Cross moments
For any positive real symmetric kernel in a charge sector the two D eigenlines have the same expectation, half its trace, since D is imaginary Pauli Y up to sign. Thus if both sector traces are ≤u, the norm after applying the square root to a signal column is at most √(u/2)(||positive part||+||negative part||). Apply this to the squared transfer kernel at p, with u=G(p,0)/2 in SR2749 notation. Then 2x≤u(1−x+2√n+n).

The cross entry of X₋*X₊ between transfers r,s has magnitude at most

    C(r,s)(1+√n_r)(1+√n_s)/2,

where n_p=n, n_q=m and C is the larger sector trace of R*rs(I+rB)⁻¹(I−sB)⁻¹R. This follows by applying the preceding estimate on each side of the positive kernel, ignoring the overall minus sign. It increases in each transfer by scalar monotonicity. Its resolvent product equals the average of the two single inverses with weights r/(r+s), s/(r+s), respectively. Squaring the two entries in each column and using B bounds n,m again.

## GD2751D · PROVED · Score balance
The signal terms in the signed mixed Pfaffian cancel. Indeed Z diag(d,−d)⁻¹ Z*=D, and the trace of D times the signal midpoint is zero by the equal diagonals in Paper 02. Conjugation changes both signed entries in each ratio, so the positive half already sums to zero. Write L_p=Re〈X₁,RZ₁〉 and similarly L_q. From X₁=p(RZ₁+BX₁), the tail and cross terms of the first midpoint expectation sum to x/p+L_p. The normalized singleton identity therefore reads

    2f = a+b+b(x/p+L_p)+a(y/q+L_q).

Equivalently,

    1−p/(1+p)−q/(1+q) = (x+p L_p)/(1+p)+(y+q L_q)/(1+q).

By C and the trace bound .241 of PC2746B, |L_p|≤√(.241x/2)(1+√n). This tests the same f in both transfers.

## GD2751E · PROVED · Shared sector weights
Scale the two positive signal columns by d⁻¹ᐟ² and split into positive and negative D parts U,N. Then U*U=I+N*N. Hence the squared row norm of U in either charge sector lies between 1 and 1+n/a+m/b. For the sector indexed by the negative moment sign in the control, call the two squared entries θ₁,θ₂. They must obey this sum constraint.

For column one let r,s be the two half traces of the squared transfer kernel and z=n/a. The positive D part contributes θ₁r+(1+z−θ₁)s to x/a. The remaining terms have absolute value at most max(r,s)(2√((1+z)z)+z) by Cauchy–Schwarz. Compare to x/a=1/a−1−2z. For an upper bound on θ₁ use lower traces, drop the nonnegative zs and use the lower bound on a. For a lower bound use upper traces and the CC2750D upper bound on a. Divide only for a positive trace difference, otherwise omit that constraint. Repeat with column two and test the sum.

## GD2751F · NUMERICAL · Residual cover
[Control](checks/control.py) first reproduces CC2750. It then alternates B–C with a≥1−x_upper−2n_upper and the corresponding b inequality for eight passes. The common lower bound on f follows from a(1+q)/(2q) and b(1+p)/(2p), using upper transfer endpoints. Propagate back with lower endpoints. Single resolvent series use the same conservative tail as SR2749. Rational upper roots and caps round up at 10⁻¹⁰. D uses upper numerators and lower denominators.

[Output](experiments/control.txt) gives disjoint first exclusions among the 835 boxes: 442 by Gram and determinant consistency, 169 by score balance, 17 by shared sector weights. The 207 remaining boxes are listed by j then i. The passive control cell (73,96) survives, consistent with the approximate H,K,w in [2745](../phase-2745-real-graph/checks/control.py) via the two eigenvalues of the compressed signal.

## GD2751G · OPEN · Residual
The sector weights also enter the response and the score. Preserve their common value and the off-diagonal phases when bounding both forms. Surviving boxes certify neither physical feasibility nor improvement.
