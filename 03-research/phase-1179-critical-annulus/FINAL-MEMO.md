# CLOSED · A positive first-order gap inside the critical window

## Record check

Reopen [1178-2](../phase-1178-recycled-orientation/FINAL-MEMO.md). Use the row tangent from [1173](../phase-1173-unit-visibility-rate/FINAL-MEMO.md) with variable slopes, and the weighted score argument from [1175](../phase-1175-finite-shot-curvature/FINAL-MEMO.md). The prior information now enters at leading correction order. [Checks](checks/) and [screen](bibliography/).

## CAN1179A · PROVED · Finite scaled widths

In the independent vacuum class of [1176](../phase-1176-joint-oracle-risk/FINAL-MEMO.md) let B=√(NP), k=4t²=3/4, εB→Λ finite, and unknown stationary v∈[1−ε,1]. Let R_N and O_N denote unknown and disclosed worst disk risks with equal budgets. For every Λ>342,

    liminf B (R_N/O_N−1) ≥ 9/100.

This is a sufficient condition, not a proposed threshold. For Λ<6√2 the limit is zero by 1178. Neither statement presupposes a monotone transition function. At any bounded scaled width,

    NPt² O_N = 1+(4Λ/3−√8)/B+o(1/B).

Indeed the integrated 1176 lower bound applies at the worst visibility. For the upper bound use the 1175 count estimator with g₀ replaced by the actual disclosed g. The bias condition holds identically, and the worst reciprocal factor is at the lower endpoint.

## CAN1179B · PROVED · Radial dual

Write y=√B x in Cartesian disk coordinates and r=||y||. Use a fixed compact annulus away from zero with a smooth density π vanishing at its boundaries and finite Fisher integral Iπ. Restrict to v=1−d(r)/B where 0<d<Λ, g=d'≥0, g²<9d/2 strictly throughout. First use smooth profiles. Then

    liminf B(R_N/O_N−1) ≥ √8 − Iπ/k
       + Eπ[4(d−Λ)/3 + gr/3 − kr²/2 − g²/27].                 (1)

To see this, weight the joint two-coordinate score in x by the symmetric matrix W=I+(a/B) e_r e_rᵀ where e_r=y/r and

    a=gr−kr²/2−2g²/27.

At each point rotate the disk into its radial frame. The radial submodel derivative is ∂₁−(g/√B)∂_v and the tangent derivative is ∂₂. In the paired row representation of 1173 the normalized conditional weighted trace is bounded by

    1 + [−4d/3 + (2gr−g²/9)/3]/B + o(1/B)                    (2)

provided 2gr≥g²/9, which we also require in (1).

Here are details of the uniform tangent. Use 1173 variables q, w, T and the atom mean m. If |m|→1 then q→1 and the endpoint sign contraction gives limiting normalized contribution at most g²/(8t²d)<3=T(1), while the signal terms vanish. For regular limits the unperturbed equality rows are q=b and unit complex tail parallel up to phase to Bob's axis. At such sequences write H² for the squared perpendicular tail length and κ for the real parallel component. The expansion of 1173C with radius r/√B and slope g/√B gives the excess over T(q) bounded by

    −(q−b)²/(ab) − H² − 2d(1−w)/B
    + κ²[2a+kr²−2gr(1−w)]/B
    + 2g |κ| H √(w(1−w))/√(3B) + o(H²+1/B).

Indeed the signal numerator changes by −2d(1−w)/B, the binary variance contributes kr²κ²/B, and the visibility cross term uses |n·Qr_tail|≤H²+2H√(w(1−w))+o(H) from 1173C. Large H√B is absorbed by −H². Otherwise completion of the square adds κ²g²w(1−w)/(3B). The bracket including this addition is exactly

    (2gr−g²/9)w − (g²/3)(w−2/3)².

Bounding κ² by one on the nonnegative linear majorant and multiplying the correction by q/b changes the upper bound by o(1/B). The remaining regular limits have strict slack. Subsequence compactness on the annulus makes the estimate uniform. Integrating with frame moments E q=b and E qw=b/3 gives (2).

Integration by parts as in 1175D pairs estimation error with W times the joint score plus div W. The numerator is (2+Eπ a/B)². Conditional information adds across arbitrary adaptive histories. The squared prior contribution is B Iπ+O(1), since the x-prior score scales by √B and div W is O(1/√B). Divide by NP k=B²k and expand the quotient. Subtracting the disclosed correction gives (1).

## CAN1179C · PROVED · Explicit annulus

Take uniform angle, r=R+h z with R=31/2, h=9/10 and density 15(1−z²)²/16 on [−1,1]. The planar density includes the factor 1/(2πr). Its Fisher integral is 10/h²−E[1/r²]≤10/h² by expanding the radial score and integrating the cross term by parts. The density has E z=0, E z²=1/7.

Let c=2/3 and take d=Λ−η−36h(c−z)_+ with arbitrarily small fixed η>0. Then g=36 below c and zero above. The maximal drop is 54 and the singular constraint requires d>288 where g=36. These hold with slack for Λ>342 and η sufficiently small. Also g≤18r. Smooth the hinge by convolution with a nonnegative smooth probability kernel of sufficiently small compact support on the extended line. Slopes stay between zero and 36, and strict bounds on d persist. Apply (1) before sending smoothing width and then η to zero. Bounded convergence applies to its integrated expression. No derivative of a discontinuous weight is used at finite N.

With J=Pr(z<c)=625/648 and M=E[z 1_{z<c}]=−5(1−c²)³/32, the resulting lower bound is at least

    √8 − 10/(kh²) − 48h(cJ−M) + 12(RJ+hM)
       − k(R²+h²/7)/2 − 48J.

Even replacing √8 by 2.82 gives more than 0.09. This proves A.

## Next decision · OPEN

Optimize the radial dual and test whether the first positive scaled cost can be located closer to the sufficient zero window. An exact critical function, finite-device guarantee and priority remain open. The number 342 is a property of this certificate.
