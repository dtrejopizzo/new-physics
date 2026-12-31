# CLOSED · Ten coordinates and two strict barriers for three steps

## Record check

[812 DSK1–3](../phase-812-differential-skew/FINAL-MEMO.md) supplies the path hull and one strict example. [811 HDR2](../phase-811-harmonic-drift/FINAL-MEMO.md) treats synchronized copies. Here a continuous middle skew in a proposed erasing law tests whether its threshold is extremal. [Source limits](bibliography/README.md), [checks](checks/triple.py), [receipt](experiments/triple.txt). The interior test and certified approximation argument were added during analysis. Priority OPEN.

## TRO1 · PROVED · Three-step phase diagram

Keep DSK1 with m=3, 0<s<π/2 and u=cos s. For z>0 write b(z) for the positive solution of b=z(1−2b²). Write b₃ for minus the cosine of the critical center step for continuous field reconstruction. Then

    b(u²) < b₃ < b(u) < 1/2.

At and above the critical step no coherent decoding of the allowed inputs suffices. Below it a passive measurement and paid calibration suffice for consistency. The inequalities apply to every intermediate skew cap. At s=0 the threshold is 120 degrees by HDR1. At s=π/2 it is 45 degrees: independent fair extreme skews remove odd common harmonics at each step, and symmetric independent ±π/4 increments kill the last remaining nonzero charge ±2. Below that cap the two-step second harmonic suffices.

For an exact variational value set A=δ₂−δ₁, B=δ₃−δ₂, x=cos A, y=cos B, h=cos 2A, g=cos 2B, and U,p,W the three cosines of the signed skews. Use the ten coordinates

    h+g,                         h W²+g U²,
    p(Ux+Wy),                    p(Ux W²+Wy U²),
    cos 2(A+B),                  p² cos 2(A+B),
    UW cos(A+B),                 p² UW cos(A+B),
    UW cos(A−B),                 p[W cos(2A+B)+U cos(A+2B)].

Denote this vector by V. Then b₃ is the minimum over eleven paths and nonnegative weights summing to one of the maximum of −x and −y over all paths, subject to weighted V zero, U,p,W in [u,1], and each cosine-sine pair on the unit circle. Unused atoms can duplicate used ones. All constraints are polynomial by angle addition.

Indeed average any candidate path law over independent skew sign reversals and time reversal. This preserves erasure. A time of charge ±1 supplies its skew cosine, charge ±2 supplies unity and charge zero supplies either unity or twice the squared cosine minus one. Up to negation and reversal, the only nonzero total-zero patterns are permutations of (1,−1,0), (2,−2,0), (1,−2,1) and their negatives. The first two each have adjacent or separated endpoints and two choices at the unused time. The last group has middle or outer double charge. Thus the ten averages vanish exactly when the symmetrized law erases every DSK1 character. Eleven atoms suffice by affine elimination. Compactness gives attainment. This is a threshold for arbitrarily many such blocks, not reconstruction from three individual samples.

## TRO2 · PROVED · Strict lower barrier

Put b=b(u²). At center cap arccos(−b), DSK2 forces each adjacent pair in any erasing law to have cosine either 1 with both skew cosines u or −b with both 1. Indeed the nonnegative DSK2 separator has zero average for each pair after reversal. The shared p forces the same alternative twice. Yet E h=E h W²=0 is impossible: the positive atom has W²=u², the negative one W²=1 and both have positive mass. Since the minimum in TRO1 is attained, strict inequality follows.

## TRO3 · PROVED · The independent outer-slot bound is never sharp

Put b=b(u), a=1−2b², so b=ua. Draw A and B independently from zero with probability a/(1+a) and otherwise from the two signs of arccos(−b) equally. Set U=u if A=0 and 1 otherwise, and likewise W from B. Take p independent with full support on [u,1]. The outer averages of both h and U exp(iA) vanish. Independence and sign symmetry give E V=0.

We show that zero is **interior** in the ten-dimensional hull at this cap. Otherwise a nonzero linear combination F of the ten coordinates is nonnegative everywhere and vanishes on the entire support just constructed. This follows by a supporting hyperplane, or an annihilator if the span is proper. F is quadratic in p, so its three coefficients vanish separately there.

1. The linear coefficient is a combination of coordinates 3,4,10 divided by p. At x=y=−b, changing the relative signs changes the last term since sin(2A) sin B is nonzero. Thus coefficient 10 is zero. The all-positive and both-negative choices then force coefficients 3,4 zero since u² differs from 1.
2. At A=0, y=−b the derivative in A vanishes for every p by nonnegativity. This also holds coefficient by coefficient. The quadratic part is C cos 2(A+B)+D UW cos(A+B). At x=y=−b its sign-dependent part gives 4b² C+D=0. The derivative at A=0 gives −4b C+uD=0. Thus C=D=0.
3. In the constant part denote by C,D,E the coefficients of cos 2(A+B), UW cos(A+B), UW cos(A−B). The same two tests give 4b² C+D−E=0 and −4b C+u(D−E)=0. Thus C=0 and D=E. Only h+g, h W²+g U² and UWxy remain.
4. On the support write U²=L+v h, W²=L+v g where v=(u²−1)/(1+a)<0 and L=u²−v. Also Ux=u h and Wy=u g. Since h+g and hg are independent on the four choices, F must be proportional to

       h(W²−L)+g(U²−L)−2v UWxy/u².

   At x=1,U=u the derivative in increasing U is 2g(u−v/u). It has opposite signs at y=1 and y=−b. Both are zeros at a lower endpoint, so no nonzero multiple can be nonnegative.

This contradiction proves interior. Shrink the angle range slightly by scaling both increments toward zero. Uniform continuity of V on the compact domain preserves a ball about zero in the convex hull: every unit supporting direction had a uniformly negative minimum which stays negative. Therefore erasure already occurs at a strictly smaller cap. This disproves tightness of the independent construction. It does not say which optimal path law is realized in a device.

## TRO4 · PROVED · How to certify a root bracket

For b₃<b'<b(u), zero is interior at b'. Start with a reversing-symmetric erasing law at b₃ and add small independent continuous symmetric perturbations to A,B separately within the slack. The symmetrized full character list stays zero, since each complex character has mean zero after global sign symmetrization and its mean is multiplied by the perturbation characteristic function. Thus any supporting F must vanish on an open rectangle of angles at each supported skew tuple. Its trigonometric coefficients must vanish separately there by polynomial uniqueness.

Both p and the outer skew cosine U must take more than one value on this support. Otherwise reversal gives a fixed middle value or two fixed equal outer values. For the adjacent tests E h=E pUx=0, divide by the fixed positive factor. The remaining weight lies in [u,1], impossible below b(u) by the DSK2 separator with c=u. Hence varying W eliminates the coefficients of cos A and cos 2A in F, varying p eliminates those of cos(A+B) and cos 2(A+B), and the remaining frequencies have positive skew multipliers. There is no supporting F.

For rational u this gives a terminating approximation prescription for any requested positive tolerance. Enumerate rational trial bounds in the strict interval of TRO1. Certify positive separation below the root by rational linear functionals and convergent interval subdivision of the compact parameter box (use tangent half angles, with outward approximations of the endpoints). Strict positivity ensures termination for some rational functional by density. Above the root enumerate finite rational paths using the same parametrization and test whether their hull contains a rational cross-polytope about zero by rational linear feasibility. Interior supplies a finite such witness by approximating convex representations of small signed coordinate vectors. Dovetail both searches until opposite certificates lie within tolerance. Equality trials need never terminate. This argument also works for computable u with rational paths strictly inside the allowed intervals and outward bounds for the separator. The receipt checks character counts and rational support identities, not a numerical solution of the ten-coordinate optimization.

For c=10/17 the current rigorous bracket is arccos(−403/1000) < d₃ < arccos(−b(√c)), using DSK3 and compactness. The optimal skew law, a practical numerical certificate and the price of measuring channel timing remain open.
