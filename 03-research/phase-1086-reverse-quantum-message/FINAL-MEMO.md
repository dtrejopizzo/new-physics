# CLOSED · Four coherent message levels in the reverse order

## Record check

[1085 SRL2](../phase-1085-schmidt-register-law/FINAL-MEMO.md) prices register-first access. Reverse the order on exactly [1084 FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md), using [1081 NRM2](../phase-1081-noisy-record-margin/FINAL-MEMO.md). [Search](bibliography/) incomplete. [Checks](checks/) verify finite identities only.

## RQM1 · PROVED · Protocol

Let δ tend to zero with nδ² tending to infinity, M=ceil(nδ²), D=ceil(√M), and keep the M distinct Weyl unitaries U_j in the isometry V of FTS5. Alice has rails and environment. Bob has the D-level register. Allow one instrument from Alice, an unlimited classical message and b quantum levels sent to Bob for arbitrary final readout. No preshared resource beyond the input or later access to Alice is allowed. Gain means reduction in summed quadratic risk relative to the restricted optimum. Four levels suffice for order δ and three or fewer give at most o(δ).

For sufficiency use Kraus branches j=1,...,M. Send the three head rails scaled by 1/√M to three distinct output levels and selected tail j rail one to the fourth level with unit amplitude. These maps together consume the head and the selected first rails exactly. On remaining inputs report zero locally (a separate classical branch). More precisely on unselected tail levels perform the ordinary restricted tetrahedral measurement, reserving zero only for the remaining two rails of selected levels. Bob applies U_j* on the register controlled by level four, then measures the orthonormal vectors (v ⊕ 1)/2 for product-positive sign triples v with reports (2c/3)v_i v_l for each pair il. Here c=1/8. Orthogonality follows from distinct triples having dot product −1.

The head gives the restricted payoff P=4c²/3 per unit mass. The off-diagonal payoff is 8c²t/9 by [1082 CPF3](../phase-1082-coherent-purity-frontier/FINAL-MEMO.md) at h=1: only tail rail one enters its cross moment, and the M factors 1/√M from the head and 1/√M from V sum to one after correction. The selected tail mass is Mq with q=1/(4n), hence its diagonal payoff change is O(Mq)=O(δ²) by bounded reports. The unselected levels give the baseline. Thus the gain is 8c²t/9+O(δ²), t=δ/128. SMT2 of phase 1078 bounds all gains by O(δ).

## RQM2 · PROVED · Rigidity of a small message

For a report x in the three-cube put S_i=c C_i for the three symmetric rail pairs, and

    L(x)=P I + |x|² I − 2 Σ x_i S_i.

This is positive: for any unit rail vector the squared sum of the three expectations is at most P by NRM2, and complete the square. Its only kernels occur at the four tetrahedral reports and are the corresponding lines spanned by v. Indeed equality requires the maximizing sign ray and its exact expectation vector.

Fix a matrix A from three rails to b≤3 message levels with Hilbert–Schmidt norm one. For a message POVM F define the nonnegative cost

    l(A,F)=Tr ∫ L(x) A* F(dx) A.

At zero cost all the maps ∫ f(x) F(dx) A for continuous f are determined by A alone. To prove this, use a density against trace. Positivity forces A*F A to live on the four reports with weights times vv*. These four matrices are linearly independent by the sign identities, hence their weights are fixed by their sum A*A. This determines the projection of F A onto ran A. Off the four reports F A vanishes by positivity. If A is onto we are done. Otherwise its rank is at most two, so at most two sign rays lie in ran A* since any three are independent. The complementary parts of F_v A are matrices of the form w_v v* since F_v A annihilates the orthogonal complement of v. Their sum vanishes by normalization, forcing each to vanish by linear independence. This is where four message levels escape the obstruction.

Uniform consequence: for fixed f, the diameter of the possible ∫ f F A at cost ≤γ for the same A tends uniformly to zero as γ decreases to zero. Otherwise take convergent subsequences of the matrices and weakly convergent subsequences of both POVMs on the compact cube (entrywise bounded measures in finite dimension). Positivity and normalization pass to the limit, contradicting the zero-cost assertion. This includes rank changes.

## RQM3 · PROVED · Uniformity over classical messages and large registers

Refine the first instrument into single Kraus branches as in SRL2, allowing integrals in place of sums. Write A_y for the head map, B_yj for its maps on selected tail levels and F_y for Bob's POVM on message times register. Set a_y=||A_y||_HS and normalize A=A_y/a_y on branches with a_y>0. Then Σ a_y²=3. The effective tail map on the coupled subspace is

    T_y = Σ_j B_yj tensor U_j /√M.

Use normalized register trace and ordinary rail/message trace in all Hilbert–Schmidt norms below. Weyl orthogonality gives Σ_y ||T_y||²=Σ_yj ||B_yj||_HS²/M=3. The head loss relative to its optimum is (3/4)/3 times Σ a_y² l_y, where l_y=l(A,average register slice of F_y). Branches with zero head have no cross term. The entire selected tail diagonal can improve by only O(δ²), and the unselected product levels cannot improve at all. The cross term is O(t) by bounded payoff and the trace norm of V divided by D. Thus for any strategy at least matching baseline, Σ a_y² l_y=O(δ).

For f among x_i and |x|² write Z_y=∫ f F_y (A tensor I). We claim Z_y differs from its normalized register partial trace tensored with identity by o(1) in the indicated Hilbert–Schmidt norm as l_y→0, uniformly in D. Indeed the slice cost at a register unit vector u is a positive quadratic form in u with normalized trace l_y. Discard its eigenspace above √l_y, losing at most √l_y of the dimension (at zero keep everything). On the remaining subspace every unit slice has cost ≤√l_y. By RQM2 all diagonal slices of Z_y there are uniformly close to one fixed matrix. For each scalar matrix entry in rail and message indices, polarization bounds the compressed operator norm difference by twice the diagonal bound. There are at most nine entries. The discarded rows and columns cost O(l_y^(1/4)) in normalized Hilbert–Schmidt norm by uniform operator boundedness. Finally the partial trace replacement minimizes this norm. The same argument with integrals over branches gives summed squared deviations weighted by a_y² tending to zero, by splitting at any fixed small cost and using the preceding average estimate.

For clarity each cross payoff term pairs T_y with a_y Z_y up to fixed rail multipliers: for a report moment F_f the off-block moment from head to coupled tail is T_y* F_f (A_y tensor I). The anticommutator inserts S_i on either side and the state coupling inserts C_23 under the trace. All are bounded fixed rail matrices. Cauchy–Schwarz and Σ||T_y||²=3 therefore make the discarded part o(t). For the register-scalar replacement only the normalized trace of T_y survives. At most one Weyl unitary has nonzero trace, so Σ_y ||tr_register T_y||_HS²≤3/M. The remaining term is O(t/√M). This proves the uniform o(δ) converse, including arbitrarily many classical messages.

## Limits and next decision

This is an ordered quantum message bound on a finite sector, not a separable POVM bound. The compactness argument supplies no explicit small-budget error exponent. Determine whether two-way classical access can implement the leading gain. Hardware, energy and priority remain OPEN.
