# CLOSED · Sharp first-order contrast through the fourth tetrahedral direction

## Record check

Reopen [1145-2](../phase-1145-uniform-split-obstruction/FINAL-MEMO.md) by restricting to actual near optimizers. Use [1082](../phase-1082-coherent-purity-frontier/FINAL-MEMO.md) Jordan scores, [1084 FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) and [1109D](../phase-1109-false-tail-floor/FINAL-MEMO.md). [Checks](checks/) cover exact coefficients. [Search](bibliography/) incomplete.

## FDF1146A · PROVED · Universal first-order directional bound

Use the equalized K-port matched experiment without side observations, arbitrary dilute collected sea Tr G=o(1), p=1/4, a=3/4, c=1/8, t=δ/128, M=D². Write Δ for optimal coherent minus optimal dephased explained payoff over all even POVMs. Put

    b=2c/3,    r²=3b²,    A=8c²p²/9,    B=r² p(1−ap).

Write H_j for the isometric head-j plus register columns, T for inclusion of tail plus register, V for the informative isometry into the domain of T. Ignore selected diagonal mass O(δ²) on both arms. For any o(t)-optimal coherent record let h be its truncated dephased deficit. There exists a contraction Y from the register to the tail-register tensor space with

    Δ = A t Re Tr(V*Y)/D − h + o(t),
    T* Q T ≥ (r−o(1))² YY*,

where Q is the summed second report moment. In particular Δ≤At+o(t) without any spectral or separation hypothesis beyond dilution.

To prove this, dilate the record by an isometry J to commuting real report multipliers x_ij on the cube. Write L_j=J H_j. The cross effect is O(t), so h=O(t). Replacing the sea by vacuum for the purpose of proving only o(1) head regret costs o(1). With vacuum the dephased joint capture block has weight ap², uniform head and register, and scores c C_ij on the head. Its individual deficit is o(1) since the blocks reduce and all deficits are nonnegative. By [1135A](../phase-1135-radial-record-factorization/FINAL-MEMO.md) the positive head slack is

    (r²+||x||²)I₃ − 2c Σ x_ij C_ij.

Its zeros occur at the four reports x_ij=b v_i v_j for sign triples v of product +1, with kernel spanned by v. In the dilation the integral of this quadratic form on the three L_j columns, summed over register inputs and divided by 3D, tends to zero. Hence outside shrinking disjoint vertex balls the squared HS mass is o(D), and within them L_j=v_j v_1 L_1 up to o(√D) in HS norm. Indeed first fix the radius and use the positive minimum outside, then let the radius tend slowly to zero. Inside use continuity and the fixed positive gap on the perpendicular space at each vertex.

Let Z be L_1 multiplied on each ball by v_1 and zero elsewhere. It is a contraction. For each complementary triple i,j,k we have x_ij L_k=b Z+o_HS(√D), as v_i v_j v_k=1. Set Y=T*J*Z. The second-moment inequality follows from ZZ* bounded by the ball projection. This is the fourth sign character, distinct from the three head columns.

For the cross functional itself vacuum replacement costs o(t). Register loss costs O(t/√M) by 1109D. The captured mean cross vanishes because row one of C_23 is zero. The Jordan anticommutators give only the signed tail-to-head entries for pairs 12 and 13, with respective head columns 3 and 2 and coefficient p²tc/(6D) multiplying V. The payoff doubles each signed trace and the adjoint doubles its real part. Thus the increment is

    (2p²tc/(3D)) Re Tr V* T*J*(x_12 L_3+x_13 L_2)

up to o(t). Substitution gives A and proves the assertion. No claim of tetrahedral optimality on the noisy tail was used.

## FDF1146B · PROVED · Sharp matrix frontier

Now assume G is block diagonal across head, tail and register, with scalar head and scalar register blocks. Tail covariance is arbitrary. Put F=G_T(I−G_T)⁻¹ and F'=F tensor I_D. Then

    Δ = max_{||Y||≤1} [ A t Re Tr(V*Y) − B Tr(Y* F' Y) ] / D + o(t).

In the truncated dephased joint sector with one first and one register particle, the mean on the tail is (p(1−ap)+o(1)) F'/D, and its signed moments vanish. Indeed the head vacuum probability weighted over the head and absent components tends to 1−ap, the tail one-count density is det(I−G_T)F, and the register one-count state is scalar with trace p+o(1). Independent bank rotations by phases give reduction. On the head the mean is scalar and signed moments are the same positive scalar multiple of each C_ij by uniform attenuation (equivalently apply the rank-one odds update of 1135B with scalar head odds). Relative to the head mean the coefficient c' tends to c. Thus the exact truncated head optimum is the tetrahedral report with b'=2c'/3. Other blocks can be optimized independently.

The upper bound follows from A and the tail deficit. Since Δ≥−o(t) by choosing a block diagonal dephased optimum and vacuum cross cancellation up to o(t), the charged trace divided by D is O(t). Replacing its coefficient by B therefore costs o(t).

Conversely for any contraction Y use on the joint sector four effects given by the outer products of the column maps

    (Σ_j v_j H_j + T Y)/2,

and report x_ij=b' v_i v_j. Complete by T(I−YY*)T* with report zero. The sign identities give normalization, exact optimal head compression, cross first moments T* X_ij H_k=b'Y for complementary triples and T*QT=3(b')²YY*. The remaining sectors retain their dephased optima. The maximizing Y has charged trace divided by D of order O(t) by comparison with zero. These effects attain the formula to o(t). They are even joint effects, without an implementation or fixed-supply assertion.

## FDF1146C · PROVED · Exact order criterion and isotropic transition

Linear positive contrast holds if and only if there are fixed C,γ>0 such that eventually at least γM tail odds are ≤Ct. For sufficiency, let P project to these levels tensored with the register. Try Y=sPV with s=min(1,A/(2BC)) and use Tr V*PV/D≥γ by the first marginal. For necessity the low-level linear term is at most At times the square root of the fraction by HS Cauchy–Schwarz. Completing the square on the complement bounds its net contribution by A²t/(4BC). Choose C large relative to the assumed linear lower bound. This rules out a vanishing fraction of arbitrarily clean modes as a sufficient resource.

For F=fI the optimizer is yV, y=min(1,At/(2Bf)), taking y=1 at f=0. Thus with z=f/t and z₀=A/(2B)=4/39,

    Δ/(At) = 1−z/(2z₀) + o(1)       for z≤z₀,
              z₀/(2z) + o(1)         for z≥z₀.

The error is additive, so this gives no relative asymptotic at diverging z. For Tr G=o(t) the same unit leading ratio holds without block assumptions by uniform vacuum replacement and the explicit completion with Y=V. These are payoff ratios, not probabilities of single-shot success.

## Next decision · OPEN

For the strongly split Fourier ladder of 1145, determine whether near-optimal fourth-character overlap can remain of order one when the dephased dual couples the two sectors. Part A applies there, but the independent tail penalty of B does not. Physical control costs and independent priority remain open.
