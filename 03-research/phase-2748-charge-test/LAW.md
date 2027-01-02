# A charge test for distant optimizers
## Record check
[Screen](bibliography/), [TF2747E–F](../phase-2747-tight-frames/LAW.md). Extend the compact search by testing its charge commutator. Priority open throughout.

## CT2748A · CONDITIONAL · Signed columns
Use TF2747 at a global singleton maximum f≥1.11598, assuming the real charge complex structure C commutes with D,M and P. Complexify the real space and diagonalize J in both column pairs. Use −iD as signal and H=−iσM as midpoint, Hermitian contractions, with σ the mixed sign. Write W=Z+X for signal and tail parts. Then

    Z* (−iD) Z = d = diag(t,u,−t,−u),
    X = V h,   V=QHW,   h=diag(r,s,−r,−s),
    r=u/(2f−u),   s=t/(2f−t).

Indeed J* acts by −i on the positive columns. Both t,u are strictly positive. Z is invertible onto the complexified signal.

## CT2748B · PROVED · Response
Let L=Z⁻¹CZ and Y=Lh−hL. Since C is skew-adjoint, L*d=−dL and Y*d=dY. The tail defect Δ=CW−WL satisfies Δ=QHQ Δ h+VY by commutation. Hence with B=QHQ on the tail,

    W*CW = L + h R,   R_j=A_j Y_j,   A_j=V*(I−h_j B)⁻¹V ≥0,

where subscripts j on matrices denote columns except for the indexed operators A_j. If Y=0 the defect vanishes, the plane is charge invariant and the measured algebra lies on two complex modes. [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), number-sector diagonalization following the word differences, bounds every measurement there by the passive optimum.

## CT2748C · PROVED · Unit response
On active entries h_i≠h_j put

    c_ij=(1−d_i/d_j)/(h_j−h_i),   k_ij=−c_ij/h_i>0.

The sign follows because positive h decreases with positive d across the pair, with the same ordering reversed in magnitude on negative columns, and opposite signs give c of sign opposite h_i. Skewness in B yields
    k_ij Y_ij = R_ij + (h_j/h_i) conjugate(R_ji).
Use real inner product weighted by w_j=1/(d_j h_j) on each column. The map T taking R to the second term is an involution, not generally orthogonal in these weights. Nevertheless on the subspace Y*d=dY supported on active entries, pairing Y against TR equals pairing against R by index exchange and w_i d_i/d_j=w_j h_j/h_i. Thus in this subspace the compressed self-adjoint response 2A (column operators A_j) relative to diagonal k has eigenvalue one if Y≠0. Equivalently its weak equation holds against every vector in that subspace. In particular the summed weighted k energy must equal twice the A energy.

## CT2748D · NO-GO · Sign shortcut
A preliminary attempt to cancel cross terms by subtracting opposite-sign entries wrongly expected c/h positive there. At d_i=−d_j one has c/h_i=−1/h_i². The signed cancellation works but the left energy becomes indefinite. The first rational sign assertion failed and was corrected. Below use the unsigned identity with diagonal cost K=k/2. This factor of two is essential.

## CT2748E · PROVED · Low block exclusion
Fix j of magnitude b=|d_j| and let a be the other magnitude. On the same-sign active row of magnitude a,

    1/k = [b/(2f−b)]² (2f)/(2f−a).

On the opposite row of magnitude a the last factor becomes 2(f−ab/(a+b))/(2f−a), by direct substitution. On the opposite partner of j one has 1/k=h_j². Equal magnitudes leave only opposite signs and the formulas agree. With m=max(t,u), ||V||≤1 gives A_j≤I/(1−|h_j|). Consequently the ratio of twice the response energy to the k cost is at most

    2 f [m/(2f−m)]²/(f−m).

This increases with m and decreases with f. It is below one for m≤0.68. Inactive entries cost nothing because Y vanishes there.

## CT2748F · PROVED · High block exclusion
On either sign group of columns, X*X compressed to that group is at most diag(1−|d_i|), since the corresponding signed signal contraction is bounded by identity on Z. Use X=Vh. For each j split VY_j into contributions from the two groups. Within each group the squared norm is bounded by the sum of (1−|d_i|)|Y_ij|²/h_i². Applying the triangle inequality then Cauchy with the two group costs Σ k_ij |Y_ij|² bounds the ratio of twice the A_j energy to total column cost by

    2 [ f(1−a) + max{(1−a)(f−ab/(a+b)), (1−b)(f−a/2)} ] / (f−a).

Here the resolvent costs at most 1/(1−|h_j|) and the reciprocals are from E. For a,b≥l=0.96 the bracket is at most f(1−a)+(1−l)(f−l/2). Dividing this last expression by f−a gives a decreasing function of a for f≥1.11598, since the derivative numerator is −f(f−1)+(1−l)(f−l/2)<0. Thus the ratio is at most 2(1−l)(2f−l/2)/(f−l), decreasing in f and below one.

## CT2748G · NUMERICAL · Controls
[Exact checks](checks/control.py) cover 75 rational sign and cancellation cases, including repeated blocks, and [verify](experiments/control.txt) the endpoint bounds below 0.983 and 0.899 respectively. Preliminary scalar estimates without the doubled response were discarded. A strict improvement requires max(t,u)>0.68 and min(t,u)<0.96 and the eigenvalue condition in C. The intermediate region remains open. The scalar estimates are sufficient exclusions only.
