# The cost of rotating both decisions

## Record check

13 December 2026. [Design and adaptive choices](../03-research/phase-039-training-cost/DESIGN.md#rotate-both-decisions), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-357](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-355 with a shared plane width and a fractional reply price. Use the entire [GNI](COMMON-DECODER.md) problem and notation, including arbitrary passive contractions, no flag, and both blank signs. No experimental or priority claim.

Focus first on positive e,t with mixed raw score above 32. The physical projections then have $P=I-vv^\dagger$, $x=\|(I-Q)v\|^2\in(0,1)$, $u=(I-Q)v/\sqrt{x}$ and $w=Qv/\sqrt{1-x}$. The plane E spanned by u,w reduces both decisions. Let H,L be their ideal and fully dephased scores. Write $b=6-2\sqrt5$, $C=27+16/(3+b)$, $U=25+\sqrt{45}+4/(1+\sqrt{45})$ and $D=U-C$. For positive weights define
$$
 f_{a,d}(x)=\frac{a+d-\sqrt{(a+d)^2-4ad x}}2 .
$$
This is the smaller eigenvalue of a weighted sum of two rank-one projections in a plane when the squared sine of their angle is x, by trace and determinant.

## GNJ1 · PROVED · A plane width budget

The spectral widths of the compressions of $KAK^\dagger,KBK^\dagger$ to E satisfy
$$
 \delta_A+\delta_B\le24,\qquad\delta_B\le10 .
$$
Indeed extend the contraction $K^\dagger$ on E to an isometry by adjoining the square root of its identity deficit. Extend A,B by zero on the added space. Then
$|A-2I|+|B|\le12I$.
In [GNE2](OFFSET-OPTIMUM.md) path order the respective norm sums are 8+4, 12+0, 6+4 and 7+5, with 2+0 on the extension. For either centered compression its width is bounded by the trace of the compression of the absolute value, by evaluating on the two extreme eigenvectors. Summing proves the first inequality. The second uses the norm of B.

On E the two original yes rays are $v^\perp$ and w. Keep everything outside E fixed. Let m be the maximum ideal score with the two rays varied independently. Thus $H\le m\le U$. The deficit from m for any choice is the sum of two positive quadratic forms on the rays with respective norms $\delta_A,\delta_B$, obtained by subtracting each compression from its largest eigenvalue times identity.

Replace the rays by $y^\perp,y$ for a unit y in E. This commutes, hence scores at most C. For a positive form of norm $\delta$ the square root of its value on a replacement ray is at most its original square root plus $\sqrt\delta$ times the sine of the angle, by orthogonal decomposition. The Euclidean triangle inequality across the two forms gives
$$
 \sqrt{m-C}\le\sqrt{m-H}
 +\sqrt{\delta_A(1-|\langle v,y\rangle|^2)+
 \delta_B(1-|\langle w,y\rangle|^2)} .
$$
Minimizing the last squared quantity gives $f_{\delta_A,\delta_B}(x)$, including zero widths by continuity. This is increasing in each weight by its variational form. At fixed total it increases with the product. Filling the total to 24 with B at most ten gives a maximum at 14,10. As in GNI2 the difference on the left after subtraction decreases with m. Consequently
$$
 z=(\sqrt D-\sqrt{U-H})^2\le f_{14,10}(x),\qquad x\ge z(24-z)/140 .
$$
For $0<x<1$ this is strictly stronger than $z\le10x$ since $f_{14,10}(x)<10x$ (use y=v and observe it is not a minimizing eigenvector). Thus the old rotation bound cannot saturate here.

## GNJ2 · PROVED · A diagonal loss beyond the zero reply

Use the GNI1 positive-sign slot prices, denoting those input matrices by M here. For diagonal yes probabilities p,r on a physical slot, the saving from its original charge is at least
$$
 s(p,r)=\min\{b(1-p),\ b(1-r)+k p\},\qquad k=2.87 .
$$
To see this it suffices that $M-pA-rB\ge sI$ and $s\le b$, since the row ket has squared norm at most one and the unused norm earns the full b saving. The two affine pieces divide the unit square along the segment joining the origin to $(p_*,1)$ with $p_*=b/(b+k)$. Check the four corners by GNI1 (the origin saves b). At the fifth vertex subtract $kp_* I$ from $M-p_* A-B$. On paths two and three the upper entry is $4(1-p_*)-kp_*>0$ and the lower entry exceeds zero. On paths one and four leading entries and determinants are positive by [interval verification](../05-meta-and-planning/verify.py). The trial k=3 fails both determinants. Affine interpolation within each polygon proves the claim.

Write $r_i'=|v_i|^2$ and $s_i'=|u_i|^2$. Then $1-p_i=r_i'$ and $1-r_i\ge s_i'$. Sum the lower prices $\min\{b r_i',b s_i'+k(1-r_i')\}$. If the second entry is selected nowhere the sum is b. If selected at least twice it is at least k since the $r_i'$ sum to one. If selected just at i the sum is
$$
 (b+k)(1-r_i')+b s_i' .
$$
This is bounded below by $f_{b+k,b}(x)$, the smaller plane eigenvalue of $(b+k)(I-vv^\dagger)+buu^\dagger$ on E. The orthogonal complement has eigenvalue b+k and the plane determinant is $b(b+k)x$. Since $f_{b+k,b}(x)\le b<k$, all cases give
$$C-L\ge f_{b+k,b}(x).$$
This also strictly improves the old $f_{b,b}(x)$ for interior x, by the eigenvalue formula. The inequalities cannot even approach simultaneous equality in GNI2 above 32. Indeed $H>32$ bounds z away from zero, and the diagonal improvement is positive on compact subintervals of $(0,1)$. At the other endpoint the rotation into equal yes rays has vanishing cost as $x\to1$, forcing $H\le C$ in the limit by continuity and compactness.

## GNJ3 · PROVED · Eliminate the angle

For $a=b+k$ put
$$
 F(z)= f_{a,b}\big(z(24-z)/140\big),\qquad
 \rho=F(D)/D\in(.1911086,.1911087).
$$
On $[0,D]$ the radical in F is the square root of a positive constant plus a positive multiple of $(12-z)^2$ since $(a+b)^2>4ab(144/140)$. Its square root is convex as a Euclidean norm. Thus F is concave and $C-L\ge F(z)\ge\rho z$. This replaces the GNI coefficient $b/20$.

Completing the square in $\sqrt{U-H}$ as in GNI3 and including the other signs unchanged yields
$$
 R_{\rm opt}(V)\le\max\left\{32,\ 30.9+1.222V,\
 C+D\,\frac{V^2}{V+(1-V)\rho}\right\}.
$$

| Extra survival | Root of the last term equal to 32/q | Sufficient visibility from [GNG3](DISTRIBUTED.md) |
|---|---|---|
| 1 | (.8869652,.8869653) | .9352 |
| .999 | (.9029634,.9029635) | .9445 |

The other terms cannot give strict advantage at either root. Both roots are necessary lower bounds on the respective critical visibilities by monotonicity. No matching encoder is known. The largest unresolved relaxation here is not quantified. In particular the plane width budget ignores how much of each path is required by the three remaining slots.

## GNJ4 · CONDITIONAL · Excluded delay

With GNH4's fixed additional survival .999 and calibrated uniform exponential visibility, a delay of $.10208T_2$ or longer cannot beat early readout. At a hypothetical 1 ns coherence time this excludes 102.08 ps and above. A 105 ps hold distinguishes the exclusion from the old inconclusive interval. The earlier sufficient 57.09 ps remains valid. Apply GNF5's ten pair checks and retain blanks. A resolved advantage at an excluded delay challenges the model including calibration. This hold begins after capture and does not measure circuit bandwidth.

The GNJ verifier checks the fractional vertex including the failed slope, the concavity constant, coefficient, both root enclosures, alternate signs and exponential exclusion. The plane reductions are analytic.
