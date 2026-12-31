# CLOSED · A common sender obstruction in arbitrary reference dimension

## Record check

[236-1](../phase-236-shared-sender/FINAL-MEMO.md) reopens with the same outer columns in both commuting terms. Use the vector pairing of [ACP1](../phase-226-channel-polar/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## CPO1 · PROVED · Quantitative simultaneous saturation criterion

Let U,V include the scalar phases of SSA1. Consider the two off-diagonal pairs (U,I) and (I,V) with scores s₁,s₂ on one sender. The following pass calculation works for any finite reference dimension n with a maximally entangled pair, a qubit message and three mutually orthogonal isometries from the reference into message times local environment. It does not extend the physical flag weights beyond n=2.

Define horizontal concatenations

    T=[I−V, U*−I],   S=[U−I, I−V*].

With operator norms in the denominator and Hilbert–Schmidt norm in the numerator,

    2−s₁−s₂ ≥ ‖TS*‖²_HS / (8n(‖T‖²+‖S‖²)),

interpreted as zero if both vanish. Simultaneous equality s₁=s₂=1 is possible exactly when (I−U)(I−V)=0.

**Proof.** Write a,h,c for normalized vectorizations of the three isometries, with subscript 0 or 1 denoting message components. The ACP1 real pairings are Re〈h,g_i〉 with

    √2 g₁=(U a₁+c₁, a₀+U* c₀),
    √2 g₂=(a₁+V* c₁, V a₀+c₀).

Both vectors have norm one since all reference slices of a are orthogonal to all slices of c after summing over message. Thus the sum of deficits is at least ‖g₁−g₂‖²/4 by the parallelogram identity. Form matrices M_i by vertically stacking the reference-by-environment coefficient arrays of a_i,c_i multiplied by √n. Then M₀M₀* = P and M₁M₁* = I−P for a positive contraction P by the outer isometries. The bound so far is

    (‖T√P‖²_HS+‖S√(I−P)‖²_HS)/(8n).

Split TS* through P and I−P and use the triangle inequality, the ideal property of the Hilbert–Schmidt norm and scalar Cauchy–Schwarz to obtain the claim.

In particular TS*=0 is necessary. This is the negative anticommutator of I−V and I−U*. In an eigenbasis of U, the ij entry of I−V must vanish unless (1−conjugate(u_i))+(1−conjugate(u_j))=0. Both summands have nonnegative real part, with zero only at eigenvalue one. Hence V acts identically off the fixed space of U. Conversely the product condition gives this same decomposition by unitarity. In a simultaneous eigenbasis each slice has U or V equal to one. For V=1 choose a₀ and c₁ on separate unit environment labels and a₁=c₀=0. For U=1 choose a₁ and c₀ instead. Use distinct labels across slices and divide all amplitudes by √n. Then g₁=g₂ and choosing h=g₁ gives orthonormal center columns orthogonal to both outer groups by the message flip. This proves sufficiency including scalar endpoints.

## CPO2 · PROVED · Application to SSA1

Subtract t times the displayed lower bound from the SSA1 score ceiling before its determinant test. For noncommuting U,V and t>0 this strictly improves the pointwise ceiling. For U=iZ,V=iX the [check](checks/polar.py) gives at least 3/16 loss. Independently the summed operator has blocks I+iZ,I+iX, so the quaternion calculation of [IBR1](../phase-234-second-rotation/FINAL-MEMO.md) gives maximum √3 and actual loss 2−√3. The original score uses t times this loss.

## OPEN

No uniform switch improvement follows here. For zero phases and perpendicular axes, the leading traceless pieces anticommute. With d=e² tending to zero, TS* has norm O(e√d+d√e+de) by expanding the two products, while the squared denominator norms sum to order e. Thus the correction is O(de), below the order d needed to reject the asymmetric limit. Next couple the remainder to the common center.
